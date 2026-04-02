import importlib.util
import sys
import types
import unittest
from types import SimpleNamespace
from unittest.mock import patch

from flask import Flask
from flask_login import LoginManager, UserMixin, login_user


def _missing_flask_socketio() -> bool:
    try:
        return importlib.util.find_spec("flask_socketio") is None
    except (ImportError, ValueError):
        return "flask_socketio" not in sys.modules


if _missing_flask_socketio():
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


if "ping3" not in sys.modules:
    ping3_stub = types.ModuleType("ping3")

    def ping(*args, **kwargs):  # pragma: no cover - local test shim
        return None

    ping3_stub.ping = ping
    sys.modules["ping3"] = ping3_stub


from yaar.execution_sandbox import SandboxExecutionResult
from yaar.routes.main import (
    script_launcher_execute,
    script_launcher_mode,
    script_launcher_status,
)


class _ExecutionTestUser(UserMixin):
    def __init__(self, user_id: int) -> None:
        self.id = user_id
        self.is_admin = True


class ExecutionAuditTests(unittest.TestCase):
    def setUp(self) -> None:
        self.app = Flask(__name__)
        self.app.config["SECRET_KEY"] = "execution-audit-test"
        self.app.config["TESTING"] = True
        self.app.config["SCRIPT_EXECUTION_ENABLED"] = True
        self.app.config["SCRIPT_SANDBOX_DRY_RUN"] = True
        self.app.config["SCRIPT_SANDBOX_REQUIRE_HOST_KEY_APPROVAL"] = True
        self.app.config["SCRIPT_SANDBOX_REQUIRE_EXECUTION_APPROVAL"] = True
        self.app.config["SCRIPT_EXECUTION_OUTPUT_RETENTION_DAYS"] = 30

        login_manager = LoginManager()
        login_manager.init_app(self.app)
        self.user = _ExecutionTestUser(7)

        @login_manager.user_loader
        def load_user(user_id: str):
            if user_id == str(self.user.id):
                return self.user
            return None

    def test_sandbox_dry_run_execution_path_is_audited(self) -> None:
        fake_script = SimpleNamespace(id=101, name="Audit Script", version=3)
        fake_targets = [
            SimpleNamespace(
                device_id=55,
                hostname="edge-01",
                host="192.0.2.10",
                port=22,
            )
        ]
        fake_target_metadata = [
            {
                "device_id": 55,
                "hostname": "edge-01",
                "ip_address": "192.0.2.10",
                "port": 22,
            }
        ]
        fake_result = SandboxExecutionResult(
            ok=True,
            execution_id="exec-audit-ok",
            runtime="docker:cisco",
            started=True,
            exit_code=0,
            duration_seconds=0.0,
            stdout="Docker sandbox execution completed: 1 succeeded, 0 failed.",
            stderr="",
            command_preview="runtime=docker wrapper=cisco mode=dry-run targets=1 commands=1",
        )
        with self.app.test_request_context(
            "/api/script_launcher/execute",
            method="POST",
            json={
                "script_id": fake_script.id,
                "device_ids": [55],
            },
        ):
            login_user(self.user)
            with patch("yaar.routes.main.record_audit_event") as mock_record, patch(
                "yaar.routes.main._resolve_execution_commands",
                return_value=(fake_script, ["show version"], "cisco"),
            ), patch(
                "yaar.routes.main._resolve_execution_targets",
                return_value=(fake_targets, fake_target_metadata, 0),
            ), patch(
                "yaar.routes.main._find_unapproved_targets",
                return_value=[],
            ), patch(
                "yaar.routes.main._persist_script_execution",
                return_value=None,
            ), patch(
                "yaar.routes.main.launch_sandbox_execution",
                return_value=fake_result,
            ):
                response, status_code = script_launcher_execute()

        self.assertEqual(status_code, 202)
        payload = response.get_json()
        self.assertTrue(payload.get("ok"))
        self.assertTrue(payload.get("execution_started"))
        self.assertEqual(payload.get("sandbox_runtime"), "docker:cisco")
        self.assertIsNotNone(payload.get("execution_id"))
        self.assertEqual(mock_record.call_count, 1)
        kwargs = mock_record.call_args.kwargs
        self.assertEqual(kwargs.get("event_type"), "execution_sandbox_started")
        details = kwargs.get("details") or {}
        self.assertEqual(details.get("command_count"), 1)
        self.assertEqual(details.get("target_count"), 1)

    def test_script_launcher_status_refresh_reports_runtime_state(self) -> None:
        with self.app.test_request_context(
            "/api/script_launcher/status?refresh=1",
            method="GET",
        ):
            login_user(self.user)
            with patch(
                "yaar.routes.main._check_execution_runtime",
                return_value=(True, "Ready.", "docker:cisco", "docker"),
            ):
                response = script_launcher_status()

        self.assertEqual(response.status_code, 200)
        payload = response.get_json()
        self.assertTrue(payload.get("ok"))
        status = payload.get("status") or {}
        self.assertEqual(status.get("runtime_connected"), True)
        self.assertEqual(status.get("runtime_message"), "Ready.")
        self.assertEqual(status.get("runtime_name"), "docker:cisco")
        self.assertEqual(status.get("configured_runtime"), "docker")
        self.assertEqual(status.get("docker_connected"), True)
        self.assertEqual(status.get("docker_message"), "Ready.")
        self.assertEqual(status.get("execution_mode"), "dry-run")

    def test_script_launcher_mode_toggle_is_audited(self) -> None:
        with self.app.test_request_context(
            "/api/script_launcher/mode",
            method="POST",
            json={"mode": "production"},
        ):
            login_user(self.user)
            with patch("yaar.routes.main.record_audit_event") as mock_record, patch(
                "yaar.routes.main._check_execution_runtime",
                return_value=(True, "Ready.", "docker:cisco", "docker"),
            ):
                response = script_launcher_mode()

        if isinstance(response, tuple):
            flask_response, status_code = response
        else:
            flask_response, status_code = response, response.status_code
        self.assertEqual(status_code, 200)
        payload = flask_response.get_json()
        self.assertTrue(payload.get("ok"))
        self.assertEqual(payload.get("mode"), "production")
        status = payload.get("status") or {}
        self.assertEqual(status.get("runtime_connected"), True)
        self.assertEqual(status.get("runtime_message"), "Ready.")
        self.assertEqual(status.get("runtime_name"), "docker:cisco")
        self.assertEqual(status.get("configured_runtime"), "docker")
        self.assertFalse(self.app.config["SCRIPT_SANDBOX_DRY_RUN"])
        self.assertEqual(mock_record.call_count, 1)
        kwargs = mock_record.call_args.kwargs
        self.assertEqual(kwargs.get("event_type"), "execution_mode_changed")

    def test_script_launcher_mode_blocks_production_without_required_guardrails(self) -> None:
        self.app.config["SCRIPT_SANDBOX_REQUIRE_EXECUTION_APPROVAL"] = False
        with self.app.test_request_context(
            "/api/script_launcher/mode",
            method="POST",
            json={"mode": "production"},
        ):
            login_user(self.user)
            response = script_launcher_mode()

        if isinstance(response, tuple):
            flask_response, status_code = response
        else:
            flask_response, status_code = response, response.status_code
        self.assertEqual(status_code, 400)
        payload = flask_response.get_json()
        self.assertFalse(payload.get("ok"))
        self.assertIn("Production mode is blocked", payload.get("error", ""))
        requirements = payload.get("requirements") or []
        self.assertTrue(
            any("Execution approval workflow must be enabled" in str(item) for item in requirements)
        )

    def test_script_launcher_mode_rejects_invalid_value(self) -> None:
        with self.app.test_request_context(
            "/api/script_launcher/mode",
            method="POST",
            json={"mode": "invalid"},
        ):
            login_user(self.user)
            response = script_launcher_mode()

        if isinstance(response, tuple):
            flask_response, status_code = response
        else:
            flask_response, status_code = response, response.status_code
        self.assertEqual(status_code, 400)
        payload = flask_response.get_json()
        self.assertFalse(payload.get("ok"))
        self.assertIn("dry-run", payload.get("error", ""))

    def test_script_launcher_mode_requires_admin(self) -> None:
        self.user.is_admin = False
        with self.app.test_request_context(
            "/api/script_launcher/mode",
            method="POST",
            json={"mode": "production"},
        ):
            login_user(self.user)
            with patch("yaar.access_control.record_audit_event", return_value=None):
                response = script_launcher_mode()
        self.user.is_admin = True

        if isinstance(response, tuple):
            flask_response, status_code = response
        else:
            flask_response, status_code = response, response.status_code
        self.assertEqual(status_code, 403)
        payload = flask_response.get_json()
        self.assertFalse(payload.get("ok"))
        self.assertIn("Admin access required", payload.get("error", ""))

if __name__ == "__main__":
    unittest.main()
