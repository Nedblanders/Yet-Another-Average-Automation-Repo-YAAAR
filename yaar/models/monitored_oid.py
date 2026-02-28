from datetime import datetime

from yaar.extensions import db


class DeviceMonitoredOid(db.Model):
    __tablename__ = "device_monitored_oids"

    id = db.Column(db.Integer, primary_key=True)
    device_id = db.Column(
        db.Integer,
        db.ForeignKey("devices.id"),
        nullable=False,
        index=True,
    )
    oid = db.Column(db.String(255), nullable=False)
    label = db.Column(db.String(128), nullable=True)
    data_type = db.Column(db.String(32), nullable=False, default="string")
    metric = db.Column(db.String(32), nullable=False, default="generic")
    unit = db.Column(db.String(16), nullable=True)
    enabled = db.Column(db.Boolean, nullable=False, default=True)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    device = db.relationship("Device", back_populates="monitored_oids")

    __table_args__ = (
        db.UniqueConstraint("device_id", "oid", "metric", name="uq_device_oid_metric"),
    )

    def __repr__(self):
        return (
            f"DeviceMonitoredOid(Id={self.id}, DeviceId={self.device_id}, "
            f"Oid={self.oid}, Metric={self.metric})"
        )
