import importlib.util
import json
import sys
import types
import unittest
from datetime import datetime, timedelta
from types import SimpleNamespace
from unittest.mock import PropertyMock, patch

from flask import Flask
from flask_login import LoginManager, login_user


def _missing_module(module_name: str) -> bool:
    try:
        return importlib.util.find_spec(module_name) is None
    except (ImportError, ValueError):
        return module_name not in sys.modules


if _missing_module("flask_socketio"):
    flask_socketio_stub = types.ModuleType("flask_socketio")

    class SocketIO:  # pragma: no cover - local test shim
        def __init__(self, *args, **kwargs):
            pass

        def init_app(self, *args, **kwargs):
            pass

        def on(self, *args, **kwargs):
            def _decorator(func):
                return func

            return _decorator

        def emit(self, *args, **kwargs):
            return None

    def emit(*args, **kwargs):  # pragma: no cover - local test shim
        return None

    def join_room(*args, **kwargs):  # pragma: no cover - local test shim
        return None

    flask_socketio_stub.SocketIO = SocketIO
    flask_socketio_stub.emit = emit
    flask_socketio_stub.join_room = join_room
    sys.modules["flask_socketio"] = flask_socketio_stub


if _missing_module("ping3"):
    ping3_stub = types.ModuleType("ping3")

    def ping(*args, **kwargs):  # pragma: no cover - local test shim
        return None

    ping3_stub.ping = ping
    sys.modules["ping3"] = ping3_stub


import yaar.models  # noqa: F401
from yaar.config_backups import config_text_sha256, resolve_config_backup_profile
from yaar.execution_sandbox import SandboxExecutionResult
from yaar.extensions import db
from yaar.models import Device, DeviceConfigBackup, User
from yaar.routes.main import download_backup_and_config, run_backups_and_configs


class ConfigBackupsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.app = Flask(__name__)
        cls.app.config["TESTING"] = True
        cls.app.config["SECRET_KEY"] = "config-backup-tests"
        cls.app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
        cls.app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
        cls.app.config["WTF_CSRF_ENABLED"] = False
        cls.app.config["SCRIPT_EXECUTION_ENABLED"] = True
        cls.app.config["SCRIPT_SANDBOX_REQUIRE_HOST_KEY_APPROVAL"] = False
        cls.app.config["CONFIG_BACKUP_DEFAULT_SCOPE"] = "preferred"
        cls.app.config["CONFIG_BACKUP_RECENT_LIMIT"] = 10
        db.init_app(cls.app)
        login_manager = LoginManager()
        login_manager.init_app(cls.app)

        @login_manager.user_loader
        def load_user(user_id: str):
            return db.session.get(User, int(user_id))

        cls.app.add_url_rule("/", endpoint="main.index", view_func=lambda: "ok")
        cls.app.add_url_rule(
            "/backups_and_configs",
            endpoint="main.backups_and_configs",
            view_func=lambda: "ok",
        )

        with cls.app.app_context():
            db.create_all()

    @classmethod
    def tearDownClass(cls) -> None:
        with cls.app.app_context():
            db.session.remove()
            db.drop_all()

    def setUp(self) -> None:
        with self.app.app_context():
            DeviceConfigBackup.query.delete()
            Device.query.delete()
            User.query.delete()
            db.session.commit()

    def tearDown(self) -> None:
        with self.app.app_context():
            db.session.remove()

    def _create_user(self, username: str = "backup-admin") -> int:
        user = User(
            username=username,
            email=f"{username}@example.com",
            is_admin=True,
            password_hash="test-hash",
        )
        db.session.add(user)
        db.session.flush()
        return int(user.id)

    def _create_device(
        self,
        *,
        hostname: str = "edge-01",
        ip_address: str = "192.0.2.10",
        manufacturer: str = "Cisco Systems",
        model: str = "C9300-48P",
        system_description: str = "Cisco IOS-XE Software",
        status: str = "Unknown",
    ) -> int:
        device = Device(
            hostname=hostname,
            ip_address=ip_address,
            managament_ip=ip_address,
            last_updated=datetime.utcnow(),
            status=status,
            alive_check_method="ping",
            manufacturer=manufacturer,
            model=model,
            system_description=system_description,
            ssh_username="backup-user",
        )
        db.session.add(device)
        db.session.flush()
        return int(device.id)

    def _make_sandbox_result(
        self,
        *,
        execution_id: str = "exec-config-backup",
        wrapper_name: str,
        command_count: int,
        summary_targets: list[dict[str, object]],
    ) -> SandboxExecutionResult:
        payload = {
            "execution_id": execution_id,
            "wrapper": wrapper_name,
            "runtime": f"docker:{wrapper_name}",
            "target_count": len(summary_targets),
            "command_count": command_count,
            "successful_targets": sum(1 for target in summary_targets if bool(target.get("ok"))),
            "failed_targets": sum(1 for target in summary_targets if not bool(target.get("ok"))),
            "targets": summary_targets,
        }
        return SandboxExecutionResult(
            ok=True,
            execution_id=execution_id,
            runtime=f"docker:{wrapper_name}",
            started=True,
            exit_code=0,
            duration_seconds=0.1,
            stdout="Config backup completed.\n__YAAR_RESULT__=" + json.dumps(payload, sort_keys=True),
            stderr="",
            command_preview=(
                f"runtime=docker wrapper={wrapper_name} mode=production "
                f"targets={len(summary_targets)} commands={command_count}"
            ),
        )

    def _seed_backup(
        self,
        *,
        device_id: int,
        source_name: str = "running",
        source_label: str = "Running configuration",
        command: str = "show running-config",
        config_text: str,
        collected_at: datetime | None = None,
    ) -> int:
        device = db.session.get(Device, device_id)
        backup = DeviceConfigBackup(
            batch_id="batch-seeded",
            execution_id="exec-seeded",
            device_id=device_id,
            status="completed",
            vendor_profile="cisco",
            wrapper_name="cisco",
            strategy="ssh_cli_pull",
            source_name=source_name,
            source_label=source_label,
            command=command,
            runtime="docker:cisco",
            host=device.ip_address if device else None,
            port=22,
            config_text=config_text,
            config_sha256=config_text_sha256(config_text),
            changed_since_last=None,
            line_count=len(config_text.splitlines()),
            byte_count=len(config_text.encode("utf-8")),
            collected_at=collected_at or datetime.utcnow(),
        )
        db.session.add(backup)
        db.session.flush()
        return int(backup.id)

    def _run_backup_route(
        self,
        *,
        actor_id: int,
        device_ids: list[int],
        scope: str,
        sandbox_result: SandboxExecutionResult,
        headers: dict[str, str] | None = None,
        launch_side_effect=None,
    ):
        actor = db.session.get(User, actor_id)
        with self.app.test_request_context(
            "/backups_and_configs/run",
            method="POST",
            data={
                "scope": scope,
                "device_ids": [str(device_id) for device_id in device_ids],
            },
            headers=headers,
        ):
            login_user(actor)
            launch_patch = (
                patch(
                    "yaar.routes.main.launch_sandbox_execution",
                    side_effect=launch_side_effect,
                )
                if launch_side_effect is not None
                else patch(
                    "yaar.routes.main.launch_sandbox_execution",
                    return_value=sandbox_result,
                )
            )
            with patch.object(
                Device,
                "ssh_password",
                new_callable=PropertyMock,
                return_value="test-password",
            ), launch_patch, patch(
                "yaar.routes.main.record_audit_event",
                return_value=None,
            ), patch(
                "yaar.routes.main._persist_container_learned_host_keys",
                return_value=0,
            ):
                return run_backups_and_configs()

    def test_resolve_config_backup_profile_matches_vendor_metadata(self) -> None:
        cisco_profile = resolve_config_backup_profile(
            SimpleNamespace(
                manufacturer="Cisco Systems",
                model="C9300-48P",
                system_description="IOS-XE",
            )
        )
        junos_profile = resolve_config_backup_profile(
            SimpleNamespace(
                manufacturer=None,
                model="QFX5120",
                system_description="Juniper Networks, Inc. junos 22.4R1",
            )
        )
        unsupported_profile = resolve_config_backup_profile(
            SimpleNamespace(
                manufacturer="Palo Alto Networks",
                model="PA-440",
                system_description="PAN-OS",
            )
        )

        self.assertIsNotNone(cisco_profile)
        self.assertEqual(cisco_profile.slug, "cisco")
        self.assertIsNotNone(junos_profile)
        self.assertEqual(junos_profile.slug, "junos")
        self.assertIsNone(unsupported_profile)

    def test_run_backups_and_configs_persists_all_supported_sources(self) -> None:
        with self.app.app_context():
            actor_id = self._create_user()
            device_id = self._create_device()
            db.session.commit()

            summary_targets = [
                {
                    "ok": True,
                    "device_id": device_id,
                    "hostname": "edge-01",
                    "host": "192.0.2.10",
                    "port": 22,
                    "message": "Completed command execution.",
                    "commands": [
                        {
                            "command": "show running-config",
                            "output": (
                                "edge-01# show running-config\n"
                                "version 17.12\n"
                                "hostname edge-01\n"
                                "end\n"
                                "edge-01#"
                            ),
                        },
                        {
                            "command": "show startup-config",
                            "output": (
                                "edge-01# show startup-config\n"
                                "version 17.12\n"
                                "hostname edge-01\n"
                                "end\n"
                                "edge-01#"
                            ),
                        },
                    ],
                }
            ]
            response = self._run_backup_route(
                actor_id=actor_id,
                device_ids=[device_id],
                scope="all_supported",
                sandbox_result=self._make_sandbox_result(
                    wrapper_name="cisco",
                    command_count=2,
                    summary_targets=summary_targets,
                ),
            )

            self.assertEqual(response.status_code, 302)
            backups = DeviceConfigBackup.query.order_by(DeviceConfigBackup.id.asc()).all()
            self.assertEqual(len(backups), 2)

            running_backup = next(row for row in backups if row.source_name == "running")
            startup_backup = next(row for row in backups if row.source_name == "startup")
            self.assertEqual(running_backup.status, "completed")
            self.assertEqual(running_backup.vendor_profile, "cisco")
            self.assertEqual(running_backup.strategy, "ssh_cli_pull")
            self.assertEqual(running_backup.runtime, "docker:cisco")
            self.assertEqual(running_backup.config_text, "version 17.12\nhostname edge-01\nend")
            self.assertEqual(
                running_backup.config_sha256,
                config_text_sha256("version 17.12\nhostname edge-01\nend"),
            )
            self.assertIsNone(running_backup.changed_since_last)
            self.assertEqual(startup_backup.config_text, "version 17.12\nhostname edge-01\nend")

    def test_run_backups_and_configs_marks_backup_unchanged_when_config_matches_previous(self) -> None:
        with self.app.app_context():
            actor_id = self._create_user()
            device_id = self._create_device()
            db.session.commit()

            config_text = "version 17.12\nhostname edge-01\nend"
            self._seed_backup(
                device_id=device_id,
                config_text=config_text,
                collected_at=datetime.utcnow() - timedelta(days=1),
            )
            db.session.commit()

            summary_targets = [
                {
                    "ok": True,
                    "device_id": device_id,
                    "hostname": "edge-01",
                    "host": "192.0.2.10",
                    "port": 22,
                    "message": "Completed command execution.",
                    "commands": [
                        {
                            "command": "show running-config",
                            "output": (
                                "edge-01# show running-config\n"
                                "version 17.12\n"
                                "hostname edge-01\n"
                                "end\n"
                                "edge-01#"
                            ),
                        }
                    ],
                }
            ]
            self._run_backup_route(
                actor_id=actor_id,
                device_ids=[device_id],
                scope="preferred",
                sandbox_result=self._make_sandbox_result(
                    wrapper_name="cisco",
                    command_count=1,
                    summary_targets=summary_targets,
                ),
            )

            latest_backup = (
                DeviceConfigBackup.query.filter_by(device_id=device_id, source_name="running")
                .order_by(DeviceConfigBackup.id.desc())
                .first()
            )
            self.assertIsNotNone(latest_backup)
            self.assertFalse(latest_backup.changed_since_last)

    def test_run_backups_and_configs_marks_backup_changed_when_config_differs(self) -> None:
        with self.app.app_context():
            actor_id = self._create_user()
            device_id = self._create_device()
            db.session.commit()

            self._seed_backup(
                device_id=device_id,
                config_text="version 17.9\nhostname edge-01\nend",
                collected_at=datetime.utcnow() - timedelta(days=1),
            )
            db.session.commit()

            summary_targets = [
                {
                    "ok": True,
                    "device_id": device_id,
                    "hostname": "edge-01",
                    "host": "192.0.2.10",
                    "port": 22,
                    "message": "Completed command execution.",
                    "commands": [
                        {
                            "command": "show running-config",
                            "output": (
                                "edge-01# show running-config\n"
                                "version 17.12\n"
                                "hostname edge-01\n"
                                "end\n"
                                "edge-01#"
                            ),
                        }
                    ],
                }
            ]
            self._run_backup_route(
                actor_id=actor_id,
                device_ids=[device_id],
                scope="preferred",
                sandbox_result=self._make_sandbox_result(
                    wrapper_name="cisco",
                    command_count=1,
                    summary_targets=summary_targets,
                ),
            )

            latest_backup = (
                DeviceConfigBackup.query.filter_by(device_id=device_id, source_name="running")
                .order_by(DeviceConfigBackup.id.desc())
                .first()
            )
            self.assertIsNotNone(latest_backup)
            self.assertTrue(latest_backup.changed_since_last)
            self.assertEqual(latest_backup.config_text, "version 17.12\nhostname edge-01\nend")

    def test_run_backups_and_configs_blocks_offline_devices(self) -> None:
        with self.app.app_context():
            actor_id = self._create_user()
            device_id = self._create_device(status="Offline")
            db.session.commit()

            response = self._run_backup_route(
                actor_id=actor_id,
                device_ids=[device_id],
                scope="preferred",
                sandbox_result=self._make_sandbox_result(
                    wrapper_name="cisco",
                    command_count=1,
                    summary_targets=[],
                ),
            )

            self.assertEqual(response.status_code, 302)
            self.assertEqual(response.location, "/backups_and_configs")
            self.assertEqual(DeviceConfigBackup.query.count(), 0)

    def test_run_backups_and_configs_returns_json_for_ajax_request(self) -> None:
        with self.app.app_context():
            actor_id = self._create_user()
            device_id = self._create_device()
            db.session.commit()

            summary_targets = [
                {
                    "ok": True,
                    "device_id": device_id,
                    "hostname": "edge-01",
                    "host": "192.0.2.10",
                    "port": 22,
                    "message": "Completed command execution.",
                    "commands": [
                        {
                            "command": "show running-config",
                            "output": (
                                "edge-01# show running-config\n"
                                "version 17.12\n"
                                "hostname edge-01\n"
                                "end\n"
                                "edge-01#"
                            ),
                        }
                    ],
                }
            ]

            response = self._run_backup_route(
                actor_id=actor_id,
                device_ids=[device_id],
                scope="preferred",
                sandbox_result=self._make_sandbox_result(
                    wrapper_name="cisco",
                    command_count=1,
                    summary_targets=summary_targets,
                ),
                headers={
                    "X-Requested-With": "XMLHttpRequest",
                    "Accept": "application/json",
                },
            )

            self.assertEqual(response.status_code, 200)
            payload = response.get_json()
            self.assertIsNotNone(payload)
            self.assertTrue(payload["ok"])
            self.assertEqual(payload["category"], "success")
            self.assertIn("execution_id", payload)
            self.assertEqual(payload["successful_backups"], 1)
            self.assertEqual(payload["failed_backups"], 0)

    def test_run_backups_and_configs_forces_production_mode(self) -> None:
        with self.app.app_context():
            actor_id = self._create_user()
            device_id = self._create_device()
            db.session.commit()

            captured: dict[str, object] = {}

            def _capture_request(request, config, output_handler=None, status_handler=None):
                del config, output_handler, status_handler
                captured["dry_run_override"] = request.dry_run_override
                return self._make_sandbox_result(
                    wrapper_name="cisco",
                    command_count=1,
                    summary_targets=[
                        {
                            "ok": True,
                            "device_id": device_id,
                            "hostname": "edge-01",
                            "host": "192.0.2.10",
                            "port": 22,
                            "message": "Completed command execution.",
                            "commands": [
                                {
                                    "command": "show running-config",
                                    "output": (
                                        "edge-01# show running-config\n"
                                        "version 17.12\n"
                                        "hostname edge-01\n"
                                        "end\n"
                                        "edge-01#"
                                    ),
                                }
                            ],
                        }
                    ],
                )

            response = self._run_backup_route(
                actor_id=actor_id,
                device_ids=[device_id],
                scope="preferred",
                sandbox_result=self._make_sandbox_result(
                    wrapper_name="cisco",
                    command_count=1,
                    summary_targets=[],
                ),
                launch_side_effect=_capture_request,
            )

            self.assertEqual(response.status_code, 302)
            self.assertIs(captured.get("dry_run_override"), False)

    def test_download_backup_and_config_returns_text_attachment(self) -> None:
        with self.app.app_context():
            self._create_user()
            device_id = self._create_device()
            db.session.commit()
            backup_id = self._seed_backup(
                device_id=device_id,
                config_text="version 17.12\nhostname edge-01\nend",
            )
            db.session.commit()

            with self.app.test_request_context(
                f"/backups_and_configs/{backup_id}/download",
                method="GET",
            ):
                response = download_backup_and_config(backup_id)

            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.mimetype, "text/plain")
            self.assertEqual(
                response.get_data(as_text=True),
                "version 17.12\nhostname edge-01\nend",
            )
            self.assertIn("attachment; filename=", response.headers.get("Content-Disposition", ""))
            self.assertIn("edge-01-running-", response.headers.get("Content-Disposition", ""))


if __name__ == "__main__":
    unittest.main()
