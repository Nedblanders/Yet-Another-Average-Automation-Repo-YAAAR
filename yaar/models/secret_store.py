from datetime import datetime

from yaar.extensions import db


class SecretStore(db.Model):
    __tablename__ = "secret_store"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(128), nullable=True)
    secret_type = db.Column(db.String(64), nullable=False)
    ciphertext = db.Column(db.LargeBinary, nullable=False)
    active = db.Column(db.Boolean, nullable=False, default=True)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    updated_at = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )

    def __repr__(self):
        return f"SecretStore(Id={self.id}, Type={self.secret_type}, Active={self.active})"
