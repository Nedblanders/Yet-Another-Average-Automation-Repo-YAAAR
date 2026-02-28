from datetime import datetime

from yaar.extensions import db


class DeviceInterfaceNeighbor(db.Model):
    __tablename__ = "device_interface_neighbors"

    id = db.Column(db.Integer, primary_key=True)
    interface_id = db.Column(
        db.Integer,
        db.ForeignKey("device_interfaces.id"),
        nullable=False,
        index=True,
    )
    protocol = db.Column(db.String(16), nullable=False, default="cdp")
    local_if_index = db.Column(db.Integer, nullable=True)
    local_if_name = db.Column(db.String(128), nullable=True)
    remote_device_id = db.Column(db.String(255), nullable=True)
    remote_port = db.Column(db.String(255), nullable=True)
    remote_platform = db.Column(db.String(255), nullable=True)
    remote_capabilities = db.Column(db.String(255), nullable=True)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    interface = db.relationship("DeviceInterface", back_populates="neighbors")

    def __repr__(self):
        return (
            f"DeviceInterfaceNeighbor(Id={self.id}, InterfaceId={self.interface_id}, "
            f"Remote={self.remote_device_id})"
        )
