from datetime import datetime

from yaar.extensions import db


class SshHostKey(db.Model):
    __tablename__ = "ssh_host_keys"

    id = db.Column(db.Integer, primary_key=True)
    hostname = db.Column(db.String(255), nullable=False, index=True)
    port = db.Column(db.Integer, nullable=False, default=22, index=True)
    key_type = db.Column(db.String(32), nullable=False)
    key_data = db.Column(db.Text, nullable=False)
    fingerprint_sha256 = db.Column(db.String(128), nullable=False, index=True)
    status = db.Column(db.String(16), nullable=False, default="pending", index=True)
    source = db.Column(db.String(32), nullable=False, default="manual")
    comment = db.Column(db.String(255), nullable=True)
    first_seen_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    last_seen_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    approved_at = db.Column(db.DateTime, nullable=True)
    approved_by_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)
    rejected_at = db.Column(db.DateTime, nullable=True)
    rejected_by_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)

    approved_by = db.relationship("User", foreign_keys=[approved_by_id])
    rejected_by = db.relationship("User", foreign_keys=[rejected_by_id])

    __table_args__ = (
        db.UniqueConstraint(
            "hostname",
            "port",
            "fingerprint_sha256",
            name="uq_ssh_host_key_host_port_fingerprint",
        ),
    )

    def __repr__(self):
        return (
            "SshHostKey("
            f"Id={self.id}, Host={self.hostname}, Port={self.port}, "
            f"Fingerprint={self.fingerprint_sha256}, Status={self.status})"
        )
