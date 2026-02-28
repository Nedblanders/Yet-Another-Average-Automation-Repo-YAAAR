from datetime import datetime

from yaar.extensions import db
from yaar.models.associations import device_scripts, group_scripts


class Script(db.Model):
    __tablename__ = "scripts"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(64), unique=True, nullable=False)
    commands = db.Column(db.Text, nullable=False)
    description = db.Column(db.String(256), nullable=True)
    category = db.Column(db.String(64), nullable=True)
    status = db.Column(db.String(32), nullable=True)
    version = db.Column(db.Integer, nullable=False, default=1)
    review_status = db.Column(db.String(32), nullable=False, default="draft")
    reviewed_at = db.Column(db.DateTime, nullable=True)
    reviewed_by_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)
    reviewed_by = db.relationship("User", foreign_keys=[reviewed_by_id])
    comments = db.Column(db.JSON, nullable=False, default=dict)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    updated_at = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )
    last_modified_by_id = db.Column(
        db.Integer, db.ForeignKey("users.id"), nullable=True
    )
    last_modified_by = db.relationship(
        "User", foreign_keys=[last_modified_by_id]
    )
    devices = db.relationship("Device", secondary=device_scripts, back_populates="scripts")
    device_groups = db.relationship("Group", secondary=group_scripts, back_populates="scripts")
    creator_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    creator = db.relationship("User", back_populates="scripts", foreign_keys=[creator_id])
    versions = db.relationship(
        "ScriptVersion",
        back_populates="script",
        cascade="all, delete-orphan",
        order_by="desc(ScriptVersion.version)",
    )

    def __repr__(self):
        return f"Id={self.id}, Name={self.name}, Description={self.description})"

    @classmethod
    def get_all_scripts(cls) -> list:
        return db.session.query(cls).all()
