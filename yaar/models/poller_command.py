from datetime import datetime

from yaar.extensions import db


class PollerCommand(db.Model):
    __tablename__ = "poller_commands"
    __table_args__ = (
        db.Index("ix_poller_commands_status_created", "status", "created_at"),
    )

    id = db.Column(db.Integer, primary_key=True)
    action = db.Column(db.String(64), nullable=False, index=True)
    status = db.Column(db.String(16), nullable=False, default="queued", index=True)
    source = db.Column(db.String(32), nullable=False, default="settings")
    requested_by_user_id = db.Column(db.Integer, nullable=True)
    requested_by_username = db.Column(db.String(64), nullable=True)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    started_at = db.Column(db.DateTime, nullable=True)
    completed_at = db.Column(db.DateTime, nullable=True)
    result_message = db.Column(db.String(512), nullable=True)
    error_message = db.Column(db.String(512), nullable=True)

    def __repr__(self):
        return (
            "PollerCommand("
            f"Id={self.id}, Action={self.action}, Status={self.status})"
        )
