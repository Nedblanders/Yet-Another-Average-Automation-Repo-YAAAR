from datetime import datetime

from yaar.extensions import db


class DeviceChange(db.Model):
    __tablename__ = "device_changes"

    id = db.Column(db.Integer, primary_key=True)
    device_id = db.Column(
        db.Integer,
        db.ForeignKey("devices.id"),
        nullable=False,
        index=True,
    )
    field_name = db.Column(db.String(64), nullable=False)
    old_value = db.Column(db.String(255), nullable=True)
    new_value = db.Column(db.String(255), nullable=True)
    source = db.Column(db.String(16), nullable=False)
    changed_at = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.utcnow,
        index=True,
    )

    device = db.relationship("Device", back_populates="changes")

    def __repr__(self):
        return (
            f"DeviceChange(Id={self.id}, DeviceId={self.device_id}, "
            f"Field={self.field_name}, Source={self.source})"
        )
