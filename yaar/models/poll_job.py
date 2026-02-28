from datetime import datetime

from yaar.extensions import db


class PollJob(db.Model):
    __tablename__ = "poll_jobs"
    __table_args__ = (
        db.Index("ix_poll_jobs_status_scheduled", "status", "scheduled_for"),
        db.Index("ix_poll_jobs_device_task", "device_id", "task_key"),
    )

    id = db.Column(db.Integer, primary_key=True)
    device_id = db.Column(
        db.Integer,
        db.ForeignKey("devices.id"),
        nullable=False,
        index=True,
    )
    task_key = db.Column(db.String(16), nullable=False)
    task_name = db.Column(db.String(32), nullable=False)
    status = db.Column(db.String(16), nullable=False, default="queued")
    priority = db.Column(db.Integer, nullable=False, default=0)
    scheduled_for = db.Column(db.DateTime, nullable=False, index=True)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    updated_at = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )
    started_at = db.Column(db.DateTime, nullable=True)
    attempts = db.Column(db.Integer, nullable=False, default=0)

    def __repr__(self):
        return (
            "PollJob("
            f"Id={self.id}, DeviceId={self.device_id}, "
            f"Task={self.task_key}, Status={self.status})"
        )
