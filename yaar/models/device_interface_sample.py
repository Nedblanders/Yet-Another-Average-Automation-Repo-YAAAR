from datetime import datetime

from yaar.extensions import db


class DeviceInterfaceSample(db.Model):
    __tablename__ = "device_interface_samples"
    __table_args__ = (
        db.Index(
            "ix_device_interface_samples_interface_collected",
            "interface_id",
            "collected_at",
        ),
    )

    id = db.Column(db.Integer, primary_key=True)
    interface_id = db.Column(
        db.Integer,
        db.ForeignKey("device_interfaces.id"),
        nullable=False,
        index=True,
    )
    collected_at = db.Column(
        db.DateTime,
        nullable=False,
        index=True,
        default=datetime.utcnow,
    )
    admin_status = db.Column(db.Integer, nullable=True)
    oper_status = db.Column(db.Integer, nullable=True)
    in_bps = db.Column(db.Float, nullable=True)
    out_bps = db.Column(db.Float, nullable=True)
    utilization_pct = db.Column(db.Float, nullable=True)
    in_errors = db.Column(db.BigInteger, nullable=True)
    out_errors = db.Column(db.BigInteger, nullable=True)
    in_discards = db.Column(db.BigInteger, nullable=True)
    out_discards = db.Column(db.BigInteger, nullable=True)
    in_octets = db.Column(db.BigInteger, nullable=True)
    out_octets = db.Column(db.BigInteger, nullable=True)
    hc_in_octets = db.Column(db.BigInteger, nullable=True)
    hc_out_octets = db.Column(db.BigInteger, nullable=True)

    interface = db.relationship("DeviceInterface", back_populates="samples")

    @property
    def device_id(self) -> int | None:
        return self.interface.device_id if self.interface is not None else None

    @property
    def if_index(self) -> int | None:
        return self.interface.if_index if self.interface is not None else None

    def __repr__(self):
        return (
            "DeviceInterfaceSample("
            f"Id={self.id}, InterfaceId={self.interface_id}, "
            f"IfIndex={self.if_index}, CollectedAt={self.collected_at})"
        )
