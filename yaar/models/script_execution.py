from datetime import datetime

from yaar.extensions import db


class ScriptExecution(db.Model):
    __tablename__ = "script_executions"

    id = db.Column(db.Integer, primary_key=True)
    execution_id = db.Column(db.String(64), nullable=False, unique=True, index=True)
    script_id = db.Column(db.Integer, db.ForeignKey("scripts.id"), nullable=True, index=True)
    script_version = db.Column(db.Integer, nullable=True)
    script_name = db.Column(db.String(128), nullable=False)
    requested_by_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True, index=True)
    status = db.Column(db.String(32), nullable=False, default="pending", index=True)
    target_count = db.Column(db.Integer, nullable=False, default=0)
    command_count = db.Column(db.Integer, nullable=False, default=0)
    runtime = db.Column(db.String(32), nullable=True)
    device_targets = db.Column(db.JSON, nullable=True)
    output_summary = db.Column(db.JSON, nullable=True)
    execution_plan = db.Column(db.JSON, nullable=True)
    stdout = db.Column(db.Text, nullable=True)
    stderr = db.Column(db.Text, nullable=True)
    exit_code = db.Column(db.Integer, nullable=True)
    duration_seconds = db.Column(db.Float, nullable=True)
    approval_state = db.Column(
        db.String(32),
        nullable=False,
        default="not_required",
        index=True,
    )
    approval_requested_at = db.Column(db.DateTime, nullable=True)
    approval_requested_reviewer_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=True,
        index=True,
    )
    approval_request_message = db.Column(db.Text, nullable=True)
    approval_decided_at = db.Column(db.DateTime, nullable=True)
    approval_decided_by_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=True,
        index=True,
    )
    approval_decision_message = db.Column(db.Text, nullable=True)
    started_at = db.Column(db.DateTime, nullable=True)
    completed_at = db.Column(db.DateTime, nullable=True)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow, index=True)

    script = db.relationship("Script")
    requested_by = db.relationship("User", foreign_keys=[requested_by_id])
    approval_requested_reviewer = db.relationship(
        "User",
        foreign_keys=[approval_requested_reviewer_id],
    )
    approval_decided_by = db.relationship(
        "User",
        foreign_keys=[approval_decided_by_id],
    )

    def __repr__(self):
        return (
            "ScriptExecution("
            f"Id={self.id}, ExecutionId={self.execution_id}, "
            f"ScriptId={self.script_id}, Status={self.status})"
        )
