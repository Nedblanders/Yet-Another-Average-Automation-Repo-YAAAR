from datetime import datetime

from yaar.extensions import db


class DeviceSnmpSample(db.Model):
    __tablename__ = "device_snmp_samples"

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
    data = db.Column(db.JSON, nullable=False, default=dict)
    error = db.Column(db.String(255), nullable=True)

    device = db.relationship("Device", back_populates="snmp_samples")

    def __repr__(self):
        return (
            f"DeviceSnmpSample(Id={self.id}, DeviceId={self.device_id}, "
            f"CollectedAt={self.collected_at}, Success={self.success})"
        )
