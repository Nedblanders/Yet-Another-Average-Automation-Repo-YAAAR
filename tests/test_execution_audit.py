import importlib.util
import sys
import types
import unittest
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


from yaar.routes.main import script_launcher_execute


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

        login_manager = LoginManager()
        login_manager.init_app(self.app)
        self.user = _ExecutionTestUser(7)

        @login_manager.user_loader
        def load_user(user_id: str):
            if user_id == str(self.user.id):
                return self.user
            return None

    def test_unimplemented_execution_path_is_audited(self) -> None:
        with self.app.test_request_context(
            "/api/script_launcher/execute",
            method="POST",
        ):
            login_user(self.user)
            with patch("yaar.routes.main.record_audit_event") as mock_record:
                response, status_code = script_launcher_execute()

        self.assertEqual(status_code, 501)
        payload = response.get_json()
        self.assertFalse(payload.get("ok"))
        self.assertEqual(
            payload.get("error"),
            "Script execution workflow is not implemented yet.",
        )
        self.assertEqual(mock_record.call_count, 1)
        kwargs = mock_record.call_args.kwargs
        self.assertEqual(kwargs.get("event_type"), "execution_attempt_denied")
        details = kwargs.get("details") or {}
        self.assertEqual(details.get("reason"), "workflow_unimplemented")


if __name__ == "__main__":
    unittest.main()
