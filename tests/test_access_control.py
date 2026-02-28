import unittest
import importlib.util
import sys
import types
from unittest.mock import patch

from flask import Flask, jsonify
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

from yaar.access_control import (
    execution_enabled_required,
    log_failed_login,
    require_admin,
)


class _TestUser(UserMixin):
    def __init__(self, user_id: int, is_admin: bool) -> None:
        self.id = user_id
        self.is_admin = is_admin


class AccessControlTests(unittest.TestCase):
    def setUp(self) -> None:
        self.app = Flask(__name__)
        self.app.config["SECRET_KEY"] = "test-secret"
        self.app.config["TESTING"] = True
        self.app.config["SCRIPT_EXECUTION_ENABLED"] = False

        self.users = {
            "admin": _TestUser(1, True),
            "user": _TestUser(2, False),
        }

        login_manager = LoginManager()
        login_manager.init_app(self.app)

        @login_manager.user_loader
        def load_user(user_id: str):
            for user in self.users.values():
                if str(user.id) == user_id:
                    return user
            return None

        @self.app.route("/login/<role>")
        def login_route(role: str):
            user = self.users["admin"] if role == "admin" else self.users["user"]
            login_user(user)
            return "ok"

        @self.app.route("/admin-json")
        def admin_json_route():
            denial_response = require_admin(response_mode="json")
            if denial_response:
                return denial_response
            return jsonify({"ok": True})

        @self.app.route("/execute", methods=["POST"])
        @execution_enabled_required(response_mode="json")
        def execute_route():
            return jsonify({"ok": True})

        self.client = self.app.test_client()

    def test_require_admin_denies_unauthenticated_and_logs(self) -> None:
        with patch("yaar.access_control.record_audit_event") as mock_record:
            response = self.client.get("/admin-json")
        self.assertEqual(response.status_code, 403)
        self.assertEqual(response.get_json().get("error"), "Admin access required.")
        self.assertEqual(mock_record.call_count, 1)
        self.assertEqual(
            mock_record.call_args.kwargs.get("event_type"),
            "auth_unauthorized",
        )

    def test_require_admin_denies_non_admin_and_logs(self) -> None:
        self.client.get("/login/user")
        with patch("yaar.access_control.record_audit_event") as mock_record:
            response = self.client.get("/admin-json")
        self.assertEqual(response.status_code, 403)
        self.assertEqual(response.get_json().get("error"), "Admin access required.")
        self.assertEqual(mock_record.call_count, 1)
        self.assertEqual(
            mock_record.call_args.kwargs.get("event_type"),
            "auth_forbidden",
        )

    def test_execution_blocked_when_feature_disabled_and_logged(self) -> None:
        with patch("yaar.access_control.record_audit_event") as mock_record:
            response = self.client.post("/execute")
        self.assertEqual(response.status_code, 403)
        self.assertEqual(
            response.get_json().get("error"),
            "Script execution is disabled.",
        )
        self.assertEqual(mock_record.call_count, 1)
        self.assertEqual(
            mock_record.call_args.kwargs.get("event_type"),
            "execution_blocked",
        )

    def test_execution_allowed_when_feature_enabled(self) -> None:
        self.app.config["SCRIPT_EXECUTION_ENABLED"] = True
        with patch("yaar.access_control.record_audit_event") as mock_record:
            response = self.client.post("/execute")
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.get_json().get("ok"))
        mock_record.assert_not_called()

    def test_failed_login_logging_includes_identifier(self) -> None:
        with self.app.test_request_context("/login", method="POST"):
            with patch("yaar.access_control.record_audit_event") as mock_record:
                log_failed_login("TestUser@Example.Com")
        self.assertEqual(mock_record.call_count, 1)
        kwargs = mock_record.call_args.kwargs
        self.assertEqual(kwargs.get("event_type"), "auth_login_failed")
        details = kwargs.get("details") or {}
        self.assertEqual(details.get("identifier"), "testuser@example.com")


if __name__ == "__main__":
    unittest.main()
