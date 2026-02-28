import importlib.util
import sys
import types
import unittest
from datetime import datetime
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
from yaar.models import Device, DevicePingSample, DeviceSnmpSample
from yaar.routes.devices import (
    _build_latency_context,
    _extract_snmp_diagnostics,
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


if __name__ == "__main__":
    unittest.main()
