from datetime import datetime

from yaar.extensions import db


class PollJobRun(db.Model):
    __tablename__ = "poll_job_runs"

    id = db.Column(db.Integer, primary_key=True)
    job_id = db.Column(db.Integer, nullable=False, index=True)
    device_id = db.Column(db.Integer, nullable=False, index=True)
    task_key = db.Column(db.String(16), nullable=False, index=True)
    runner_node_id = db.Column(db.String(128), nullable=True, index=True)
    started_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    ended_at = db.Column(db.DateTime, nullable=True)
    success = db.Column(db.Boolean, nullable=True)
    error = db.Column(db.String(255), nullable=True)

    def __repr__(self):
        return (
            "PollJobRun("
            f"Id={self.id}, JobId={self.job_id}, "
            f"Success={self.success})"
        )
