from __future__ import annotations

from yaar.extensions import db
from yaar.models import DeviceChange


def _stringify(value) -> str | None:
    if value is None:
        return None
    text = str(value).strip()
    return text if text else None


def record_device_change(
    device_id: int,
    field_name: str,
    old_value,
    new_value,
    source: str,
) -> DeviceChange | None:
    old_text = _stringify(old_value)
    new_text = _stringify(new_value)
    if old_text == new_text:
        return None
    change = DeviceChange(
        device_id=device_id,
        field_name=field_name,
        old_value=old_text,
        new_value=new_text,
        source=source,
    )
    db.session.add(change)
    return change
