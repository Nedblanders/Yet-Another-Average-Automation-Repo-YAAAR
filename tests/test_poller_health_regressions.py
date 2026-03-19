import importlib.util
import sys
import types
import unittest
from datetime import datetime
from unittest.mock import patch

from flask import Flask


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
import yaar.snmp_client as snmp_client
from yaar.extensions import db
from yaar.health_checks import (
    DevicePollSnapshot,
    InventoryData,
    PollData,
    _resolve_inventory_snmp_runtime,
    apply_device_inventory_result,
    apply_device_poll_result,
    collect_device_poll,
)
from yaar.models import Device, DeviceInterface
from yaar.routes.devices import _complete_pending_ipam_enrollment, ping_device
from yaar.routes.scripts import _build_system_errors


class PollerHealthRegressionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.app = Flask(__name__)
        cls.app.config["TESTING"] = True
        cls.app.config["SECRET_KEY"] = "poller-health-tests"
        cls.app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
        cls.app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
        db.init_app(cls.app)
        with cls.app.app_context():
            db.create_all()

    @classmethod
    def tearDownClass(cls) -> None:
        with cls.app.app_context():
            db.session.remove()
            db.drop_all()

    def setUp(self) -> None:
        with self.app.app_context():
            Device.query.delete()
            db.session.commit()

    def tearDown(self) -> None:
        with self.app.app_context():
            db.session.remove()

    def _create_device(
        self,
        *,
        suffix: str,
        alive_check_method: str,
        enrollment_source: str = "ipam",
        enrollment_completed: bool = False,
        has_snmp_v2: bool = False,
        snmp_v3_user: str | None = None,
    ) -> Device:
        device = Device(
            hostname=f"device-{suffix}",
            ip_address=f"192.0.2.{suffix}",
            managament_ip=f"192.0.2.{suffix}",
            last_updated=datetime.utcnow(),
            status="Unknown",
            alive_check_method=alive_check_method,
            enrollment_source=enrollment_source,
            enrollment_completed=enrollment_completed,
        )
        if has_snmp_v2:
            device.snmp_community_encrypted = b"configured"
        if snmp_v3_user:
            device.snmp_v3_user = snmp_v3_user
        db.session.add(device)
        db.session.commit()
        return device

    def _create_interface(
        self,
        *,
        device_id: int,
        if_index: int,
        admin_status: int = 1,
        oper_status: int = 1,
    ) -> DeviceInterface:
        interface = DeviceInterface(
            device_id=device_id,
            if_index=if_index,
            name=f"eth{if_index}",
            descr=f"Ethernet {if_index}",
            alias=f"Ethernet {if_index}",
            admin_status=admin_status,
            oper_status=oper_status,
            is_monitored=True,
            criticality=3,
        )
        db.session.add(interface)
        db.session.commit()
        return interface

    def test_pending_ipam_ping_device_completes_enrollment(self) -> None:
        with self.app.app_context():
            device = self._create_device(suffix="11", alive_check_method="ping")
            completed, task_key = _complete_pending_ipam_enrollment(device)
            self.assertTrue(completed)
            self.assertEqual(task_key, "ping")
            self.assertTrue(device.enrollment_completed)

    def test_manual_ping_route_queues_ping_for_snmp_device(self) -> None:
        with self.app.app_context():
            device = self._create_device(
                suffix="11a",
                alive_check_method="snmpv2",
                has_snmp_v2=True,
                enrollment_source="manual",
                enrollment_completed=True,
            )
            with patch(
                "yaar.routes.devices._queue_device_poll_job",
                return_value=True,
            ) as queue_mock, patch(
                "yaar.routes.devices.url_for",
                return_value="/device_manager",
            ), patch(
                "yaar.routes.devices.redirect",
                side_effect=lambda target: target,
            ):
                with self.app.test_request_context(
                    f"/device_manager/{device.id}/ping",
                    method="POST",
                ):
                    response = ping_device(device.id)

            self.assertEqual(response, "/device_manager")
            queue_mock.assert_called_once()
            self.assertEqual(queue_mock.call_args.args[0], device.id)
            self.assertEqual(queue_mock.call_args.args[1], "ping")

    def test_pending_ipam_snmpv2_device_completes_enrollment(self) -> None:
        with self.app.app_context():
            device = self._create_device(
                suffix="12",
                alive_check_method="snmpv2",
                has_snmp_v2=True,
            )
            completed, task_key = _complete_pending_ipam_enrollment(device)
            self.assertTrue(completed)
            self.assertEqual(task_key, "snmp")
            self.assertTrue(device.enrollment_completed)

    def test_pending_ipam_snmp_device_without_credentials_stays_pending(self) -> None:
        with self.app.app_context():
            device = self._create_device(suffix="13", alive_check_method="snmpv3")
            completed, task_key = _complete_pending_ipam_enrollment(device)
            self.assertFalse(completed)
            self.assertIsNone(task_key)
            self.assertFalse(device.enrollment_completed)

    def test_telemetry_poll_skips_inventory_and_preserves_interfaces(self) -> None:
        with self.app.app_context():
            device = self._create_device(
                suffix="14",
                alive_check_method="snmpv2",
                has_snmp_v2=True,
            )
            self._create_interface(device_id=device.id, if_index=1, admin_status=1, oper_status=1)
            snapshot = DevicePollSnapshot(
                device_id=device.id,
                hostname=device.hostname,
                ip_address=device.ip_address,
                alive_check_method=device.alive_check_method,
                snmp_port=device.snmp_port or 161,
                snmp_community="public",
                snmp_community_error=None,
                snmp_v3_user=None,
                snmp_v3_auth_key=None,
                snmp_v3_auth_protocol=None,
                snmp_v3_priv_key=None,
                snmp_v3_priv_protocol=None,
                monitors=[],
            )
            with patch(
                "yaar.health_checks.fetch_snmp_data",
                return_value=(True, {"sysName": device.hostname, "sysObjectID": "1.3.6.1.4.1.9"}, None),
            ), patch(
                "yaar.health_checks.discover_interfaces",
                side_effect=AssertionError("inventory discovery should not run for telemetry-only polls"),
            ), patch(
                "yaar.health_checks.discover_routes",
                side_effect=AssertionError("route discovery should not run for telemetry-only polls"),
            ):
                poll_data = collect_device_poll(
                    snapshot,
                    ping_enabled=False,
                    ping_timeout=1,
                    snmp_timeout=1,
                    snmp_retries=1,
                    include_inventory=False,
                )
            self.assertTrue(poll_data.snmp_success)
            self.assertFalse(poll_data.inventory_attempted)
            self.assertIsNone(poll_data.interfaces)
            self.assertIsNone(poll_data.routes)
            result = apply_device_poll_result(
                device,
                poll_data,
                record_snmp=False,
                update_fields=True,
                ping_enabled=False,
            )
            self.assertEqual(result.status, "Online")
            db.session.commit()
            interface = DeviceInterface.query.filter_by(device_id=device.id, if_index=1).first()
            self.assertIsNotNone(interface)
            self.assertEqual(interface.admin_status, 1)
            self.assertEqual(interface.oper_status, 1)

            telemetry_with_inventory = PollData(
                ping_success=None,
                ping_latency_ms=None,
                snmp_success=True,
                error=None,
                snmp_data={"sysName": device.hostname},
                interfaces=None,
                routes=None,
                uptime_ticks=None,
                uptime_display=None,
                snmp_enabled=True,
                snmp_diagnostics=[],
                inventory_attempted=True,
            )
            apply_device_poll_result(
                device,
                telemetry_with_inventory,
                record_snmp=False,
                update_fields=True,
                ping_enabled=False,
            )
            db.session.commit()
            interface = DeviceInterface.query.filter_by(device_id=device.id, if_index=1).first()
            self.assertIsNotNone(interface)
            self.assertEqual(interface.admin_status, 1)
            self.assertEqual(interface.oper_status, 1)

            inventory_data = InventoryData(
                success=True,
                error=None,
                interfaces=None,
                routes=None,
                default_gateway="192.0.2.254",
                diagnostics=[],
            )
            apply_device_inventory_result(device, inventory_data)
            db.session.commit()
            refreshed = Device.query.get(device.id)
            self.assertIsNotNone(refreshed)
            self.assertEqual(refreshed.management_default_gateway, "192.0.2.254")

    def test_inventory_runtime_caps_walk_settings_without_override(self) -> None:
        timeout, retries = _resolve_inventory_snmp_runtime(
            snmp_timeout=100,
            snmp_retries=3,
        )
        self.assertEqual(timeout, 10)
        self.assertEqual(retries, 1)

    def test_inventory_runtime_respects_explicit_overrides(self) -> None:
        timeout, retries = _resolve_inventory_snmp_runtime(
            snmp_timeout=100,
            snmp_retries=3,
            configured_timeout=7,
            configured_retries=0,
        )
        self.assertEqual(timeout, 7)
        self.assertEqual(retries, 0)

    def test_ping_failures_require_threshold_before_offline(self) -> None:
        with self.app.app_context():
            device = self._create_device(
                suffix="31",
                alive_check_method="snmpv2",
                has_snmp_v2=True,
                enrollment_source="manual",
                enrollment_completed=True,
            )
            device.status = "Online"
            db.session.commit()
            failure_poll = PollData(
                ping_success=False,
                ping_latency_ms=None,
                snmp_success=None,
                error="timeout",
                snmp_data={},
                interfaces=None,
                routes=None,
                uptime_ticks=None,
                uptime_display=None,
                snmp_enabled=False,
                snmp_diagnostics=[],
                inventory_attempted=False,
            )

            first = apply_device_poll_result(
                device,
                failure_poll,
                record_snmp=False,
                update_fields=False,
                ping_enabled=True,
            )
            device.status = first.status
            self.assertEqual(first.status, "Warning")
            self.assertEqual(device.consecutive_ping_failures, 1)

            second = apply_device_poll_result(
                device,
                failure_poll,
                record_snmp=False,
                update_fields=False,
                ping_enabled=True,
            )
            device.status = second.status
            self.assertEqual(second.status, "Warning")
            self.assertEqual(device.consecutive_ping_failures, 2)

            third = apply_device_poll_result(
                device,
                failure_poll,
                record_snmp=False,
                update_fields=False,
                ping_enabled=True,
            )
            self.assertEqual(third.status, "Offline")
            self.assertEqual(device.consecutive_ping_failures, 3)

    def test_maintenance_status_is_preserved_on_snmp_poll(self) -> None:
        with self.app.app_context():
            device = self._create_device(
                suffix="32",
                alive_check_method="snmpv2",
                has_snmp_v2=True,
                enrollment_source="manual",
                enrollment_completed=True,
            )
            device.status = "Maintenance"
            db.session.commit()
            poll_data = PollData(
                ping_success=None,
                ping_latency_ms=None,
                snmp_success=True,
                error=None,
                snmp_data={"sysName": device.hostname},
                interfaces=None,
                routes=None,
                uptime_ticks=None,
                uptime_display=None,
                snmp_enabled=True,
                snmp_diagnostics=[],
                inventory_attempted=False,
            )

            result = apply_device_poll_result(
                device,
                poll_data,
                record_snmp=False,
                update_fields=True,
                ping_enabled=False,
            )
            self.assertEqual(result.status, "Maintenance")

    def test_inventory_failure_preserves_last_known_interface_state(self) -> None:
        with self.app.app_context():
            device = self._create_device(
                suffix="33",
                alive_check_method="snmpv2",
                has_snmp_v2=True,
                enrollment_source="manual",
                enrollment_completed=True,
            )
            interface = self._create_interface(
                device_id=device.id,
                if_index=7,
                admin_status=1,
                oper_status=1,
            )
            inventory_data = InventoryData(
                success=False,
                error="timeout",
                interfaces=None,
                routes=None,
                default_gateway=None,
                diagnostics=["timeout"],
            )

            apply_device_inventory_result(device, inventory_data)
            db.session.commit()
            preserved = DeviceInterface.query.get(interface.id)
            self.assertIsNotNone(preserved)
            self.assertEqual(preserved.admin_status, 1)
            self.assertEqual(preserved.oper_status, 1)

    def test_system_errors_only_emit_when_poller_is_offline(self) -> None:
        with self.app.app_context():
            with patch(
                "yaar.routes.settings._build_poller_status",
                return_value={
                    "poller_runtime_status": "Stale",
                    "poller_runtime_status_detail": "Heartbeat is stale but still within warning window.",
                },
            ), patch(
                "yaar.routes.scripts.get_polling_status",
                return_value={
                    "ping_loop_running": False,
                    "snmp_loop_running": False,
                    "queued_jobs": 0,
                    "queued_oldest_age_seconds": None,
                },
            ):
                self.assertEqual(_build_system_errors(), [])

            with patch(
                "yaar.routes.settings._build_poller_status",
                return_value={
                    "poller_runtime_status": "Offline",
                    "poller_runtime_status_detail": "No heartbeat has been received from the poller.",
                },
            ), patch(
                "yaar.routes.scripts.get_polling_status",
                return_value={
                    "ping_loop_running": False,
                    "snmp_loop_running": False,
                    "queued_jobs": 4,
                    "queued_oldest_age_seconds": 17,
                },
            ):
                errors = _build_system_errors()

            self.assertEqual(len(errors), 1)
            self.assertEqual(errors[0]["title"], "System Error: Poller Offline")
            self.assertIn(
                "No heartbeat has been received from the poller.",
                errors[0]["details"],
            )

    def test_async_bulk_walk_path_uses_bulk_walk_iterator(self) -> None:
        async def _fake_transport_target(*_args, **_kwargs):
            return object()

        async def _fake_bulk_walk(*_args, **_kwargs):
            yield (
                None,
                0,
                0,
                [("1.3.6.1.2.1.1.1.0", "sysDescr")],
            )

        with patch.object(
            snmp_client,
            "_ensure_snmp_imported",
            return_value=(True, None),
        ), patch.object(
            snmp_client,
            "_USING_GET_CMD",
            True,
        ), patch.object(
            snmp_client,
            "bulkWalkCmd",
            _fake_bulk_walk,
        ), patch.object(
            snmp_client,
            "walkCmd",
            None,
        ), patch.object(
            snmp_client,
            "_build_security_data",
            return_value=object(),
        ), patch.object(
            snmp_client,
            "_make_transport_target_async",
            side_effect=_fake_transport_target,
        ), patch.object(
            snmp_client,
            "ObjectType",
            new=lambda ident: ident,
        ), patch.object(
            snmp_client,
            "ObjectIdentity",
            new=lambda oid: oid,
        ), patch.object(
            snmp_client,
            "SnmpEngine",
            new=lambda: object(),
        ), patch.object(
            snmp_client,
            "ContextData",
            new=lambda: object(),
        ):
            success, data, error, display = snmp_client.walk_snmp_data(
                "192.0.2.10",
                "public",
                ["1.3.6.1.2.1.1"],
                snmp_version="2c",
            )

        self.assertTrue(success)
        self.assertIsNone(error)
        self.assertEqual(data.get("1.3.6.1.2.1.1.1.0"), "sysDescr")
        self.assertEqual(display, {})


if __name__ == "__main__":
    unittest.main()
