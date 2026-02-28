from datetime import datetime

from yaar.extensions import db


class UserNotification(db.Model):
    __tablename__ = "user_notifications"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False,
        index=True,
    )
    script_id = db.Column(
        db.Integer,
        db.ForeignKey("scripts.id"),
        nullable=True,
        index=True,
    )
    event_type = db.Column(db.String(64), nullable=False)
    payload = db.Column(db.JSON, nullable=True)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    read_at = db.Column(db.DateTime, nullable=True)

    user = db.relationship("User", back_populates="notifications")
    script = db.relationship("Script")

    def __repr__(self):
        return (
            f"UserNotification(Id={self.id}, UserId={self.user_id}, "
            f"Event={self.event_type})"
        )
