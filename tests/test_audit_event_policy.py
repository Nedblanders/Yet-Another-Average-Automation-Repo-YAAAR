import importlib.util
import sys
import types
import unittest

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


import yaar.models  # noqa: F401
from yaar.extensions import db
from yaar.models import AuditEvent


class AuditEventPolicyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.app = Flask(__name__)
        cls.app.config["TESTING"] = True
        cls.app.config["SECRET_KEY"] = "audit-policy-tests"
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
            AuditEvent.query.delete()
            db.session.commit()

    def tearDown(self) -> None:
        with self.app.app_context():
            db.session.remove()

    def test_audit_event_is_immutable_on_update(self) -> None:
        with self.app.app_context():
            event = AuditEvent(
                actor_id=None,
                event_type="test_event",
                entity_type="test_entity",
            )
            db.session.add(event)
            db.session.commit()

            event.event_type = "mutated_event"
            with self.assertRaises(ValueError):
                db.session.commit()
            db.session.rollback()

    def test_audit_event_is_immutable_on_delete(self) -> None:
        with self.app.app_context():
            event = AuditEvent(
                actor_id=None,
                event_type="test_event",
                entity_type="test_entity",
            )
            db.session.add(event)
            db.session.commit()

            db.session.delete(event)
            with self.assertRaises(ValueError):
                db.session.commit()
            db.session.rollback()


if __name__ == "__main__":
    unittest.main()
