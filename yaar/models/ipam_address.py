from datetime import datetime

from yaar.extensions import db


class IpamAddress(db.Model):
    __tablename__ = "ipam_addresses"
    __table_args__ = (
        db.UniqueConstraint("network_id", "ip_address", name="uq_ipam_address_network_ip"),
        db.Index("ix_ipam_addresses_network_status", "network_id", "status"),
    )

    id = db.Column(db.Integer, primary_key=True)
    network_id = db.Column(
        db.Integer,
        db.ForeignKey("ipam_networks.id"),
        nullable=False,
        index=True,
    )
    ip_address = db.Column(db.String(15), nullable=False)
    status = db.Column(db.String(16), nullable=False, default="free")
    hostname = db.Column(db.String(255), nullable=True)
    comments = db.Column(db.String(512), nullable=True)
    is_default_gateway = db.Column(db.Boolean, nullable=False, default=False)
    is_dhcp = db.Column(db.Boolean, nullable=False, default=False)
    auto_enroll_ping = db.Column(db.Boolean, nullable=False, default=False)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    updated_at = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )
    last_ping_checked_at = db.Column(db.DateTime, nullable=True)
    last_ping_response_at = db.Column(db.DateTime, nullable=True)
    last_ping_latency_ms = db.Column(db.Float, nullable=True)
    last_ping_error = db.Column(db.String(255), nullable=True)
    warning_muted_at = db.Column(db.DateTime, nullable=True)
    warning_muted_by_id = db.Column(db.Integer, nullable=True)

    network = db.relationship("IpamNetwork", back_populates="ip_addresses")

    def __repr__(self) -> str:
        return (
            "IpamAddress("
            f"Id={self.id}, NetworkId={self.network_id}, IP={self.ip_address}, Status={self.status})"
        )
