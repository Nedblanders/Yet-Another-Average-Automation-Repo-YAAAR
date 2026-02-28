from datetime import datetime

from yaar.extensions import db


class DeviceRoute(db.Model):
    __tablename__ = "device_routes"

    id = db.Column(db.Integer, primary_key=True)
    device_id = db.Column(
        db.Integer,
        db.ForeignKey("devices.id"),
        nullable=False,
        index=True,
    )
    destination = db.Column(db.String(64), nullable=True)
    mask = db.Column(db.String(45), nullable=True)
    prefix_length = db.Column(db.Integer, nullable=True)
    next_hop = db.Column(db.String(64), nullable=True)
    if_index = db.Column(db.Integer, nullable=True)
    protocol = db.Column(db.String(64), nullable=True)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    device = db.relationship("Device", back_populates="routes")

    def __repr__(self):
        return (
            f"DeviceRoute(Id={self.id}, DeviceId={self.device_id}, "
            f"Dest={self.destination}, NextHop={self.next_hop})"
        )
