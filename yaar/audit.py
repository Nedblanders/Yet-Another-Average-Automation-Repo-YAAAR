from __future__ import annotations

import logging

from yaar.extensions import db
from yaar.models import AuditEvent

logger = logging.getLogger(__name__)


def record_audit_event(
    *,
    actor_id: int | None,
    event_type: str,
    entity_type: str | None = None,
    entity_id: int | None = None,
    details: dict | None = None,
    ip_address: str | None = None,
    commit: bool = True,
) -> None:
    event = AuditEvent(
        actor_id=actor_id,
        event_type=event_type,
        entity_type=entity_type,
        entity_id=entity_id,
        details=details or None,
        ip_address=ip_address,
    )
    db.session.add(event)
    if commit:
        try:
            db.session.commit()
        except Exception:
            db.session.rollback()
            logger.exception("Failed to record audit event %s.", event_type)
