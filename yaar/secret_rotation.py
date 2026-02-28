from __future__ import annotations

from datetime import datetime, timedelta

from yaar.models import Device, SecretStore


_DEVICE_SECRET_MAP = {
    "snmpv2": ("snmp_secret_id", "snmp_community"),
    "snmpv3_auth": ("snmp_v3_auth_secret_id", "snmp_v3_auth_key"),
    "snmpv3_priv": ("snmp_v3_priv_secret_id", "snmp_v3_priv_key"),
}


def normalize_secret_type(secret_type: str) -> str:
    normalized = (secret_type or "").strip().lower()
    return normalized


def supported_secret_types() -> tuple[str, ...]:
    return tuple(_DEVICE_SECRET_MAP.keys())


def rotate_device_secret(
    *,
    device: Device,
    secret_type: str,
    new_secret: str,
) -> SecretStore | None:
    normalized_type = normalize_secret_type(secret_type)
    mapping = _DEVICE_SECRET_MAP.get(normalized_type)
    if not mapping:
        raise ValueError("Unsupported secret type.")
    _column_name, property_name = mapping
    value = (new_secret or "").strip()
    if not value:
        raise ValueError("New secret value is required.")
    setattr(device, property_name, value)
    secret_id = getattr(device, mapping[0], None)
    if not secret_id:
        return None
    return SecretStore.query.get(secret_id)


def stale_secret_summary(max_age_days: int) -> dict[str, int]:
    threshold_days = max(1, int(max_age_days))
    cutoff = datetime.utcnow() - timedelta(days=threshold_days)
    stale_query = SecretStore.query.filter(
        SecretStore.active.is_(True),
        SecretStore.updated_at < cutoff,
    )
    total_stale = stale_query.count()
    by_type_rows = (
        stale_query.with_entities(SecretStore.secret_type)
        .all()
    )
    by_type: dict[str, int] = {}
    for (secret_type,) in by_type_rows:
        key = str(secret_type or "unknown")
        by_type[key] = by_type.get(key, 0) + 1
    return {
        "threshold_days": threshold_days,
        "total_stale": int(total_stale),
        "stale_snmp_community": int(by_type.get("snmp_community", 0)),
        "stale_snmpv3_auth": int(by_type.get("snmpv3_auth", 0)),
        "stale_snmpv3_priv": int(by_type.get("snmpv3_priv", 0)),
    }
