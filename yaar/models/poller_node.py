from datetime import datetime

from yaar.extensions import db


class PollerNode(db.Model):
    __tablename__ = "poller_nodes"
    __table_args__ = (
        db.Index("ix_poller_nodes_last_heartbeat", "last_heartbeat_at"),
    )

    node_id = db.Column(db.String(128), primary_key=True)
    node_name = db.Column(db.String(128), nullable=False)
    hostname = db.Column(db.String(128), nullable=False)
    role = db.Column(db.String(32), nullable=False, default="all")
    group_names = db.Column(db.String(512), nullable=False, default="default")
    capabilities = db.Column(db.JSON, nullable=False, default=dict)
    pid = db.Column(db.Integer, nullable=True)
    started_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    last_heartbeat_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    updated_at = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )

    def __repr__(self):
        return (
            "PollerNode("
            f"NodeId={self.node_id}, Role={self.role}, "
            f"Groups={self.group_names})"
        )
