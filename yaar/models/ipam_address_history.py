from datetime import datetime

from yaar.extensions import db


class IpamAddressHistory(db.Model):
    __tablename__ = "ipam_address_history"
    __table_args__ = (
        db.Index(
            "ix_ipam_address_history_network_ip_created",
            "network_id",
            "ip_address",
            "created_at",
        ),
        db.Index("ix_ipam_address_history_created", "created_at"),
    )

    id = db.Column(db.Integer, primary_key=True)
    network_id = db.Column(
        db.Integer,
        db.ForeignKey("ipam_networks.id"),
        nullable=False,
        index=True,
    )
    ip_address = db.Column(db.String(15), nullable=False, index=True)
    event_type = db.Column(db.String(32), nullable=False)
    old_status = db.Column(db.String(16), nullable=True)
    new_status = db.Column(db.String(16), nullable=True)
    hostname = db.Column(db.String(255), nullable=True)
    comments = db.Column(db.String(512), nullable=True)
    is_default_gateway = db.Column(db.Boolean, nullable=False, default=False)
    is_dhcp = db.Column(db.Boolean, nullable=False, default=False)
    last_ping_checked_at = db.Column(db.DateTime, nullable=True)
    last_ping_response_at = db.Column(db.DateTime, nullable=True)
    last_ping_latency_ms = db.Column(db.Float, nullable=True)
    last_ping_error = db.Column(db.String(255), nullable=True)
    message = db.Column(db.String(255), nullable=True)
    changed_by_user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=True,
        index=True,
    )
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    network = db.relationship("IpamNetwork", back_populates="address_history")
    changed_by = db.relationship("User")

    def __repr__(self) -> str:
        return (
            "IpamAddressHistory("
            f"Id={self.id}, NetworkId={self.network_id}, IP={self.ip_address}, Event={self.event_type})"
        )
