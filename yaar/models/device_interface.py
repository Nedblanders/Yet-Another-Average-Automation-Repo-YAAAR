from datetime import datetime

from yaar.extensions import db


class DeviceInterface(db.Model):
    __tablename__ = "device_interfaces"

    id = db.Column(db.Integer, primary_key=True)
    device_id = db.Column(
        db.Integer,
        db.ForeignKey("devices.id"),
        nullable=False,
        index=True,
    )
    if_index = db.Column(db.Integer, nullable=False)
    name = db.Column(db.String(128), nullable=True)
    descr = db.Column(db.String(255), nullable=True)
    alias = db.Column(db.String(255), nullable=True)
    is_monitored = db.Column(db.Boolean, nullable=False, default=True)
    criticality = db.Column(db.Integer, nullable=False, default=3)
    admin_status = db.Column(db.Integer, nullable=True)
    oper_status = db.Column(db.Integer, nullable=True)
    if_type = db.Column(db.Integer, nullable=True)
    mtu = db.Column(db.Integer, nullable=True)
    speed_bps = db.Column(db.BigInteger, nullable=True)
    high_speed_mbps = db.Column(db.Integer, nullable=True)
    in_octets = db.Column(db.BigInteger, nullable=True)
    out_octets = db.Column(db.BigInteger, nullable=True)
    in_ucast_pkts = db.Column(db.BigInteger, nullable=True)
    out_ucast_pkts = db.Column(db.BigInteger, nullable=True)
    in_mcast_pkts = db.Column(db.BigInteger, nullable=True)
    out_mcast_pkts = db.Column(db.BigInteger, nullable=True)
    in_bcast_pkts = db.Column(db.BigInteger, nullable=True)
    out_bcast_pkts = db.Column(db.BigInteger, nullable=True)
    in_errors = db.Column(db.BigInteger, nullable=True)
    out_errors = db.Column(db.BigInteger, nullable=True)
    in_discards = db.Column(db.BigInteger, nullable=True)
    out_discards = db.Column(db.BigInteger, nullable=True)
    hc_in_octets = db.Column(db.BigInteger, nullable=True)
    hc_out_octets = db.Column(db.BigInteger, nullable=True)
    hc_in_ucast_pkts = db.Column(db.BigInteger, nullable=True)
    hc_out_ucast_pkts = db.Column(db.BigInteger, nullable=True)
    hc_in_mcast_pkts = db.Column(db.BigInteger, nullable=True)
    hc_out_mcast_pkts = db.Column(db.BigInteger, nullable=True)
    hc_in_bcast_pkts = db.Column(db.BigInteger, nullable=True)
    hc_out_bcast_pkts = db.Column(db.BigInteger, nullable=True)
    in_bps = db.Column(db.Float, nullable=True)
    out_bps = db.Column(db.Float, nullable=True)
    utilization_pct = db.Column(db.Float, nullable=True)
    last_polled_at = db.Column(db.DateTime, nullable=True)
    updated_at = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )

    device = db.relationship("Device", back_populates="interfaces")
    addresses = db.relationship(
        "DeviceInterfaceAddress",
        back_populates="interface",
        cascade="all, delete-orphan",
    )
    neighbors = db.relationship(
        "DeviceInterfaceNeighbor",
        back_populates="interface",
        cascade="all, delete-orphan",
    )
    samples = db.relationship(
        "DeviceInterfaceSample",
        back_populates="interface",
        cascade="all, delete-orphan",
    )

    __table_args__ = (
        db.UniqueConstraint("device_id", "if_index", name="uq_device_interface_index"),
    )

    def __repr__(self):
        return (
            f"DeviceInterface(Id={self.id}, DeviceId={self.device_id}, "
            f"IfIndex={self.if_index}, Name={self.name})"
        )
