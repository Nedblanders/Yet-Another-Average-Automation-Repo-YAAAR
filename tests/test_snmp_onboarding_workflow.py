import importlib.util
import sys
import types
import unittest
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
from yaar import security
from yaar.extensions import db
from yaar.models import Device
from yaar.routes.devices import (
    snmp_onboard_enroll,
    snmp_onboard_preview,
    snmp_onboard_test,
)
from yaar.security import FERNET_AVAILABLE

try:
    from cryptography.fernet import Fernet
except Exception:  # pragma: no cover - optional dependency guard
    Fernet = None


@unittest.skipUnless(FERNET_AVAILABLE and Fernet is not None, "cryptography not available")
class SnmpOnboardingWorkflowTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.app = Flask(__name__)
        cls.app.config["TESTING"] = True
        cls.app.config["SECRET_KEY"] = "snmp-onboarding-tests"
        cls.app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
        cls.app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
        cls.app.config["WTF_CSRF_ENABLED"] = False
        cls.app.config["SNMP_COMMUNITY_KEY"] = Fernet.generate_key().decode("utf-8")
        cls.app.config["SNMP_TIMEOUT_SECONDS"] = 1
        cls.app.config["SNMP_RETRIES"] = 1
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
        security._get_fernet.cache_clear()
        self.snmp_preview_data = {
            "sysName": "edge-r1",
            "sysDescr": "Cisco IOS XE",
            "serial_number": "FTX1234A1BC",
            "manufacturer": "Cisco",
            "model": "C9300-24T",
            "firmware_version": "17.9.3",
            "sysLocation": "LAB",
            "default_gateway": "192.0.2.1",
        }

    def tearDown(self) -> None:
        with self.app.app_context():
            db.session.remove()

    def test_snmpv2_test_preview_and_enroll_flow(self) -> None:
        with self.app.app_context():
            with patch(
                "yaar.routes.devices.check_snmp_availability",
                return_value=(True, None),
            ), patch(
                "yaar.forms.check_snmp_availability",
                return_value=(True, None),
            ), patch(
                "yaar.routes.devices.fetch_snmp_data",
                return_value=(True, {"sysName": "edge-r1", "sysDescr": "Cisco IOS XE"}, None),
            ), patch(
                "yaar.routes.devices._fetch_onboarding_snmp_data",
                return_value=(True, self.snmp_preview_data, None),
            ), patch(
                "yaar.routes.devices._queue_device_poll_job",
                return_value=True,
            ) as queue_mock:
                with self.app.test_request_context(
                    "/device_manager/snmp_test",
                    method="POST",
                    json={
                        "ip_address": "192.0.2.10",
                        "snmp_mode": "snmpv2",
                        "snmp_community": "public",
                    },
                ):
                    test_response = snmp_onboard_test()
                self.assertTrue(test_response.get_json().get("ok"))

                with self.app.test_request_context(
                    "/device_manager/snmp_preview",
                    method="POST",
                    json={
                        "ip_address": "192.0.2.10",
                        "snmp_mode": "snmpv2",
                        "snmp_community": "public",
                    },
                ):
                    preview_response = snmp_onboard_preview()
                preview_payload = preview_response.get_json()
                self.assertTrue(preview_payload.get("ok"))
                fields = preview_payload.get("fields") or {}
                self.assertEqual(fields.get("hostname"), "edge-r1")

                with self.app.test_request_context(
                    "/device_manager/snmp_enroll",
                    method="POST",
                    data={
                        "snmp_ip_address": "192.0.2.10",
                        "snmp_onboard_mode": "snmpv2",
                        "snmp_onboard_community": "public",
                        "snmp_onboard_port": "161",
                        "snmp_preview_hostname": fields.get("hostname") or "edge-r1",
                        "snmp_preview_serial_number": fields.get("serial_number") or "",
                        "snmp_preview_manufacturer": fields.get("manufacturer") or "",
                        "snmp_preview_model": fields.get("model") or "",
                        "snmp_preview_firmware_version": fields.get("firmware_version") or "",
                        "snmp_preview_system_description": fields.get("system_description") or "",
                        "snmp_preview_system_location": fields.get("system_location") or "",
                        "snmp_preview_management_default_gateway": fields.get("management_default_gateway") or "",
                    },
                ):
                    enroll_response = snmp_onboard_enroll()
                if isinstance(enroll_response, tuple):
                    enroll_http, enroll_status = enroll_response
                else:
                    enroll_http, enroll_status = enroll_response, 200
                self.assertEqual(
                    enroll_status,
                    200,
                    msg=(enroll_http.get_json() or {}).get("error"),
                )
                enroll_payload = enroll_http.get_json()
                self.assertTrue(enroll_payload.get("ok"))
                self.assertTrue(
                    queue_mock.called,
                    msg="SNMPv2 onboarding should queue the initial monitoring poll.",
                )
                device = Device.query.filter_by(ip_address="192.0.2.10").first()
                self.assertIsNotNone(device)
                self.assertEqual(device.alive_check_method, "snmpv2")

    def test_snmpv3_preview_and_enroll_flow(self) -> None:
        with self.app.app_context():
            with patch(
                "yaar.routes.devices.check_snmp_availability",
                return_value=(True, None),
            ), patch(
                "yaar.forms.check_snmp_availability",
                return_value=(True, None),
            ), patch(
                "yaar.routes.devices._fetch_onboarding_snmp_data",
                return_value=(True, self.snmp_preview_data, None),
            ), patch(
                "yaar.routes.devices._queue_device_poll_job",
                return_value=True,
            ) as queue_mock:
                with self.app.test_request_context(
                    "/device_manager/snmp_preview",
                    method="POST",
                    json={
                        "ip_address": "192.0.2.11",
                        "snmp_mode": "snmpv3",
                        "snmp_v3_user": "monitor",
                        "snmp_v3_auth_protocol": "sha",
                        "snmp_v3_auth_key": "auth-pass-123",
                        "snmp_v3_priv_protocol": "aes",
                        "snmp_v3_priv_key": "priv-pass-123",
                    },
                ):
                    preview_response = snmp_onboard_preview()
                preview_payload = preview_response.get_json()
                self.assertTrue(preview_payload.get("ok"))
                fields = preview_payload.get("fields") or {}

                with self.app.test_request_context(
                    "/device_manager/snmp_enroll",
                    method="POST",
                    data={
                        "snmp_ip_address": "192.0.2.11",
                        "snmp_onboard_mode": "snmpv3",
                        "snmp_onboard_port": "161",
                        "snmp_onboard_v3_user": "monitor",
                        "snmp_onboard_v3_auth_protocol": "sha",
                        "snmp_onboard_v3_auth_key": "auth-pass-123",
                        "snmp_onboard_v3_priv_protocol": "aes",
                        "snmp_onboard_v3_priv_key": "priv-pass-123",
                        "snmp_preview_hostname": fields.get("hostname") or "edge-r1",
                        "snmp_preview_serial_number": fields.get("serial_number") or "",
                        "snmp_preview_manufacturer": fields.get("manufacturer") or "",
                        "snmp_preview_model": fields.get("model") or "",
                        "snmp_preview_firmware_version": fields.get("firmware_version") or "",
                        "snmp_preview_system_description": fields.get("system_description") or "",
                        "snmp_preview_system_location": fields.get("system_location") or "",
                        "snmp_preview_management_default_gateway": fields.get("management_default_gateway") or "",
                    },
                ):
                    enroll_response = snmp_onboard_enroll()
                if isinstance(enroll_response, tuple):
                    enroll_http, enroll_status = enroll_response
                else:
                    enroll_http, enroll_status = enroll_response, 200
                self.assertEqual(
                    enroll_status,
                    200,
                    msg=(enroll_http.get_json() or {}).get("error"),
                )
                enroll_payload = enroll_http.get_json()
                self.assertTrue(enroll_payload.get("ok"))
                self.assertTrue(
                    queue_mock.called,
                    msg="SNMPv3 onboarding should queue the initial monitoring poll.",
                )
                device = Device.query.filter_by(ip_address="192.0.2.11").first()
                self.assertIsNotNone(device)
                self.assertEqual(device.alive_check_method, "snmpv3")
                self.assertEqual(device.snmp_v3_user, "monitor")

    def test_snmpv3_test_rejects_privacy_without_auth_protocol(self) -> None:
        with self.app.app_context():
            with patch(
                "yaar.routes.devices.check_snmp_availability",
                return_value=(True, None),
            ):
                with self.app.test_request_context(
                    "/device_manager/snmp_test",
                    method="POST",
                    json={
                        "ip_address": "192.0.2.12",
                        "snmp_mode": "snmpv3",
                        "snmp_v3_user": "monitor",
                        "snmp_v3_auth_protocol": "none",
                        "snmp_v3_priv_protocol": "aes",
                        "snmp_v3_priv_key": "priv-pass-123",
                    },
                ):
                    response, status_code = snmp_onboard_test()
                self.assertEqual(status_code, 400)
                self.assertIn(
                    "privacy protocol requires an auth protocol",
                    (response.get_json().get("error") or "").lower(),
                )

    def test_snmpv3_preview_rejects_missing_auth_key(self) -> None:
        with self.app.app_context():
            with patch(
                "yaar.routes.devices.check_snmp_availability",
                return_value=(True, None),
            ):
                with self.app.test_request_context(
                    "/device_manager/snmp_preview",
                    method="POST",
                    json={
                        "ip_address": "192.0.2.13",
                        "snmp_mode": "snmpv3",
                        "snmp_v3_user": "monitor",
                        "snmp_v3_auth_protocol": "sha",
                        "snmp_v3_priv_protocol": "none",
                    },
                ):
                    response, status_code = snmp_onboard_preview()
                self.assertEqual(status_code, 400)
                self.assertIn(
                    "auth key is required",
                    (response.get_json().get("error") or "").lower(),
                )

    def test_snmpv3_enroll_rejects_missing_privacy_key(self) -> None:
        with self.app.app_context():
            with patch(
                "yaar.routes.devices.check_snmp_availability",
                return_value=(True, None),
            ):
                with self.app.test_request_context(
                    "/device_manager/snmp_enroll",
                    method="POST",
                    data={
                        "snmp_ip_address": "192.0.2.14",
                        "snmp_onboard_mode": "snmpv3",
                        "snmp_onboard_v3_user": "monitor",
                        "snmp_onboard_v3_auth_protocol": "sha",
                        "snmp_onboard_v3_auth_key": "auth-pass-123",
                        "snmp_onboard_v3_priv_protocol": "aes",
                        "snmp_preview_hostname": "edge-r1",
                    },
                ):
                    response, status_code = snmp_onboard_enroll()
                self.assertEqual(status_code, 400)
                self.assertIn(
                    "privacy key is required",
                    (response.get_json().get("error") or "").lower(),
                )


if __name__ == "__main__":
    unittest.main()
