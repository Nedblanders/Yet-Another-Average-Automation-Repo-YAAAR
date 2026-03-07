import importlib.util
import sys
import types
import unittest
from datetime import datetime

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
from yaar import security
from yaar.extensions import db
from yaar.models import Device, SecretStore, SshHostKey, User
from yaar.routes.settings import (
    approve_ssh_host_key,
    delete_ssh_host_key,
    enroll_ssh_host_key,
    reject_ssh_host_key,
    rotate_device_secret_route,
)
from yaar.security import FERNET_AVAILABLE

try:
    from cryptography.fernet import Fernet
except Exception:  # pragma: no cover - cryptography optional
    Fernet = None


class SecurityWorkflowTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.app = Flask(__name__)
        cls.app.config["TESTING"] = True
        cls.app.config["SECRET_KEY"] = "security-workflow-tests"
        cls.app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
        cls.app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
        cls.app.config["WTF_CSRF_ENABLED"] = False
        if FERNET_AVAILABLE and Fernet is not None:
            cls.app.config["SNMP_COMMUNITY_KEY"] = Fernet.generate_key().decode("utf-8")
        db.init_app(cls.app)
        login_manager = LoginManager()
        login_manager.init_app(cls.app)

        @login_manager.user_loader
        def load_user(user_id: str):
            return db.session.get(User, int(user_id))

        cls.app.add_url_rule("/settings", endpoint="main.settings", view_func=lambda: "ok")

        with cls.app.app_context():
            db.create_all()

    @classmethod
    def tearDownClass(cls) -> None:
        with cls.app.app_context():
            db.session.remove()
            db.drop_all()

    def setUp(self) -> None:
        with self.app.app_context():
            SshHostKey.query.delete()
            SecretStore.query.delete()
            Device.query.delete()
            User.query.delete()
            db.session.commit()
            admin = User(
                username="admin",
                email="admin@example.com",
                is_admin=True,
                password_hash="hash",
            )
            db.session.add(admin)
            db.session.commit()
            self.admin_id = int(admin.id)
        security._get_fernet.cache_clear()

    def tearDown(self) -> None:
        with self.app.app_context():
            db.session.remove()

    def _create_device(self) -> int:
        device = Device(
            hostname="router-security",
            ip_address="192.0.2.77",
            managament_ip="192.0.2.77",
            last_updated=datetime.utcnow(),
            status="Unknown",
            alive_check_method="snmpv2",
        )
        db.session.add(device)
        db.session.commit()
        return int(device.id)

    def test_host_key_enroll_and_approve_supersedes_previous_key(self) -> None:
        with self.app.app_context():
            admin = db.session.get(User, self.admin_id)
            with self.app.test_request_context(
                "/settings/ssh_host_keys/enroll",
                method="POST",
                data={
                    "hostname": "router1.example",
                    "port": "22",
                    "public_key": "ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIK4f4Q6x2JjX9t9nqP9o4wXbGfP0zZL5d9Kq4M0NfXh2",
                },
            ):
                login_user(admin)
                response = enroll_ssh_host_key()
            self.assertEqual(response.status_code, 302)
            first_key = SshHostKey.query.first()
            self.assertIsNotNone(first_key)
            self.assertEqual(first_key.status, "pending")

            with self.app.test_request_context(
                f"/settings/ssh_host_keys/{first_key.id}/approve",
                method="POST",
                data={},
            ):
                login_user(admin)
                approve_response = approve_ssh_host_key(first_key.id)
            self.assertEqual(approve_response.status_code, 302)
            first_key = db.session.get(SshHostKey, first_key.id)
            self.assertEqual(first_key.status, "approved")

            with self.app.test_request_context(
                "/settings/ssh_host_keys/enroll",
                method="POST",
                data={
                    "hostname": "router1.example",
                    "port": "22",
                    "public_key": "ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIOPqJqQ0JOr4fWi4f4t9nqP9o4wXbGfP0zZL5d9Kq4M1",
                },
            ):
                login_user(admin)
                second_enroll = enroll_ssh_host_key()
            self.assertEqual(second_enroll.status_code, 302)
            self.assertEqual(SshHostKey.query.count(), 2)
            second_key = (
                SshHostKey.query.order_by(SshHostKey.id.desc()).first()
            )
            self.assertEqual(second_key.status, "pending")

            with self.app.test_request_context(
                f"/settings/ssh_host_keys/{second_key.id}/approve",
                method="POST",
                data={},
            ):
                login_user(admin)
                second_approve = approve_ssh_host_key(second_key.id)
            self.assertEqual(second_approve.status_code, 302)

            first_key = db.session.get(SshHostKey, first_key.id)
            second_key = db.session.get(SshHostKey, second_key.id)
            self.assertEqual(first_key.status, "rejected")
            self.assertEqual(second_key.status, "approved")

    def test_host_key_reject_updates_status(self) -> None:
        with self.app.app_context():
            admin = db.session.get(User, self.admin_id)
            host_key = SshHostKey(
                hostname="router2.example",
                port=22,
                key_type="ssh-ed25519",
                key_data="AAAAC3NzaC1lZDI1NTE5AAAAIBW0v0nkMtlGzN2Q4upW6E0k3nVn4q7hM0O2U5M9n2Rk",
                fingerprint_sha256="SHA256:dummy1",
                status="pending",
                source="manual",
            )
            db.session.add(host_key)
            db.session.commit()

            with self.app.test_request_context(
                f"/settings/ssh_host_keys/{host_key.id}/reject",
                method="POST",
                data={"comment": "Failed verification"},
            ):
                login_user(admin)
                response = reject_ssh_host_key(host_key.id)
            self.assertEqual(response.status_code, 302)
            host_key = db.session.get(SshHostKey, host_key.id)
            self.assertEqual(host_key.status, "rejected")
            self.assertEqual(host_key.comment, "Failed verification")

    def test_host_key_delete_removes_record(self) -> None:
        with self.app.app_context():
            admin = db.session.get(User, self.admin_id)
            host_key = SshHostKey(
                hostname="router-delete.example",
                port=22,
                key_type="ssh-ed25519",
                key_data="AAAAC3NzaC1lZDI1NTE5AAAAIK0m5m8x2lY0Q0x8dF6wL9m3wA2r7dT1P5q3f2y9s7Ab",
                fingerprint_sha256="SHA256:delete-me",
                status="approved",
                source="manual",
            )
            db.session.add(host_key)
            db.session.commit()
            host_key_id = int(host_key.id)

            with self.app.test_request_context(
                f"/settings/ssh_host_keys/{host_key_id}/delete",
                method="POST",
                data={},
            ):
                login_user(admin)
                response = delete_ssh_host_key(host_key_id)
            self.assertEqual(response.status_code, 302)
            self.assertIsNone(db.session.get(SshHostKey, host_key_id))

    @unittest.skipUnless(FERNET_AVAILABLE and Fernet is not None, "cryptography not available")
    def test_secret_rotation_creates_new_secret_and_deactivates_old(self) -> None:
        with self.app.app_context():
            admin = db.session.get(User, self.admin_id)
            device_id = self._create_device()
            device = db.session.get(Device, device_id)
            device.snmp_community = "old-community"
            db.session.add(device)
            db.session.commit()
            old_secret_id = int(device.snmp_secret_id)

            with self.app.test_request_context(
                "/settings/secrets/rotate",
                method="POST",
                data={
                    "device_id": str(device_id),
                    "secret_type": "snmpv2",
                    "new_secret": "new-community",
                    "reason": "rotation test",
                },
            ):
                login_user(admin)
                response = rotate_device_secret_route()
            self.assertEqual(response.status_code, 302)

            db.session.expire_all()
            device = db.session.get(Device, device_id)
            new_secret_id = int(device.snmp_secret_id)
            self.assertNotEqual(old_secret_id, new_secret_id)
            old_secret = db.session.get(SecretStore, old_secret_id)
            new_secret = db.session.get(SecretStore, new_secret_id)
            self.assertFalse(bool(old_secret.active))
            self.assertTrue(bool(new_secret.active))


if __name__ == "__main__":
    unittest.main()
