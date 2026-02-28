from datetime import datetime

from yaar.extensions import db


class DeviceInterfaceAddress(db.Model):
    __tablename__ = "device_interface_addresses"

    id = db.Column(db.Integer, primary_key=True)
    interface_id = db.Column(
        db.Integer,
        db.ForeignKey("device_interfaces.id"),
        nullable=False,
        index=True,
    )
    ip_address = db.Column(db.String(64), nullable=False)
    prefix_length = db.Column(db.Integer, nullable=True)
    netmask = db.Column(db.String(45), nullable=True)
    address_family = db.Column(db.String(8), nullable=True)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    interface = db.relationship("DeviceInterface", back_populates="addresses")

    __table_args__ = (
        db.UniqueConstraint(
            "interface_id",
            "ip_address",
            "prefix_length",
            name="uq_device_interface_address",
        ),
    )

    def __repr__(self):
        return (
            f"DeviceInterfaceAddress(Id={self.id}, InterfaceId={self.interface_id}, "
            f"Ip={self.ip_address})"
        )
