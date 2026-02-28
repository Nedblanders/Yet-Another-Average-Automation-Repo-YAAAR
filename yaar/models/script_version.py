from datetime import datetime

from yaar.extensions import db


class ScriptVersion(db.Model):
    __tablename__ = "script_versions"

    id = db.Column(db.Integer, primary_key=True)
    script_id = db.Column(
        db.Integer,
        db.ForeignKey("scripts.id"),
        nullable=False,
        index=True,
    )
    version = db.Column(db.Integer, nullable=False)
    name = db.Column(db.String(64), nullable=False)
    description = db.Column(db.String(256), nullable=True)
    category = db.Column(db.String(64), nullable=True)
    commands = db.Column(db.Text, nullable=False)
    status = db.Column(db.String(32), nullable=True)
    review_status = db.Column(db.String(32), nullable=True)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    created_by_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=True,
    )
    created_by = db.relationship("User", foreign_keys=[created_by_id])
    script = db.relationship("Script", back_populates="versions")

    def __repr__(self):
        return (
            f"ScriptVersion(Id={self.id}, ScriptId={self.script_id}, "
            f"Version={self.version})"
        )
