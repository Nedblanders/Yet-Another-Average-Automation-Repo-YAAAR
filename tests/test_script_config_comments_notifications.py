import importlib.util
import sys
import types
import unittest

from flask import Flask
from flask_login import login_user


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
from yaar.extensions import db, login_manager
from yaar.models import Script, User, UserNotification
from yaar.routes.scripts import (
    add_configuration_comment,
    add_script_comment,
    mark_notification_read,
)


class ScriptConfigCommentsAndNotificationsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.app = Flask(__name__)
        cls.app.config["TESTING"] = True
        cls.app.config["SECRET_KEY"] = "script-config-comment-tests"
        cls.app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
        cls.app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
        cls.app.config["WTF_CSRF_ENABLED"] = False
        db.init_app(cls.app)
        login_manager.init_app(cls.app)
        cls.app.add_url_rule(
            "/notifications",
            endpoint="main.notifications",
            view_func=lambda: "ok",
        )

        @login_manager.user_loader
        def load_user(user_id: str):
            return db.session.get(User, int(user_id))

        with cls.app.app_context():
            db.create_all()

    @classmethod
    def tearDownClass(cls) -> None:
        with cls.app.app_context():
            db.session.remove()
            db.drop_all()

    def setUp(self) -> None:
        with self.app.app_context():
            UserNotification.query.delete()
            Script.query.delete()
            User.query.delete()
            db.session.commit()

    def tearDown(self) -> None:
        with self.app.app_context():
            db.session.remove()

    def _create_user(self, username: str, *, is_admin: bool = True) -> int:
        user = User(
            username=username,
            email=f"{username}@example.com",
            is_admin=is_admin,
            password_hash="test-hash",
        )
        db.session.add(user)
        db.session.flush()
        return int(user.id)

    def _create_script(self, *, name: str, owner_id: int, doc_type: str) -> int:
        if doc_type == "config":
            comments = {
                "items": [],
                "dynamic_values": [],
                "config_meta": {
                    "vendor": "cisco",
                    "applicability": "",
                    "target_model": "",
                    "config_type": "full",
                },
                "doc_type": "config",
            }
        else:
            comments = {"items": [], "dynamic_values": []}
        script = Script(
            name=name,
            commands="line 1\nline 2",
            creator_id=owner_id,
            last_modified_by_id=owner_id,
            comments=comments,
        )
        db.session.add(script)
        db.session.flush()
        return int(script.id)

    def _post_script_comment(
        self,
        *,
        script_id: int,
        actor_id: int,
        message: str,
        line: int = 1,
        parent_id: str | None = None,
    ):
        payload = {"message": message, "line": line}
        if parent_id:
            payload["parent_id"] = parent_id
        with self.app.test_request_context(
            f"/script_manager/api/scripts/{script_id}/comment",
            method="POST",
            json=payload,
        ):
            actor = db.session.get(User, actor_id)
            login_user(actor)
            return add_script_comment(script_id)

    def _post_configuration_comment(
        self,
        *,
        config_id: int,
        actor_id: int,
        message: str,
        line: int = 1,
        parent_id: str | None = None,
    ):
        payload = {"message": message, "line": line}
        if parent_id:
            payload["parent_id"] = parent_id
        with self.app.test_request_context(
            f"/configuration_manager/api/configurations/{config_id}/comment",
            method="POST",
            json=payload,
        ):
            actor = db.session.get(User, actor_id)
            login_user(actor)
            return add_configuration_comment(config_id)

    def _ack_notification(self, *, notification_id: int, actor_id: int):
        with self.app.test_request_context(
            f"/notifications/{notification_id}/mark_read",
            method="POST",
            data={},
        ):
            actor = db.session.get(User, actor_id)
            login_user(actor)
            return mark_notification_read(notification_id)

    def test_configuration_comment_is_persisted(self) -> None:
        with self.app.app_context():
            owner_id = self._create_user("owner_cfg")
            reviewer_id = self._create_user("reviewer_cfg")
            config_id = self._create_script(
                name="Config Persistence",
                owner_id=owner_id,
                doc_type="config",
            )
            db.session.commit()

            response = self._post_configuration_comment(
                config_id=config_id,
                actor_id=reviewer_id,
                message="Persist this config comment",
                line=2,
            )
            self.assertEqual(response.status_code, 200)

            config = db.session.get(Script, config_id)
            comments = (config.comments or {}).get("items", [])
            self.assertEqual(len(comments), 1)
            self.assertEqual(comments[0].get("message"), "Persist this config comment")
            self.assertEqual(comments[0].get("line"), 2)

    def test_script_comment_is_persisted(self) -> None:
        with self.app.app_context():
            owner_id = self._create_user("owner_script")
            reviewer_id = self._create_user("reviewer_script")
            script_id = self._create_script(
                name="Script Persistence",
                owner_id=owner_id,
                doc_type="script",
            )
            db.session.commit()

            response = self._post_script_comment(
                script_id=script_id,
                actor_id=reviewer_id,
                message="Persist this script comment",
            )
            self.assertEqual(response.status_code, 200)

            script = db.session.get(Script, script_id)
            comments = (script.comments or {}).get("items", [])
            self.assertEqual(len(comments), 1)
            self.assertEqual(comments[0].get("message"), "Persist this script comment")

    def test_non_admin_can_comment_on_configuration(self) -> None:
        with self.app.app_context():
            owner_id = self._create_user("owner_cfg_user")
            user_id = self._create_user("user_cfg_commenter", is_admin=False)
            config_id = self._create_script(
                name="Config User Comment",
                owner_id=owner_id,
                doc_type="config",
            )
            db.session.commit()

            response = self._post_configuration_comment(
                config_id=config_id,
                actor_id=user_id,
                message="User-level config comment",
            )
            self.assertEqual(response.status_code, 200)

            config = db.session.get(Script, config_id)
            comments = (config.comments or {}).get("items", [])
            self.assertEqual(len(comments), 1)
            self.assertEqual(comments[0].get("author_id"), user_id)

    def test_non_admin_can_comment_on_script(self) -> None:
        with self.app.app_context():
            owner_id = self._create_user("owner_script_user")
            user_id = self._create_user("user_script_commenter", is_admin=False)
            script_id = self._create_script(
                name="Script User Comment",
                owner_id=owner_id,
                doc_type="script",
            )
            db.session.commit()

            response = self._post_script_comment(
                script_id=script_id,
                actor_id=user_id,
                message="User-level script comment",
            )
            self.assertEqual(response.status_code, 200)

            script = db.session.get(Script, script_id)
            comments = (script.comments or {}).get("items", [])
            self.assertEqual(len(comments), 1)
            self.assertEqual(comments[0].get("author_id"), user_id)

    def test_first_configuration_comment_notifies_owner(self) -> None:
        with self.app.app_context():
            owner_id = self._create_user("owner_notify_cfg")
            reviewer_id = self._create_user("reviewer_notify_cfg")
            config_id = self._create_script(
                name="Config Notify",
                owner_id=owner_id,
                doc_type="config",
            )
            db.session.commit()

            response = self._post_configuration_comment(
                config_id=config_id,
                actor_id=reviewer_id,
                message="Please review this config",
            )
            self.assertEqual(response.status_code, 200)

            owner_notes = UserNotification.query.filter_by(user_id=owner_id).all()
            self.assertEqual(len(owner_notes), 1)
            note = owner_notes[0]
            self.assertEqual(note.event_type, "script_comment")
            self.assertEqual(note.script_id, config_id)
            payload = note.payload or {}
            self.assertEqual(payload.get("doc_type"), "config")
            self.assertEqual(payload.get("script_name"), "Config Notify")

            reviewer_notes = UserNotification.query.filter_by(user_id=reviewer_id).all()
            self.assertEqual(len(reviewer_notes), 0)

    def test_first_script_comment_notifies_owner(self) -> None:
        with self.app.app_context():
            owner_id = self._create_user("owner_notify_script")
            reviewer_id = self._create_user("reviewer_notify_script")
            script_id = self._create_script(
                name="Script Notify",
                owner_id=owner_id,
                doc_type="script",
            )
            db.session.commit()

            response = self._post_script_comment(
                script_id=script_id,
                actor_id=reviewer_id,
                message="Please review this script",
            )
            self.assertEqual(response.status_code, 200)

            owner_notes = UserNotification.query.filter_by(user_id=owner_id).all()
            self.assertEqual(len(owner_notes), 1)
            note = owner_notes[0]
            self.assertEqual(note.event_type, "script_comment")
            self.assertEqual(note.script_id, script_id)
            payload = note.payload or {}
            self.assertEqual(payload.get("doc_type"), "script")
            self.assertEqual(payload.get("script_name"), "Script Notify")

            reviewer_notes = UserNotification.query.filter_by(user_id=reviewer_id).all()
            self.assertEqual(len(reviewer_notes), 0)

    def test_single_thread_per_line_on_configuration_comments(self) -> None:
        with self.app.app_context():
            owner_id = self._create_user("owner_thread_cfg")
            user_a = self._create_user("user_thread_cfg_a")
            user_b = self._create_user("user_thread_cfg_b")
            config_id = self._create_script(
                name="Config Single Thread",
                owner_id=owner_id,
                doc_type="config",
            )
            db.session.commit()

            first_response = self._post_configuration_comment(
                config_id=config_id,
                actor_id=user_a,
                message="First top-level",
                line=1,
            )
            self.assertEqual(first_response.status_code, 200)
            first_payload = first_response.get_json() or {}
            first_comment = first_payload.get("comment") or {}

            second_response = self._post_configuration_comment(
                config_id=config_id,
                actor_id=user_b,
                message="Second top-level same line",
                line=1,
            )
            self.assertEqual(second_response.status_code, 200)
            second_payload = second_response.get_json() or {}
            second_comment = second_payload.get("comment") or {}

            self.assertEqual(first_comment.get("thread_id"), second_comment.get("thread_id"))

            config = db.session.get(Script, config_id)
            items = (config.comments or {}).get("items", [])
            thread_ids = {item.get("thread_id") for item in items if item.get("line") == 1}
            self.assertEqual(len(thread_ids), 1)

    def test_reply_notifies_all_thread_participants(self) -> None:
        with self.app.app_context():
            owner_id = self._create_user("owner_notify_all")
            user_a = self._create_user("participant_a")
            user_b = self._create_user("participant_b")
            user_c = self._create_user("participant_c")
            script_id = self._create_script(
                name="Notify Thread",
                owner_id=owner_id,
                doc_type="script",
            )
            db.session.commit()

            first_response = self._post_script_comment(
                script_id=script_id,
                actor_id=user_a,
                message="Thread start",
                line=1,
            )
            first_comment = (first_response.get_json() or {}).get("comment") or {}
            first_comment_id = first_comment.get("id")
            self.assertTrue(first_comment_id)

            second_response = self._post_script_comment(
                script_id=script_id,
                actor_id=user_b,
                message="Second reply",
                line=1,
                parent_id=str(first_comment_id),
            )
            second_comment = (second_response.get_json() or {}).get("comment") or {}
            second_comment_id = second_comment.get("id")
            self.assertTrue(second_comment_id)

            owner_count_after_second = UserNotification.query.filter_by(user_id=owner_id).count()
            user_a_count_after_second = UserNotification.query.filter_by(user_id=user_a).count()
            user_b_count_after_second = UserNotification.query.filter_by(user_id=user_b).count()
            self.assertEqual(owner_count_after_second, 2)
            self.assertEqual(user_a_count_after_second, 1)
            self.assertEqual(user_b_count_after_second, 0)

            self._post_script_comment(
                script_id=script_id,
                actor_id=user_c,
                message="Third reply",
                line=1,
                parent_id=str(second_comment_id),
            )

            self.assertEqual(
                UserNotification.query.filter_by(user_id=owner_id).count(),
                owner_count_after_second + 1,
            )
            self.assertEqual(
                UserNotification.query.filter_by(user_id=user_a).count(),
                user_a_count_after_second + 1,
            )
            self.assertEqual(
                UserNotification.query.filter_by(user_id=user_b).count(),
                user_b_count_after_second + 1,
            )
            self.assertEqual(UserNotification.query.filter_by(user_id=user_c).count(), 0)

    def test_acknowledge_single_notification_marks_only_target(self) -> None:
        with self.app.app_context():
            owner_id = self._create_user("owner_ack_single")
            user_a = self._create_user("ack_user_a")
            user_b = self._create_user("ack_user_b")
            script_id = self._create_script(
                name="Ack Single",
                owner_id=owner_id,
                doc_type="script",
            )
            db.session.commit()

            self._post_script_comment(
                script_id=script_id,
                actor_id=user_a,
                message="First",
                line=1,
            )
            self._post_script_comment(
                script_id=script_id,
                actor_id=user_b,
                message="Second",
                line=2,
            )

            owner_notes = (
                UserNotification.query.filter_by(user_id=owner_id)
                .order_by(UserNotification.id.asc())
                .all()
            )
            self.assertEqual(len(owner_notes), 2)
            self.assertIsNone(owner_notes[0].read_at)
            self.assertIsNone(owner_notes[1].read_at)

            response = self._ack_notification(
                notification_id=int(owner_notes[0].id),
                actor_id=owner_id,
            )
            self.assertEqual(response.status_code, 302)

            first_note = db.session.get(UserNotification, int(owner_notes[0].id))
            second_note = db.session.get(UserNotification, int(owner_notes[1].id))
            self.assertIsNotNone(first_note.read_at)
            self.assertIsNone(second_note.read_at)


if __name__ == "__main__":
    unittest.main()
