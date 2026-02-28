from datetime import datetime

from sqlalchemy import event

from yaar.extensions import db


class AuditEvent(db.Model):
    __tablename__ = "audit_events"

    id = db.Column(db.Integer, primary_key=True)
    actor_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)
    event_type = db.Column(db.String(64), nullable=False)
    entity_type = db.Column(db.String(64), nullable=True)
    entity_id = db.Column(db.Integer, nullable=True)
    details = db.Column(db.JSON, nullable=True)
    ip_address = db.Column(db.String(64), nullable=True)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    def __repr__(self):
        return f"AuditEvent(Id={self.id}, Type={self.event_type})"


@event.listens_for(AuditEvent, "before_update")
def _prevent_audit_event_update(_mapper, _connection, _target) -> None:
    raise ValueError("AuditEvent records are immutable and cannot be updated.")


@event.listens_for(AuditEvent, "before_delete")
def _prevent_audit_event_delete(_mapper, _connection, _target) -> None:
    raise ValueError("AuditEvent records are immutable and cannot be deleted.")
