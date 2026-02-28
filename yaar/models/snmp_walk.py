from datetime import datetime

from yaar.extensions import db


class DeviceSnmpWalk(db.Model):
    __tablename__ = "device_snmp_walks"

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
    root_oids = db.Column(db.Text, nullable=True)
    data = db.Column(db.JSON, nullable=False, default=dict)
    mib_data = db.Column(db.JSON, nullable=True, default=dict)
    oid_count = db.Column(db.Integer, nullable=False, default=0)
    duration_ms = db.Column(db.Integer, nullable=True)
    error = db.Column(db.String(255), nullable=True)

    device = db.relationship("Device", back_populates="snmp_walks")

    def __repr__(self):
        return (
            f"DeviceSnmpWalk(Id={self.id}, DeviceId={self.device_id}, "
            f"CollectedAt={self.collected_at}, Oids={self.oid_count})"
        )
