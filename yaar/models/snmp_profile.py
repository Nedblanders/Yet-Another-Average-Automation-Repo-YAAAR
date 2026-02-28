from datetime import datetime

from yaar.extensions import db


class SnmpOidProfile(db.Model):
    __tablename__ = "snmp_oid_profiles"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(64), nullable=False)
    vendor = db.Column(db.String(64), nullable=False)
    sysobjectid_prefix = db.Column(db.String(64), nullable=True)
    temperature_oid = db.Column(db.String(255), nullable=True)
    default_oids = db.Column(db.JSON, nullable=False, default=list)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    updated_at = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )

    def __repr__(self):
        return (
            f"SnmpOidProfile(Id={self.id}, Vendor={self.vendor}, "
            f"Prefix={self.sysobjectid_prefix})"
        )
