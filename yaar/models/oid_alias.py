from datetime import datetime

from yaar.extensions import db


class DeviceOidAlias(db.Model):
    __tablename__ = "device_oid_aliases"

    id = db.Column(db.Integer, primary_key=True)
    device_id = db.Column(
        db.Integer,
        db.ForeignKey("devices.id"),
        nullable=False,
        index=True,
    )
    oid = db.Column(db.String(255), nullable=False)
    label = db.Column(db.String(128), nullable=False)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    updated_at = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )

    device = db.relationship("Device", back_populates="oid_aliases")

    __table_args__ = (
        db.UniqueConstraint("device_id", "oid", name="uq_device_oid_alias"),
    )

    def __repr__(self):
        return (
            f"DeviceOidAlias(Id={self.id}, DeviceId={self.device_id}, "
            f"Oid={self.oid}, Label={self.label})"
        )
