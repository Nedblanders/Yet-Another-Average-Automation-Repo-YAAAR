from datetime import datetime

from yaar.extensions import db


class PollerState(db.Model):
    __tablename__ = "poller_state"

    id = db.Column(db.Integer, primary_key=True)
    last_ping_at = db.Column(db.DateTime, nullable=True)
    last_snmp_at = db.Column(db.DateTime, nullable=True)
    last_walk_at = db.Column(db.DateTime, nullable=True)
    last_ipam_scan_at = db.Column(db.DateTime, nullable=True)
    updated_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    def __repr__(self):
        return (
            "PollerState("
            f"Id={self.id}, Ping={self.last_ping_at}, Snmp={self.last_snmp_at})"
        )
