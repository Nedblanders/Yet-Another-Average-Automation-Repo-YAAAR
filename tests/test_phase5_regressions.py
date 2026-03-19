import importlib.util
import sys
import types
import unittest
from datetime import datetime, timedelta
from unittest.mock import patch

from flask import Flask
from werkzeug.datastructures import MultiDict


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
from yaar.extensions import db
from yaar.models import (
    Device,
    DeviceInterface,
    DeviceInterfaceSample,
    DevicePingSample,
    DeviceSnmpSample,
)
from yaar.routes.devices import (
    _build_latency_context,
    _extract_snmp_diagnostics,
    device_interfaces_data,
    device_manager_live_snapshot,
    snmp_data,
)


class Phase5RegressionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.app = Flask(__name__)
        cls.app.config["TESTING"] = True
        cls.app.config["SECRET_KEY"] = "phase5-regression-tests"
        cls.app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
        cls.app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
        cls.app.config["PING_POLL_INTERVAL_SECONDS"] = 3
        cls.app.config["LATENCY_HIGH_THRESHOLD_MS"] = 50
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
            DeviceInterfaceSample.query.delete()
            DeviceInterface.query.delete()
            DevicePingSample.query.delete()
            DeviceSnmpSample.query.delete()
            Device.query.delete()
            db.session.commit()

    def tearDown(self) -> None:
        with self.app.app_context():
            db.session.remove()

    def _create_device(self, ip_address: str) -> Device:
        device = Device(
            hostname=f"device-{ip_address.split('.')[-1]}",
            ip_address=ip_address,
            managament_ip=ip_address,
            last_updated=datetime.utcnow(),
            status="Unknown",
            alive_check_method="snmpv2",
        )
        db.session.add(device)
        db.session.commit()
        return device

    def test_latency_context_uses_legacy_ping_metadata_when_ping_samples_absent(self) -> None:
        with self.app.app_context():
            device = self._create_device("192.0.2.31")
            sample = DeviceSnmpSample(
                device_id=device.id,
                collected_at=datetime.utcnow(),
                success=False,
                data={"_meta": {"ping_success": False, "ping_latency_ms": 25.5}},
                error="SNMP timeout",
            )
            db.session.add(sample)
            db.session.commit()

            context = _build_latency_context(device, MultiDict())
            self.assertTrue(context["has_latency_samples"])
            self.assertEqual(context["ping_total"], 1)
            self.assertEqual(context["ping_ok"], 0)
            self.assertEqual(context["ping_failure_series"], [True])
            self.assertEqual(context["latency_series"], [None])

    def test_extract_snmp_diagnostics_deduplicates_meta_errors(self) -> None:
        with self.app.app_context():
            device = self._create_device("192.0.2.32")
            sample = DeviceSnmpSample(
                device_id=device.id,
                collected_at=datetime.utcnow(),
                success=False,
                data={
                    "_meta": {
                        "snmp_diagnostics": ["Unresolved MIB symbol", "Unresolved MIB symbol"],
                        "snmp_error": "Unresolved MIB symbol",
                    }
                },
                error="SNMP failure",
            )
            diagnostics = _extract_snmp_diagnostics(sample)
            self.assertEqual(diagnostics, ["Unresolved MIB symbol"])

    def test_snmp_data_view_context_includes_diagnostics_list(self) -> None:
        with self.app.app_context():
            device = self._create_device("192.0.2.33")
            sample = DeviceSnmpSample(
                device_id=device.id,
                collected_at=datetime.utcnow(),
                success=False,
                data={
                    "_meta": {
                        "snmp_enabled": True,
                        "snmp_diagnostics": ["MIB resolution failed for 1.3.6.1.4.1"],
                    }
                },
                error="SNMP poll failed",
            )
            db.session.add(sample)
            db.session.commit()

            with self.app.test_request_context(f"/device_manager/{device.id}/snmp"):
                with patch(
                    "yaar.routes.devices.render_template",
                    side_effect=lambda _template, **kwargs: kwargs,
                ):
                    context = snmp_data(device.id)

            samples = context["samples"]
            self.assertEqual(len(samples), 1)
            self.assertEqual(
                samples[0].diagnostic_errors,
                ["MIB resolution failed for 1.3.6.1.4.1"],
            )

    def test_device_manager_live_snapshot_returns_current_device_state(self) -> None:
        with self.app.app_context():
            device = self._create_device("192.0.2.34")
            device.status = "Online"
            device.manufacturer = "Cisco"
            device.model = "Catalyst 9300"
            device.last_ping_result_at = datetime.utcnow()
            device.last_ping_success = True
            db.session.commit()

            with self.app.test_request_context(
                f"/device_manager/live_snapshot?ids={device.id}"
            ):
                response = device_manager_live_snapshot()

        payload = response.get_json()
        self.assertIsInstance(payload, dict)
        self.assertTrue(payload.get("ok"))
        devices = payload.get("devices")
        self.assertIsInstance(devices, list)
        self.assertEqual(len(devices), 1)
        snapshot = devices[0]
        self.assertEqual(snapshot.get("id"), device.id)
        self.assertEqual(snapshot.get("status"), "Online")
        self.assertEqual(snapshot.get("manufacturer"), "Cisco")
        self.assertEqual(snapshot.get("model"), "Catalyst 9300")
        summary = snapshot.get("summary")
        self.assertIsInstance(summary, dict)
        self.assertIs(summary.get("ping_online"), True)
        self.assertIn("Online", str(summary.get("search_text")))

    def test_device_manager_live_snapshot_includes_device_alerts(self) -> None:
        with self.app.app_context():
            device = self._create_device("192.0.2.36")
            now = datetime.utcnow()
            device.status = "Warning"
            device.last_updated = now
            device.last_ping_result_at = now
            device.last_ping_success = True
            device.last_ping_latency_ms = 85.0
            db.session.add(
                DeviceInterface(
                    device_id=device.id,
                    if_index=1,
                    name="GigabitEthernet0/1",
                    admin_status=1,
                    oper_status=2,
                    is_monitored=True,
                )
            )
            db.session.add_all(
                [
                    DevicePingSample(
                        device_id=device.id,
                        collected_at=now - timedelta(minutes=1),
                        success=True,
                        latency_ms=85.0,
                    ),
                    DevicePingSample(
                        device_id=device.id,
                        collected_at=now - timedelta(minutes=2),
                        success=False,
                        latency_ms=None,
                    ),
                    DevicePingSample(
                        device_id=device.id,
                        collected_at=now - timedelta(minutes=3),
                        success=True,
                        latency_ms=12.0,
                    ),
                    DeviceSnmpSample(
                        device_id=device.id,
                        collected_at=now - timedelta(minutes=1),
                        success=False,
                        data={},
                        error="SNMP timeout",
                    ),
                ]
            )
            db.session.commit()

            with self.app.test_request_context(
                f"/device_manager/live_snapshot?ids={device.id}"
            ):
                response = device_manager_live_snapshot()

        payload = response.get_json()
        self.assertIsInstance(payload, dict)
        devices = payload.get("devices")
        self.assertIsInstance(devices, list)
        self.assertEqual(len(devices), 1)
        summary = devices[0].get("summary")
        self.assertIsInstance(summary, dict)
        alerts = summary.get("alerts")
        self.assertIsInstance(alerts, list)
        self.assertEqual(summary.get("alerts_count"), 4)
        self.assertTrue(
            any("Ping loss" in str(alert) for alert in alerts),
            alerts,
        )
        self.assertTrue(
            any("latency spikes" in str(alert) for alert in alerts),
            alerts,
        )
        self.assertTrue(
            any("SNMP response" in str(alert) for alert in alerts),
            alerts,
        )
        self.assertTrue(
            any("interfaces down" in str(alert) for alert in alerts),
            alerts,
        )

    def test_device_interfaces_data_returns_selected_interface_summary(self) -> None:
        with self.app.app_context():
            device = self._create_device("192.0.2.35")
            sampled_at = datetime.utcnow()
            interface = DeviceInterface(
                device_id=device.id,
                if_index=7,
                name="GigabitEthernet0/1",
                descr="GigabitEthernet0/1",
                alias="Uplink",
                admin_status=1,
                oper_status=1,
                mtu=1500,
                speed_bps=1_000_000_000,
                high_speed_mbps=1000,
                in_bps=125_000_000.0,
                out_bps=62_500_000.0,
                utilization_pct=12.5,
                last_polled_at=sampled_at,
            )
            db.session.add(interface)
            db.session.commit()
            db.session.add(
                DeviceInterfaceSample(
                    interface_id=interface.id,
                    collected_at=sampled_at,
                    admin_status=1,
                    oper_status=1,
                    in_bps=125_000_000.0,
                    out_bps=62_500_000.0,
                    utilization_pct=12.5,
                    in_errors=3,
                    out_errors=2,
                    in_discards=1,
                    out_discards=0,
                )
            )
            db.session.commit()

            with self.app.test_request_context(
                f"/device/{device.id}/interfaces/data?if_index={interface.if_index}"
            ):
                with patch(
                    "yaar.routes.devices.url_for",
                    side_effect=lambda endpoint, **kwargs: (
                        f"/device/{kwargs['device_id']}/interfaces/"
                        f"{kwargs['if_index']}/monitoring"
                    ),
                ):
                    response = device_interfaces_data(device.id)

        payload = response.get_json()
        self.assertIsInstance(payload, dict)
        self.assertTrue(payload.get("ok"))
        self.assertEqual(payload.get("selected_if_index"), interface.if_index)
        selected_interface = payload.get("selected_interface")
        self.assertIsInstance(selected_interface, dict)
        self.assertEqual(selected_interface.get("name"), "GigabitEthernet0/1")
        self.assertEqual(selected_interface.get("description"), "Uplink")
        self.assertEqual(selected_interface.get("oper_status"), "Up")
        self.assertEqual(selected_interface.get("in_bps"), "125.0 Mbps")
        self.assertEqual(selected_interface.get("out_bps"), "62.5 Mbps")
        interfaces = payload.get("interfaces")
        self.assertIsInstance(interfaces, list)
        self.assertEqual(len(interfaces), 1)
        self.assertEqual(interfaces[0].get("status_label"), "Up")
        throughput_in = payload.get("throughput_in")
        throughput_out = payload.get("throughput_out")
        self.assertIsInstance(throughput_in, list)
        self.assertIsInstance(throughput_out, list)
        self.assertIn(125_000_000.0, throughput_in)
        self.assertIn(62_500_000.0, throughput_out)
        self.assertTrue(payload.get("has_samples"))


if __name__ == "__main__":
    unittest.main()
