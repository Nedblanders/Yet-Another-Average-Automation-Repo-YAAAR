from datetime import datetime

from yaar.extensions import db


class IpamNetwork(db.Model):
    __tablename__ = "ipam_networks"
    __table_args__ = (
        db.UniqueConstraint("cidr", "vrf_key", name="uq_ipam_network_cidr_vrf"),
        db.Index("ix_ipam_networks_parent", "parent_network_id"),
        db.Index("ix_ipam_networks_vrf_cidr", "vrf_key", "cidr"),
    )

    id = db.Column(db.Integer, primary_key=True)
    cidr = db.Column(db.String(32), nullable=False)
    network_address = db.Column(db.String(15), nullable=False)
    subnet_mask = db.Column(db.String(15), nullable=False)
    prefix_length = db.Column(db.Integer, nullable=False)
    vlan = db.Column(db.Integer, nullable=True)
    description = db.Column(db.String(255), nullable=True)
    vrf = db.Column(db.String(64), nullable=True)
    vrf_key = db.Column(db.String(64), nullable=False, default="__default__")
    site_id = db.Column(
        db.Integer,
        db.ForeignKey("sites.id"),
        nullable=True,
    )
    parent_network_id = db.Column(
        db.Integer,
        db.ForeignKey("ipam_networks.id"),
        nullable=True,
    )
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    updated_at = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )

    parent_network = db.relationship(
        "IpamNetwork",
        remote_side=[id],
        back_populates="child_networks",
    )
    child_networks = db.relationship(
        "IpamNetwork",
        back_populates="parent_network",
    )
    ip_addresses = db.relationship(
        "IpamAddress",
        back_populates="network",
        cascade="all, delete-orphan",
    )
    address_history = db.relationship(
        "IpamAddressHistory",
        back_populates="network",
        cascade="all, delete-orphan",
    )
    collections = db.relationship(
        "IpamCollection",
        secondary="ipam_collection_networks",
        back_populates="networks",
    )
    site = db.relationship("Site")

    def __repr__(self) -> str:
        return (
            "IpamNetwork("
            f"Id={self.id}, CIDR={self.cidr}, VRF={self.vrf}, Site={self.site_id}, Parent={self.parent_network_id})"
        )
