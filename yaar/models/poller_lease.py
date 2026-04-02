from datetime import datetime

from yaar.extensions import db


class PollerLease(db.Model):
    __tablename__ = "poller_leases"

    name = db.Column(db.String(64), primary_key=True)
    holder_node_id = db.Column(db.String(128), nullable=True, index=True)
    lease_expires_at = db.Column(db.DateTime, nullable=True, index=True)
    updated_at = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )

    def __repr__(self):
        return (
            "PollerLease("
            f"Name={self.name}, Holder={self.holder_node_id}, "
            f"ExpiresAt={self.lease_expires_at})"
        )
