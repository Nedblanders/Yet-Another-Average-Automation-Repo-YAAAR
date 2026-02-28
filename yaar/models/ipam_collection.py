from datetime import datetime

from yaar.extensions import db


ipam_collection_networks = db.Table(
    "ipam_collection_networks",
    db.Column(
        "collection_id",
        db.Integer,
        db.ForeignKey("ipam_collections.id"),
        primary_key=True,
    ),
    db.Column(
        "network_id",
        db.Integer,
        db.ForeignKey("ipam_networks.id"),
        primary_key=True,
    ),
)


class IpamCollection(db.Model):
    __tablename__ = "ipam_collections"
    __table_args__ = (
        db.UniqueConstraint("name_key", name="uq_ipam_collection_name_key"),
        db.Index("ix_ipam_collections_name_key", "name_key"),
    )

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(128), nullable=False)
    name_key = db.Column(db.String(128), nullable=False)
    description = db.Column(db.String(255), nullable=True)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    updated_at = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )

    networks = db.relationship(
        "IpamNetwork",
        secondary=ipam_collection_networks,
        back_populates="collections",
    )

    def __repr__(self) -> str:
        return f"IpamCollection(Id={self.id}, Name={self.name})"

