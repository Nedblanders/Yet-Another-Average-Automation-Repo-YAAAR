from datetime import datetime

from yaar.extensions import db


class DeviceConfigBackup(db.Model):
    __tablename__ = "device_config_backups"

    id = db.Column(db.Integer, primary_key=True)
    batch_id = db.Column(db.String(64), nullable=False, index=True)
    execution_id = db.Column(db.String(64), nullable=True, index=True)
    device_id = db.Column(db.Integer, db.ForeignKey("devices.id"), nullable=False, index=True)
    requested_by_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=True,
        index=True,
    )
    status = db.Column(db.String(32), nullable=False, default="pending", index=True)
    vendor_profile = db.Column(db.String(32), nullable=False, index=True)
    wrapper_name = db.Column(db.String(32), nullable=False)
    strategy = db.Column(db.String(32), nullable=False, default="ssh_cli_pull")
    source_name = db.Column(db.String(32), nullable=False, index=True)
    source_label = db.Column(db.String(128), nullable=False)
    command = db.Column(db.String(255), nullable=False)
    runtime = db.Column(db.String(32), nullable=True)
    host = db.Column(db.String(255), nullable=True)
    port = db.Column(db.Integer, nullable=True)
    error = db.Column(db.Text, nullable=True)
    config_text = db.Column(db.Text, nullable=True)
    config_sha256 = db.Column(db.String(64), nullable=True, index=True)
    changed_since_last = db.Column(db.Boolean, nullable=True)
    line_count = db.Column(db.Integer, nullable=False, default=0)
    byte_count = db.Column(db.Integer, nullable=False, default=0)
    details = db.Column(db.JSON, nullable=True)
    collected_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow, index=True)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow, index=True)

    device = db.relationship("Device", back_populates="config_backups")
    requested_by = db.relationship("User", foreign_keys=[requested_by_id])

    def __repr__(self):
        return (
            "DeviceConfigBackup("
            f"Id={self.id}, DeviceId={self.device_id}, "
            f"Source={self.source_name}, Status={self.status})"
        )
