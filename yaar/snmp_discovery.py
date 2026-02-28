import logging

from yaar.extensions import db
from yaar.models import DeviceMonitoredOid, SnmpOidProfile

logger = logging.getLogger(__name__)

SYSOBJECTID_OID = "1.3.6.1.2.1.1.2.0"
ENTSENSOR_TYPE_PREFIX = "1.3.6.1.2.1.99.1.1.1.1."
ENTSENSOR_VALUE_PREFIX = "1.3.6.1.2.1.99.1.1.1.4."
TEMPERATURE_TYPE = "8"


def find_sysobjectid(walk_data: dict[str, str]) -> str | None:
    return walk_data.get(SYSOBJECTID_OID)


def _select_profile(sysobjectid: str | None) -> SnmpOidProfile | None:
    if not sysobjectid:
        return None
    profiles = SnmpOidProfile.query.all()
    best_match = None
    best_len = 0
    for profile in profiles:
        prefix = (profile.sysobjectid_prefix or "").strip()
        if prefix and sysobjectid.startswith(prefix):
            if len(prefix) > best_len:
                best_match = profile
                best_len = len(prefix)
    if best_match:
        return best_match
    return None


def resolve_vendor(sysobjectid: str | None) -> str | None:
    profile = _select_profile(sysobjectid)
    if profile and profile.vendor:
        return profile.vendor
    return None


def _ensure_monitor(
    device_id: int,
    oid: str,
    label: str | None,
    data_type: str,
    metric: str,
    unit: str | None,
) -> DeviceMonitoredOid:
    existing = DeviceMonitoredOid.query.filter_by(
        device_id=device_id,
        oid=oid,
        metric=metric,
    ).first()
    if existing:
        return existing
    monitor = DeviceMonitoredOid(
        device_id=device_id,
        oid=oid,
        label=label,
        data_type=data_type,
        metric=metric,
        unit=unit,
    )
    db.session.add(monitor)
    return monitor


def apply_profile_monitors(device_id: int, sysobjectid: str | None) -> SnmpOidProfile | None:
    profile = _select_profile(sysobjectid)
    if not profile:
        return None

    for entry in profile.default_oids or []:
        if isinstance(entry, str):
            oid = entry.strip()
            label = None
            data_type = "string"
            metric = "generic"
            unit = None
        else:
            oid = str(entry.get("oid", "")).strip()
            label = entry.get("label")
            data_type = entry.get("data_type") or "string"
            metric = entry.get("metric") or "generic"
            unit = entry.get("unit")
        if not oid:
            continue
        _ensure_monitor(device_id, oid, label, data_type, metric, unit)

    if profile.temperature_oid:
        _ensure_monitor(
            device_id,
            profile.temperature_oid.strip(),
            "Temperature",
            "float",
            "temperature",
            "C",
        )

    return profile


def discover_temperature_oid(walk_data: dict[str, str]) -> str | None:
    for oid, value in walk_data.items():
        if not oid.startswith(ENTSENSOR_TYPE_PREFIX):
            continue
        if str(value).strip() != TEMPERATURE_TYPE:
            continue
        index = oid[len(ENTSENSOR_TYPE_PREFIX):]
        candidate = f"{ENTSENSOR_VALUE_PREFIX}{index}"
        if candidate in walk_data:
            return candidate
    return None


def apply_temperature_discovery(device_id: int, walk_data: dict[str, str]) -> str | None:
    existing = DeviceMonitoredOid.query.filter_by(
        device_id=device_id,
        metric="temperature",
    ).first()
    if existing:
        return existing.oid

    candidate = discover_temperature_oid(walk_data)
    if not candidate:
        return None
    _ensure_monitor(
        device_id,
        candidate,
        "Temperature",
        "float",
        "temperature",
        "C",
    )
    logger.info("Auto-discovered temperature OID %s for device %s", candidate, device_id)
    return candidate
