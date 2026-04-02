import importlib.util
import sys
import types
import unittest
from datetime import datetime
from types import SimpleNamespace
from unittest.mock import patch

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
from yaar.models import Script, ScriptExecution, User, UserNotification
from yaar.routes.main import (
    history_execution_approval_decision,
    script_launcher_execute,
)


class ExecutionApprovalWorkflowTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.app = Flask(__name__)
        cls.app.config["TESTING"] = True
        cls.app.config["SECRET_KEY"] = "execution-approval-tests"
        cls.app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
        cls.app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
        cls.app.config["WTF_CSRF_ENABLED"] = False
        cls.app.config["SCRIPT_EXECUTION_ENABLED"] = True
        cls.app.config["SCRIPT_SANDBOX_DRY_RUN"] = False
        cls.app.config["SCRIPT_SANDBOX_REQUIRE_HOST_KEY_APPROVAL"] = True
        cls.app.config["SCRIPT_SANDBOX_REQUIRE_EXECUTION_APPROVAL"] = True
        cls.app.config["SCRIPT_EXECUTION_OUTPUT_RETENTION_DAYS"] = 30
        db.init_app(cls.app)
        login_manager.init_app(cls.app)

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
            ScriptExecution.query.delete()
            Script.query.delete()
            User.query.delete()
            db.session.commit()

    def tearDown(self) -> None:
        with self.app.app_context():
            db.session.remove()

    def _create_user(self, username: str, *, is_admin: bool) -> int:
        user = User(
            username=username,
            email=f"{username}@example.com",
            is_admin=is_admin,
            password_hash="test-hash",
        )
        db.session.add(user)
        db.session.flush()
        return int(user.id)

    def _create_script(self, *, name: str, owner_id: int) -> int:
        script = Script(
            name=name,
            commands="show version",
            status="enabled",
            review_status="approved",
            creator_id=owner_id,
            last_modified_by_id=owner_id,
            comments={"items": [], "dynamic_values": []},
        )
        db.session.add(script)
        db.session.flush()
        return int(script.id)

    def _create_pending_run(
        self,
        *,
        execution_id: str,
        script_id: int,
        requester_id: int,
        reviewer_id: int,
    ) -> int:
        run = ScriptExecution(
            execution_id=execution_id,
            script_id=script_id,
            script_version=2,
            script_name="Approval Script",
            requested_by_id=requester_id,
            status="approval_pending",
            target_count=1,
            command_count=1,
            runtime="docker:cisco",
            device_targets=[{"device_id": 55, "hostname": "edge-01"}],
            execution_plan={
                "device_ids": [55],
                "ssh_port": 22,
                "concurrency_mode": "all-at-once",
                "concurrency_limit": 1,
                "wrapper_name": "cisco",
                "commands": ["show version"],
            },
            approval_state="pending",
            approval_requested_at=datetime.utcnow(),
            approval_requested_reviewer_id=reviewer_id,
            approval_request_message="Please review",
        )
        db.session.add(run)
        db.session.flush()
        return int(run.id)

    def test_non_admin_production_execution_creates_pending_approval_request(self) -> None:
        with self.app.app_context():
            requester_id = self._create_user("requester", is_admin=False)
            reviewer_id = self._create_user("reviewer", is_admin=True)
            script_id = self._create_script(name="Approval Request Script", owner_id=reviewer_id)
            db.session.commit()

            requester = db.session.get(User, requester_id)
            script = db.session.get(Script, script_id)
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

            with self.app.test_request_context(
                "/api/script_launcher/execute",
                method="POST",
                json={
                    "execution_id": "exec-pending-approval",
                    "script_id": script_id,
                    "device_ids": [55],
                    "reviewer_id": reviewer_id,
                    "ssh_port": 22,
                },
            ):
                login_user(requester)
                with patch("yaar.routes.main.record_audit_event") as mock_record, patch(
                    "yaar.routes.main._resolve_execution_commands",
                    return_value=(script, ["show version"], "cisco"),
                ), patch(
                    "yaar.routes.main._resolve_execution_targets",
                    return_value=(fake_targets, fake_target_metadata, 0),
                ), patch(
                    "yaar.routes.main._find_unapproved_targets",
                    return_value=[],
                ):
                    response, status_code = script_launcher_execute()

            self.assertEqual(status_code, 202)
            payload = response.get_json()
            self.assertTrue(payload.get("approval_pending"))
            self.assertEqual(payload.get("status"), "approval_pending")
            self.assertEqual(payload.get("approval_state"), "pending")

            run = ScriptExecution.query.filter_by(execution_id="exec-pending-approval").first()
            self.assertIsNotNone(run)
            self.assertEqual(run.status, "approval_pending")
            self.assertEqual(run.approval_state, "pending")
            self.assertEqual(run.requested_by_id, requester_id)
            self.assertEqual(run.approval_requested_reviewer_id, reviewer_id)
            self.assertEqual(run.execution_plan.get("commands"), ["show version"])
            self.assertEqual(run.execution_plan.get("device_ids"), [55])

            notifications = UserNotification.query.order_by(UserNotification.id.asc()).all()
            self.assertEqual(len(notifications), 1)
            self.assertEqual(notifications[0].user_id, reviewer_id)
            self.assertEqual(notifications[0].event_type, "execution_approval_request")
            self.assertEqual(mock_record.call_count, 1)
            self.assertEqual(
                mock_record.call_args.kwargs.get("event_type"),
                "execution_approval_requested",
            )

    def test_admin_can_reject_pending_execution_request(self) -> None:
        with self.app.app_context():
            requester_id = self._create_user("requester_reject", is_admin=False)
            reviewer_id = self._create_user("reviewer_reject", is_admin=True)
            script_id = self._create_script(name="Approval Reject Script", owner_id=reviewer_id)
            run_id = self._create_pending_run(
                execution_id="exec-reject",
                script_id=script_id,
                requester_id=requester_id,
                reviewer_id=reviewer_id,
            )
            db.session.commit()

            reviewer = db.session.get(User, reviewer_id)
            with self.app.test_request_context(
                f"/api/history/{run_id}/approval_decision",
                method="POST",
                json={"action": "reject", "message": "Not approved"},
            ):
                login_user(reviewer)
                with patch("yaar.routes.main.record_audit_event") as mock_record:
                    response = history_execution_approval_decision(run_id)

            if isinstance(response, tuple):
                flask_response, status_code = response
            else:
                flask_response, status_code = response, response.status_code
            self.assertEqual(status_code, 200)
            payload = flask_response.get_json()
            self.assertEqual(payload.get("status"), "rejected")
            self.assertEqual(payload.get("approval_state"), "rejected")

            run = db.session.get(ScriptExecution, run_id)
            self.assertEqual(run.status, "rejected")
            self.assertEqual(run.approval_state, "rejected")
            self.assertEqual(run.approval_decided_by_id, reviewer_id)
            self.assertEqual(run.approval_decision_message, "Not approved")

            notifications = UserNotification.query.order_by(UserNotification.id.asc()).all()
            self.assertEqual(len(notifications), 1)
            self.assertEqual(notifications[0].user_id, requester_id)
            self.assertEqual(notifications[0].event_type, "execution_approval_decision")
            self.assertEqual(
                (notifications[0].payload or {}).get("decision"),
                "rejected",
            )
            self.assertEqual(mock_record.call_count, 1)
            self.assertEqual(
                mock_record.call_args.kwargs.get("event_type"),
                "execution_approval_decision",
            )

    def test_admin_can_approve_pending_execution_request_and_execute_snapshot(self) -> None:
        with self.app.app_context():
            requester_id = self._create_user("requester_approve", is_admin=False)
            reviewer_id = self._create_user("reviewer_approve", is_admin=True)
            script_id = self._create_script(name="Approval Execute Script", owner_id=reviewer_id)
            run_id = self._create_pending_run(
                execution_id="exec-approve",
                script_id=script_id,
                requester_id=requester_id,
                reviewer_id=reviewer_id,
            )
            db.session.commit()

            reviewer = db.session.get(User, reviewer_id)
            run = db.session.get(ScriptExecution, run_id)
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

            def _fake_run_script_execution(**kwargs):
                existing_run = kwargs["existing_run"]
                existing_run.status = "completed"
                existing_run.started_at = datetime.utcnow()
                existing_run.completed_at = datetime.utcnow()
                existing_run.stdout = "execution ok"
                existing_run.stderr = ""
                existing_run.output_summary = {
                    "targets": [{"device_id": 55, "hostname": "edge-01", "ok": True}]
                }
                db.session.add(existing_run)
                db.session.commit()
                return (
                    {
                        "ok": True,
                        "status": "completed",
                        "execution_id": existing_run.execution_id,
                        "execution_row_id": existing_run.id,
                        "stdout": existing_run.stdout,
                        "stderr": existing_run.stderr,
                        "output_summary": existing_run.output_summary,
                        "approval_state": existing_run.approval_state,
                    },
                    202,
                )

            with self.app.test_request_context(
                f"/api/history/{run_id}/approval_decision",
                method="POST",
                json={"action": "approve", "message": "Approved"},
            ):
                login_user(reviewer)
                with patch("yaar.routes.main.record_audit_event") as mock_record, patch(
                    "yaar.routes.main._resolve_execution_targets_from_plan",
                    return_value=(fake_targets, fake_target_metadata, "all-at-once", 1),
                ), patch(
                    "yaar.routes.main._find_unapproved_targets",
                    return_value=[],
                ), patch(
                    "yaar.routes.main._run_script_execution",
                    side_effect=_fake_run_script_execution,
                ) as mock_run_execution:
                    response = history_execution_approval_decision(run.id)

            if isinstance(response, tuple):
                flask_response, status_code = response
            else:
                flask_response, status_code = response, response.status_code
            self.assertEqual(status_code, 202)
            payload = flask_response.get_json()
            self.assertTrue(payload.get("ok"))
            self.assertEqual(payload.get("status"), "completed")
            self.assertEqual(payload.get("approval_state"), "approved")

            run = db.session.get(ScriptExecution, run_id)
            self.assertEqual(run.approval_state, "approved")
            self.assertEqual(run.status, "completed")
            self.assertEqual(run.approval_decided_by_id, reviewer_id)
            self.assertEqual(run.approval_decision_message, "Approved")
            self.assertEqual(run.stdout, "execution ok")

            self.assertEqual(mock_run_execution.call_count, 1)
            self.assertIs(mock_run_execution.call_args.kwargs.get("existing_run"), run)

            notifications = UserNotification.query.order_by(UserNotification.id.asc()).all()
            self.assertEqual(len(notifications), 1)
            self.assertEqual(notifications[0].user_id, requester_id)
            self.assertEqual(notifications[0].event_type, "execution_approval_decision")
            self.assertEqual(
                (notifications[0].payload or {}).get("decision"),
                "approved",
            )
            self.assertEqual(mock_record.call_count, 1)
            self.assertEqual(
                mock_record.call_args.kwargs.get("event_type"),
                "execution_approval_decision",
            )


if __name__ == "__main__":
    unittest.main()
