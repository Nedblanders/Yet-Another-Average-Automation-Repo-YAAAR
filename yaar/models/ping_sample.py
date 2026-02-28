from datetime import datetime

from yaar.extensions import db


class DevicePingSample(db.Model):
    __tablename__ = "device_ping_samples"

    id = db.Column(db.Integer, primary_key=True)
    device_id = db.Column(
        db.Integer,
        db.ForeignKey("devices.id"),
        nullable=False,
        index=True,
    )
    collected_at = db.Column(
        db.DateTime,
        nullable=False,
        index=True,
        default=datetime.utcnow,
    )
    success = db.Column(db.Boolean, nullable=False, default=False)
    latency_ms = db.Column(db.Float, nullable=True)
    error = db.Column(db.String(255), nullable=True)

    device = db.relationship("Device", back_populates="ping_samples")

    def __repr__(self):
        return (
            f"DevicePingSample(Id={self.id}, DeviceId={self.device_id}, "
            f"CollectedAt={self.collected_at}, Success={self.success})"
        )
