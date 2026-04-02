import logging
import math
import platform
import re
import socket
import subprocess
import time
from dataclasses import dataclass
from datetime import datetime, timedelta
from enum import IntEnum
from typing import TypedDict, cast

from flask import current_app, has_app_context
from ping3 import ping as ping3_ping
from sqlalchemy import or_

from yaar.extensions import db
from yaar.models import (
    DeviceInterface,
    DeviceInterfaceAddress,
    DeviceInterfaceNeighbor,
    DeviceInterfaceSample,
    DevicePingSample,
    DeviceRoute,
    DeviceSnmpSample,
    DeviceSnmpWalk,
)
from yaar.snmp_client import (
    DEFAULT_OIDS,
    fetch_snmp_data,
    resolve_oid_names,
    walk_snmp_data,
)
from yaar.snmp_discovery import (
    apply_profile_monitors,
    apply_temperature_discovery,
    find_sysobjectid,
    resolve_vendor,
)
from yaar.snmp_inventory import (
    InterfaceInfo,
    RouteInfo,
    discover_interfaces,
    discover_routes,
    pick_default_gateway,
)
from yaar.change_log import record_device_change

logger = logging.getLogger(__name__)

_FIRMWARE_RE = re.compile(r"(?:Version|version|ver|Ver)\s*[:]?\s*([A-Za-z0-9._-]+)")
_HOSTNAME_RE = re.compile(r"^[A-Za-z0-9._-]+$") #Characters allowed in hostnames

class InterfaceOperStatus(IntEnum):
    UP = 1
    DOWN = 2
    TESTING = 3
    DORMANT = 5
    NOT_PRESENT = 6
    LOWER_LAYER_DOWN = 7


_INTERFACE_STATUS_LABELS = {
    InterfaceOperStatus.UP.value: "Up",
    InterfaceOperStatus.DOWN.value: "Down",
    InterfaceOperStatus.TESTING.value: "Testing",
    InterfaceOperStatus.DORMANT.value: "Dormant",
    InterfaceOperStatus.NOT_PRESENT.value: "Down",
    InterfaceOperStatus.LOWER_LAYER_DOWN.value: "Down",
}
_INTERFACE_DOWN_STATUSES = {
    InterfaceOperStatus.DOWN.value,
    InterfaceOperStatus.NOT_PRESENT.value,
    InterfaceOperStatus.LOWER_LAYER_DOWN.value,
}


@dataclass
class HealthResult:
    status: str
    ping_success: bool | None
    ping_latency_ms: float | None
    snmp_success: bool | None
    error: str | None
    snmp_data: dict[str, object]


@dataclass(frozen=True)
class PingStateSnapshot:
    success: bool | None
    latency_ms: float | None
    consecutive_failures: int
    last_result_at: datetime | None
    is_recent: bool
    online: bool | None


@dataclass(frozen=True)
class MonitorSnapshot:
    id: int
    oid: str
    label: str | None
    data_type: str
    metric: str
    unit: str | None


@dataclass(frozen=True)
class DevicePollSnapshot:
    device_id: int
    hostname: str | None
    ip_address: str
    alive_check_method: str
    snmp_port: int
    snmp_community: str | None
    snmp_community_error: str | None
    snmp_v3_user: str | None
    snmp_v3_auth_key: str | None
    snmp_v3_auth_protocol: str | None
    snmp_v3_priv_key: str | None
    snmp_v3_priv_protocol: str | None
    monitors: list[MonitorSnapshot]


@dataclass
class PollData:
    ping_success: bool | None
    ping_latency_ms: float | None
    snmp_success: bool | None
    error: str | None
    snmp_data: dict[str, object]
    interfaces: dict[int, InterfaceInfo] | None
    routes: list[RouteInfo] | None
    uptime_ticks: int | None
    uptime_display: str | None
    snmp_enabled: bool
    snmp_diagnostics: list[str]
    inventory_attempted: bool = False


@dataclass
class InventoryData:
    success: bool
    error: str | None
    interfaces: dict[int, InterfaceInfo] | None
    routes: list[RouteInfo] | None
    default_gateway: str | None
    diagnostics: list[str]


class InterfaceSampleRow(TypedDict):
    row: DeviceInterface
    admin_status: int | None
    oper_status: int | None
    in_bps: float | None
    out_bps: float | None
    utilization_pct: float | None
    in_errors: int | None
    out_errors: int | None
    in_discards: int | None
    out_discards: int | None
    in_octets: int | None
    out_octets: int | None
    hc_in_octets: int | None
    hc_out_octets: int | None


@dataclass
class WalkData:
    success: bool
    data: dict[str, str]
    mib_data: dict[str, object]
    error: str | None
    duration_ms: int
    root_oids: list[str]
    oid_count: int
    sysobjectid: str | None


def _truncate(value: str | None, limit: int) -> str | None:
    """
    Truncate a string to the specified limit of characters.
    
    Args:
        value (str | None): The string to truncate.
        limit (int): The maximum number of characters allowed.

    Returns:
        str | None: The truncated string, or None if the input was None.    
    """
    if not value:
        return None
    
    value = value.strip()
    
    return value[:limit] if len(value) > limit else value


def _extract_firmware(sys_descr: str | None) -> str | None:
    """
    Extract firmware version from sysDescr using regex.

    Args:
        sys_descr (str | None): The sysDescr string from SNMP.
    
    Returns:
        str | None: The extracted firmware version, or None if not found.
    """
    if not sys_descr:
        return None
    match = _FIRMWARE_RE.search(sys_descr)
    if not match:
        return None
    return match.group(1)


def _format_timedelta(seconds: float) -> str:
    """
    Format a duration in seconds as HH:MM:SS, including days when present.

    Args:
        seconds (float): Duration in seconds.

    Returns:
        str: Formatted duration string.
    """
    seconds = int(seconds)
    days, remainder = divmod(seconds, 86400)
    hours, remainder = divmod(remainder, 3600)
    minutes, seconds = divmod(remainder, 60)
    if days:
        return f"{days}d {hours:02d}:{minutes:02d}:{seconds:02d}"
    return f"{hours:02d}:{minutes:02d}:{seconds:02d}"


def _format_uptime_ticks(raw: str | None) -> tuple[int | None, str | None]:
    """
    Parse SNMP timeticks and return both raw ticks and a formatted uptime string.

    Args:
        raw (str | None): Raw timeticks value from SNMP.

    Returns:
        tuple[int | None, str | None]: Parsed tick count and formatted uptime.
    """
    if not raw:
        return None, None
    try:
        ticks = int(float(raw))
    except ValueError:
        return None, None
    seconds = ticks / 100.0
    return ticks, _format_timedelta(seconds)


def _to_optional_str(value: object | None) -> str | None:
    """
    Convert a value to string while preserving None.

    Args:
        value (object | None): Value to convert.

    Returns:
        str | None: String representation of the value, or None.
    """
    if value is None:
        return None
    return str(value)


def _is_snmp_placeholder(value: str | None) -> bool:
    """
    Check if SNMP returned a not supported or no such device placeholder value.

    Args:
        value (str | None): The SNMP value to check.
    
    Returns:
        bool: True if the value is a placeholder, False otherwise.
    """
    if not value:
        return True
    lowered = value.lower()
    return "no such" in lowered or "not supported" in lowered


def _snmp_display_value(
    data: dict[str, object], key: str, *fallback_keys: str
) -> str | None:
    """
    Retrieve a display-friendly SNMP value using a key and optional fallbacks.

    Prefers values from the `_display` map, then falls back to raw values.

    Args:
        data (dict[str, object]): SNMP payload dictionary.
        key (str): Primary key to resolve.
        *fallback_keys (str): Additional keys checked in order.

    Returns:
        str | None: Resolved value as a string, or None if not found.
    """
    display = data.get("_display")
    if isinstance(display, dict):
        for name in (key, *fallback_keys):
            if name in display:
                value = display.get(name)
                if value is None:
                    continue
                return str(value)
    for name in (key, *fallback_keys):
        if name in data:
            value = data.get(name)
            if value is None:
                continue
            return str(value)
    return None


def _apply_snmp_fields(device, data: dict[str, object]) -> None:
    """
    Update a device's fields based on returned SNMP data. Fields updated include:
        - hostname
        - serial number
        - manufacturer
        - model
        - firmware version

    Args:
        device: The device object to update.
        data (dict[str, str]): The SNMP data dictionary.
    """

    if not data:
        return

    source = "snmp"

    #Update the hostname
    hostname = _snmp_display_value(data, "hostname", "sysName")

    if hostname and not _is_snmp_placeholder(hostname):
        new_hostname = _truncate(hostname, 64)
        if new_hostname and new_hostname != device.hostname:
            if not _HOSTNAME_RE.match(new_hostname):
                logger.warning(
                    "Skipping SNMP hostname update for device %s; invalid format.",
                    device.id,
                )
            else:
                from yaar.models import Device

                existing = Device.query.filter(
                    Device.hostname == new_hostname,
                    Device.id != device.id,
                ).first()
                if existing:
                    logger.warning(
                        "Skipping SNMP hostname update for device %s; hostname in use.",
                        device.id,
                    )
                else:
                    record_device_change(
                        device.id,
                        "hostname",
                        device.hostname,
                        new_hostname,
                        source,
                    )
                    device.hostname = new_hostname

    #Update the serial number
    serial_number = _snmp_display_value(data, "serial_number", "serialNumber")
    if serial_number and not _is_snmp_placeholder(serial_number):
        new_serial = _truncate(serial_number, 64)
        if new_serial and new_serial != device.serial_number:
            from yaar.models import Device

            existing = Device.query.filter(
                Device.serial_number == new_serial,
                Device.id != device.id,
            ).first()
            if existing:
                logger.warning(
                    "Skipping SNMP serial update for device %s; serial in use.",
                    device.id,
                )
            else:
                record_device_change(
                    device.id,
                    "serial_number",
                    device.serial_number,
                    new_serial,
                    source,
                )
                device.serial_number = new_serial

    #Update the Manufacturer
    manufacturer = _snmp_display_value(data, "manufacturer")
    if manufacturer and not _is_snmp_placeholder(manufacturer):
        new_manufacturer = _truncate(manufacturer, 64)
        if new_manufacturer and new_manufacturer != device.manufacturer:
            record_device_change(
                device.id,
                "manufacturer",
                device.manufacturer,
                new_manufacturer,
                source,
            )
            device.manufacturer = new_manufacturer
    elif _snmp_display_value(data, "sysObjectID") and not device.manufacturer:
        sys_objectid = _snmp_display_value(data, "sysObjectID")
        if sys_objectid and not _is_snmp_placeholder(sys_objectid):
            device.manufacturer = _truncate(sys_objectid, 64)

    #Update the Model (Hardware model of the device)
    model = _snmp_display_value(data, "model")
    if model and not _is_snmp_placeholder(model):
        new_model = _truncate(model, 64)
        if new_model and new_model != device.model:
            record_device_change(
                device.id,
                "model",
                device.model,
                new_model,
                source,
            )
            device.model = new_model
    else:
        sys_descr = _snmp_display_value(data, "sysDescr")
        if sys_descr and not _is_snmp_placeholder(sys_descr):
            new_model = _truncate(sys_descr, 64)
            if new_model and new_model != device.model:
                record_device_change(
                    device.id,
                    "model",
                    device.model,
                    new_model,
                    source,
                )
                device.model = new_model

    #Update the Firmware Version
    firmware_version = _snmp_display_value(data, "firmware_version")
    parsed = None
    if firmware_version and not _is_snmp_placeholder(firmware_version):
        new_firmware = _truncate(firmware_version, 64)
        if new_firmware and new_firmware != device.firmware_version:
            record_device_change(
                device.id,
                "firmware_version",
                device.firmware_version,
                new_firmware,
                source,
            )
            device.firmware_version = new_firmware
    else:
        sys_descr = _snmp_display_value(data, "sysDescr")
        parsed = _extract_firmware(sys_descr)
    if parsed:
        new_parsed = _truncate(parsed, 64)
        if new_parsed and new_parsed != device.firmware_version:
            record_device_change(
                device.id,
                "firmware_version",
                device.firmware_version,
                new_parsed,
                source,
            )
            device.firmware_version = new_parsed

    sys_descr = _snmp_display_value(data, "sysDescr")
    if sys_descr and not _is_snmp_placeholder(sys_descr):
        new_sys_descr = _truncate(sys_descr, 255)
        if new_sys_descr and new_sys_descr != device.system_description:
            record_device_change(
                device.id,
                "system_description",
                device.system_description,
                new_sys_descr,
                source,
            )
            device.system_description = new_sys_descr

    sys_location = _snmp_display_value(data, "sysLocation")
    if sys_location and not _is_snmp_placeholder(sys_location):
        new_location = _truncate(sys_location, 128)
        if new_location and new_location != device.system_location:
            record_device_change(
                device.id,
                "system_location",
                device.system_location,
                new_location,
                source,
            )
            device.system_location = new_location

    default_gateway = _snmp_display_value(data, "default_gateway")
    if default_gateway and not _is_snmp_placeholder(default_gateway):
        new_gateway = _truncate(default_gateway, 45)
        if new_gateway and new_gateway != device.management_default_gateway:
            record_device_change(
                device.id,
                "management_default_gateway",
                device.management_default_gateway,
                new_gateway,
                source,
            )
            device.management_default_gateway = new_gateway

def _parse_temperature(value: str | None) -> float | None:
    """
    Extract the first numeric temperature value from an SNMP string.

    Args:
        value (str | None): Raw temperature-like value.

    Returns:
        float | None: Parsed temperature in Celsius, if extractable.
    """
    if not value:
        return None
    match = re.search(r"(-?\d+(?:\.\d+)?)", str(value))
    if not match:
        return None
    try:
        return float(match.group(1))
    except ValueError:
        return None


def _interface_is_down(admin_status: int | None, oper_status: int | None) -> bool:
    """
    Determine whether an interface should be treated as down.

    Args:
        admin_status (int | None): Interface administrative status.
        oper_status (int | None): Interface operational status.

    Returns:
        bool: True when operationally down and not administratively disabled.
    """
    if admin_status == 2:
        return False
    return oper_status in _INTERFACE_DOWN_STATUSES


def _format_interface_status(oper_status: int | None) -> str:
    """
    Convert an interface operational status code into a display label.

    Args:
        oper_status (int | None): Operational status code.

    Returns:
        str: Human-readable interface status label.
    """
    if oper_status is None:
        return "Unknown"
    return _INTERFACE_STATUS_LABELS.get(oper_status, "Unknown")


def _has_down_interfaces_from_inventory(
    interfaces: dict[int, InterfaceInfo] | None,
) -> bool:
    """
    Check inventory data for any interface currently considered down.

    Args:
        interfaces (dict[int, InterfaceInfo] | None): Discovered interfaces keyed by index.

    Returns:
        bool: True if at least one interface is down.
    """
    if not interfaces:
        return False
    for info in interfaces.values():
        if _interface_is_down(
            info.admin_status,
            info.oper_status,
        ):
            return True
    return False


def _has_down_interfaces_from_db(device_id: int) -> bool:
    """
    Check persisted interface rows for any interface currently considered down.

    Args:
        device_id (int): Device identifier.

    Returns:
        bool: True if at least one stored interface is down.
    """
    return (
        db.session.query(DeviceInterface.id)
        .filter(DeviceInterface.device_id == device_id)
        .filter(
            or_(
                DeviceInterface.is_monitored.is_(True),
                DeviceInterface.is_monitored.is_(None),
            )
        )
        .filter(DeviceInterface.oper_status.in_(_INTERFACE_DOWN_STATUSES))
        .filter(
            or_(
                DeviceInterface.admin_status.is_(None),
                DeviceInterface.admin_status != 2,
            )
        )
        .first()
        is not None
    )


def _coerce_snmp_value(
    value: object | None,
    data_type: str,
) -> float | int | str | None:
    """
    Convert a raw SNMP value into the configured monitor data type.

    Args:
        value (object | None): Raw SNMP value.
        data_type (str): Target type name (`int`, `integer`, `float`, or text).

    Returns:
        float | int | str | None: Coerced value or None when conversion fails.
    """
    if value is None:
        return None
    text = str(value).strip()
    if data_type in ("int", "integer"):
        try:
            return int(float(text))
        except ValueError:
            return None
    if data_type == "float":
        try:
            return float(text)
        except ValueError:
            return None
    return text


def _counter_delta(new_value: int | None, old_value: int | None) -> int | None:
    """
    Compute a monotonic counter delta between two samples.

    Args:
        new_value (int | None): New counter value.
        old_value (int | None): Previous counter value.

    Returns:
        int | None: Delta when both values are valid and non-decreasing, else None.
    """
    if new_value is None or old_value is None:
        return None
    if new_value < old_value:
        return None
    return new_value - old_value


def _compute_interface_rates(
    existing: DeviceInterface,
    new_info: InterfaceInfo,
    now: datetime,
) -> tuple[float | None, float | None, float | None]:
    """
    Compute interface in/out throughput and utilization from poll counter deltas.

    Prefers 64-bit octet counters when both old and new values are available, and
    falls back to 32-bit counters otherwise.

    Args:
        existing (DeviceInterface): Previously stored interface counters/timestamps.
        new_info (InterfaceInfo): Newly discovered interface counters and speed.
        now (datetime): Timestamp of the current poll.

    Returns:
        tuple[float | None, float | None, float | None]: Inbound bps, outbound bps,
        and utilization percent. Any value may be None when timing/counter data is
        missing or invalid.
    """
    last_polled = existing.last_polled_at or existing.updated_at
    if not last_polled:
        return None, None, None
    delta_seconds = (now - last_polled).total_seconds()
    if delta_seconds <= 0:
        return None, None, None

    if new_info.counters.hc_in_octets is not None and existing.hc_in_octets is not None:
        old_in = existing.hc_in_octets
        new_in = new_info.counters.hc_in_octets
    else:
        old_in = existing.in_octets
        new_in = new_info.counters.in_octets

    if new_info.counters.hc_out_octets is not None and existing.hc_out_octets is not None:
        old_out = existing.hc_out_octets
        new_out = new_info.counters.hc_out_octets
    else:
        old_out = existing.out_octets
        new_out = new_info.counters.out_octets

    in_delta = _counter_delta(new_in, old_in)
    out_delta = _counter_delta(new_out, old_out)

    in_bps = (in_delta * 8.0 / delta_seconds) if in_delta is not None else None
    out_bps = (out_delta * 8.0 / delta_seconds) if out_delta is not None else None

    utilization_pct = None
    if new_info.speed_bps and (in_bps is not None or out_bps is not None):
        peak = max(value for value in (in_bps, out_bps) if value is not None)
        utilization_pct = (peak / new_info.speed_bps) * 100.0

    return in_bps, out_bps, utilization_pct


def _apply_interface_inventory(
    device_id: int,
    interfaces: dict[int, InterfaceInfo],
) -> None:
    """
    Synchronize discovered interface inventory and samples for a device.

    Updates existing rows, creates missing rows, removes stale rows, and stores
    interface samples, addresses, and neighbors for the current poll.

    Args:
        device_id (int): Device identifier.
        interfaces (dict[int, InterfaceInfo]): Discovered interfaces keyed by index.

    Returns:
        None
    """
    existing_rows = cast(
        list[DeviceInterface],
        DeviceInterface.query.filter_by(device_id=device_id).all(),
    )
    existing_by_index: dict[int, DeviceInterface] = {
        int(row.if_index): row for row in existing_rows
    }
    now = datetime.utcnow()
    updated: dict[int, DeviceInterface] = {}
    sample_rows: list[InterfaceSampleRow] = []

    for if_index, info in interfaces.items():
        row = existing_by_index.get(if_index)
        old_description: str | None = None
        old_status_label: str | None = None
        if row is None:
            row = DeviceInterface()
            row.device_id = device_id
            row.if_index = info.if_index
            db.session.add(row)
            is_existing = False
        else:
            is_existing = True
            old_description = str(row.alias or row.descr or "").strip()
            old_status_label = _format_interface_status(row.oper_status)
        if row.is_monitored is None:
            row.is_monitored = True
        if not isinstance(row.criticality, int) or row.criticality < 1 or row.criticality > 5:
            row.criticality = 3
        updated[if_index] = row
        in_bps, out_bps, utilization_pct = _compute_interface_rates(row, info, now)
        if is_existing:
            new_description = str(info.alias or info.descr or "").strip()
            if old_description != new_description:
                record_device_change(
                    device_id,
                    f"interface_{if_index}_description",
                    old_description or None,
                    new_description or None,
                    "snmp",
                )
            new_status_label = _format_interface_status(info.oper_status)
            if old_status_label != new_status_label:
                record_device_change(
                    device_id,
                    f"interface_{if_index}_status",
                    old_status_label,
                    new_status_label,
                    "snmp",
                )

        row.name = info.name
        row.descr = info.descr
        row.alias = info.alias
        row.admin_status = info.admin_status
        row.oper_status = info.oper_status
        row.if_type = info.if_type
        row.mtu = info.mtu
        row.speed_bps = info.speed_bps
        row.high_speed_mbps = info.high_speed_mbps
        row.in_octets = info.counters.in_octets
        row.out_octets = info.counters.out_octets
        row.in_ucast_pkts = info.counters.in_ucast_pkts
        row.out_ucast_pkts = info.counters.out_ucast_pkts
        row.in_mcast_pkts = info.counters.in_mcast_pkts
        row.out_mcast_pkts = info.counters.out_mcast_pkts
        row.in_bcast_pkts = info.counters.in_bcast_pkts
        row.out_bcast_pkts = info.counters.out_bcast_pkts
        row.in_errors = info.counters.in_errors
        row.out_errors = info.counters.out_errors
        row.in_discards = info.counters.in_discards
        row.out_discards = info.counters.out_discards
        row.hc_in_octets = info.counters.hc_in_octets
        row.hc_out_octets = info.counters.hc_out_octets
        row.hc_in_ucast_pkts = info.counters.hc_in_ucast_pkts
        row.hc_out_ucast_pkts = info.counters.hc_out_ucast_pkts
        row.hc_in_mcast_pkts = info.counters.hc_in_mcast_pkts
        row.hc_out_mcast_pkts = info.counters.hc_out_mcast_pkts
        row.hc_in_bcast_pkts = info.counters.hc_in_bcast_pkts
        row.hc_out_bcast_pkts = info.counters.hc_out_bcast_pkts
        row.in_bps = in_bps
        row.out_bps = out_bps
        row.utilization_pct = utilization_pct
        row.last_polled_at = now
        sample_rows.append(
            {
                "row": row,
                "admin_status": info.admin_status,
                "oper_status": info.oper_status,
                "in_bps": in_bps,
                "out_bps": out_bps,
                "utilization_pct": utilization_pct,
                "in_errors": info.counters.in_errors,
                "out_errors": info.counters.out_errors,
                "in_discards": info.counters.in_discards,
                "out_discards": info.counters.out_discards,
                "in_octets": info.counters.in_octets,
                "out_octets": info.counters.out_octets,
                "hc_in_octets": info.counters.hc_in_octets,
                "hc_out_octets": info.counters.hc_out_octets,
            }
        )

    for if_index, row in existing_by_index.items():
        if if_index not in interfaces:
            db.session.delete(row)

    db.session.flush()
    for sample in sample_rows:
        row = sample["row"]
        interface_id = row.id
        if interface_id is None:
            continue
        interface_sample = DeviceInterfaceSample()
        interface_sample.interface_id = interface_id
        interface_sample.collected_at = now
        interface_sample.admin_status = sample["admin_status"]
        interface_sample.oper_status = sample["oper_status"]
        interface_sample.in_bps = sample["in_bps"]
        interface_sample.out_bps = sample["out_bps"]
        interface_sample.utilization_pct = sample["utilization_pct"]
        interface_sample.in_errors = sample["in_errors"]
        interface_sample.out_errors = sample["out_errors"]
        interface_sample.in_discards = sample["in_discards"]
        interface_sample.out_discards = sample["out_discards"]
        interface_sample.in_octets = sample["in_octets"]
        interface_sample.out_octets = sample["out_octets"]
        interface_sample.hc_in_octets = sample["hc_in_octets"]
        interface_sample.hc_out_octets = sample["hc_out_octets"]
        db.session.add(interface_sample)
    interface_ids = [row.id for row in updated.values() if row.id is not None]
    if interface_ids:
        DeviceInterfaceAddress.query.filter(
            DeviceInterfaceAddress.interface_id.in_(interface_ids)
        ).delete(synchronize_session=False)
        DeviceInterfaceNeighbor.query.filter(
            DeviceInterfaceNeighbor.interface_id.in_(interface_ids)
        ).delete(synchronize_session=False)

    for if_index, row in updated.items():
        interface_id = row.id
        if interface_id is None:
            continue
        info = interfaces.get(if_index)
        if not info:
            continue
        for address in info.addresses:
            interface_address = DeviceInterfaceAddress()
            interface_address.interface_id = interface_id
            interface_address.ip_address = address.ip
            interface_address.prefix_length = address.prefix_length
            interface_address.netmask = address.netmask
            interface_address.address_family = address.family
            db.session.add(interface_address)
        for neighbor in info.neighbors:
            interface_neighbor = DeviceInterfaceNeighbor()
            interface_neighbor.interface_id = interface_id
            interface_neighbor.protocol = neighbor.protocol
            interface_neighbor.local_if_index = neighbor.local_ifindex
            interface_neighbor.local_if_name = neighbor.local_if_name
            interface_neighbor.remote_device_id = neighbor.remote_device_id
            interface_neighbor.remote_port = neighbor.remote_port
            interface_neighbor.remote_platform = neighbor.platform
            interface_neighbor.remote_capabilities = neighbor.capabilities
            db.session.add(interface_neighbor)


def _apply_routes(device_id: int, routes: list[RouteInfo]) -> None:
    """
    Replace persisted routes for a device with the latest discovered routes.

    Args:
        device_id (int): Device identifier.
        routes (list[RouteInfo]): Discovered route entries.

    Returns:
        None
    """
    DeviceRoute.query.filter_by(device_id=device_id).delete(synchronize_session=False)
    for route in routes:
        device_route = DeviceRoute()
        device_route.device_id = device_id
        device_route.destination = route.destination
        device_route.mask = route.mask
        device_route.prefix_length = route.prefix_length
        device_route.next_hop = route.next_hop
        device_route.if_index = route.if_index
        device_route.protocol = route.protocol
        db.session.add(device_route)


def _mark_interfaces_unknown(device_id: int) -> int:
    """
    Immediately mark persisted interfaces as unknown after an SNMP poll failure.

    Args:
        device_id (int): Device identifier.

    Returns:
        int: Number of interface rows updated.
    """
    rows = cast(
        list[DeviceInterface],
        DeviceInterface.query.filter_by(device_id=device_id).all(),
    )
    if not rows:
        return 0
    now = datetime.utcnow()
    updated_count = 0
    for row in rows:
        if row.admin_status is None and row.oper_status is None:
            continue
        old_status_label = _format_interface_status(row.oper_status)
        row.admin_status = None
        row.oper_status = None
        row.in_bps = None
        row.out_bps = None
        row.utilization_pct = None
        row.last_polled_at = now
        sample = DeviceInterfaceSample()
        sample.interface_id = row.id
        sample.collected_at = now
        sample.admin_status = None
        sample.oper_status = None
        db.session.add(sample)
        if old_status_label != "Unknown":
            record_device_change(
                device_id,
                f"interface_{row.if_index}_status",
                old_status_label,
                "Unknown",
                "snmp",
            )
        updated_count += 1
    return updated_count


def mark_interfaces_unknown(device_id: int) -> int:
    """
    Public helper to mark all interfaces for a device as unknown.

    Args:
        device_id (int): Device identifier.

    Returns:
        int: Number of interface rows updated.
    """
    return _mark_interfaces_unknown(device_id)


def _parse_ping_latency(output: str) -> float | None:
    """
    Parse ping command output and extract latency in milliseconds.

    Args:
        output (str): Combined stdout/stderr ping output.

    Returns:
        float | None: Parsed latency value, or None if not found.
    """
    if not output:
        return None
    match = re.search(r"time[=<]?\s*([0-9.]+)\s*ms", output, re.IGNORECASE)
    if not match:
        return None
    try:
        return float(match.group(1))
    except ValueError:
        return None


def _ping_output_indicates_success(output: str) -> bool:
    """
    Determine if ping command output represents a successful echo reply.

    This is stricter than exit code checks to avoid false positives such as
    "Destination host unreachable" responses.
    """
    if not output:
        return False
    lowered = output.lower()
    failure_markers = (
        "unreachable",
        "timed out",
        "request timeout",
        "100% packet loss",
        "general failure",
        "could not find host",
        "transmit failed",
    )
    if any(marker in lowered for marker in failure_markers):
        return False
    success_markers = (
        "ttl=",
        "bytes from",
        "reply from",
    )
    return any(marker in lowered for marker in success_markers)


def _parse_ping_reply_source(output: str) -> str | None:
    """
    Extract the reply-source IPv4 address from ping command output.

    Returns:
        str | None: Reply source IPv4 address, or None if it cannot be parsed.
    """
    if not output:
        return None
    patterns = (
        r"reply from\s+([0-9]{1,3}(?:\.[0-9]{1,3}){3})",  # Windows
        r"bytes from\s+([0-9]{1,3}(?:\.[0-9]{1,3}){3})",  # Linux/macOS
        r"bytes from\s+[^()]+?\(([0-9]{1,3}(?:\.[0-9]{1,3}){3})\)",  # Linux/macOS with hostname
    )
    for pattern in patterns:
        match = re.search(pattern, output, re.IGNORECASE)
        if match:
            return match.group(1)
    return None


def _ping_host_subprocess(ip_address: str, timeout: float) -> tuple[bool, float | None]:
    """
    Ping a host via the system ping command as a fallback transport.

    Args:
        ip_address (str): Destination IP address.
        timeout (float): Timeout in seconds.

    Returns:
        tuple[bool, float | None]: Success flag and latency in milliseconds.
    """
    if platform.system().lower().startswith("win"):
        timeout_ms = max(1, int(timeout * 1000))
        cmd = ["ping", "-n", "1", "-w", str(timeout_ms), ip_address]
    else:
        cmd = ["ping", "-c", "1", "-W", str(max(1, int(timeout))), ip_address]
    start = time.monotonic()
    result = subprocess.run(cmd, capture_output=True, text=True, check=False)
    output = (result.stdout or "") + (result.stderr or "")
    latency = _parse_ping_latency(output)
    success = result.returncode == 0 and _ping_output_indicates_success(output)
    reply_source = _parse_ping_reply_source(output)
    if success and reply_source and reply_source != ip_address:
        logger.warning(
            "Ping reply source mismatch for %s (reply from %s). Treating as unreachable.",
            ip_address,
            reply_source,
        )
        return False, None
    if latency is None and success:
        latency = (time.monotonic() - start) * 1000.0
    if not success:
        return False, None
    return True, latency


def _native_ping_host(ip_address: str, timeout: float) -> tuple[bool, float | None]:
    timeout_seconds = max(1, math.ceil(timeout))
    latency_ms = ping3_ping(ip_address, timeout=timeout_seconds, unit="ms")
    if isinstance(latency_ms, bool):
        return False, None
    if isinstance(latency_ms, (int, float)):
        return True, float(latency_ms)
    return False, None


def _prefer_native_icmp() -> bool:
    if not has_app_context():
        return False
    return bool(current_app.config.get("PING_USE_NATIVE_ICMP", False))


def ping_host(ip_address: str, timeout: float = 1.0) -> tuple[bool, float | None]:
    """Ping a host to check if it's reachable."""
    try:
        resolved_ip = socket.getaddrinfo(
            ip_address,
            None,
            socket.AF_INET,
            socket.SOCK_DGRAM,
        )[0][4][0]
    except socket.gaierror:
        return False, None

    if not _prefer_native_icmp():
        try:
            return _ping_host_subprocess(resolved_ip, timeout)
        except FileNotFoundError:
            logger.warning(
                "System ping command not found; falling back to native ICMP for %s.",
                resolved_ip,
            )
        except Exception:
            logger.exception("Subprocess ping failed for %s.", resolved_ip)
            return False, None

    try:
        return _native_ping_host(resolved_ip, timeout)
    except PermissionError:
        logger.warning(
            "Native ICMP ping requires elevated privileges for %s.",
            resolved_ip,
        )
    except Exception:
        logger.exception("Native ICMP ping failed for %s.", resolved_ip)

    try:
        return _ping_host_subprocess(resolved_ip, timeout)
    except Exception:
        logger.exception("Subprocess ping fallback failed for %s.", resolved_ip)
        return False, None

def get_ping_status_max_age_seconds(config=None) -> float:
    cfg = config or (current_app.config if has_app_context() else {})
    ping_meta_max_age = cfg.get("PING_STATUS_MAX_AGE_SECONDS")
    if isinstance(ping_meta_max_age, (int, float)) and ping_meta_max_age > 0:
        return float(ping_meta_max_age)
    ping_interval = max(
        2,
        int(cfg.get("PING_POLL_INTERVAL_SECONDS", 3) or 3),
    )
    return float(max(10, ping_interval * 3))


def get_ping_failure_offline_threshold(config=None) -> int:
    cfg = config or (current_app.config if has_app_context() else {})
    return max(1, int(cfg.get("PING_FAILURES_OFFLINE_THRESHOLD", 3) or 3))


def build_device_ping_snapshot(
    device,
    *,
    max_age_seconds: float | None = None,
    offline_after_failures: int | None = None,
    now: datetime | None = None,
) -> PingStateSnapshot:
    now_utc = now or datetime.utcnow()
    last_result_at = getattr(device, "last_ping_result_at", None) or getattr(
        device,
        "last_ping_poll_at",
        None,
    )
    max_age = (
        float(max_age_seconds)
        if isinstance(max_age_seconds, (int, float)) and max_age_seconds > 0
        else get_ping_status_max_age_seconds()
    )
    failure_threshold = (
        max(1, int(offline_after_failures))
        if isinstance(offline_after_failures, int)
        else get_ping_failure_offline_threshold()
    )
    is_recent = False
    if last_result_at is not None:
        is_recent = (now_utc - last_result_at).total_seconds() <= max_age
    success = getattr(device, "last_ping_success", None)
    if success is not None:
        success = bool(success)
    if not is_recent:
        success = None
    latency_ms = getattr(device, "last_ping_latency_ms", None)
    if not is_recent or not isinstance(latency_ms, (int, float)) or success is not True:
        latency_ms = None
    else:
        latency_ms = float(latency_ms)
    consecutive_failures = max(
        0,
        int(getattr(device, "consecutive_ping_failures", 0) or 0),
    )
    online: bool | None = None
    if success is True:
        online = True
    elif success is False and consecutive_failures >= failure_threshold:
        online = False
    return PingStateSnapshot(
        success=success,
        latency_ms=latency_ms,
        consecutive_failures=consecutive_failures,
        last_result_at=last_result_at,
        is_recent=is_recent,
        online=online,
    )


def _update_device_ping_state(
    device,
    poll_data: "PollData",
    *,
    recorded_at: datetime,
) -> PingStateSnapshot:
    ping_success = poll_data.ping_success
    device.last_ping_result_at = recorded_at
    if ping_success is True:
        device.last_ping_success = True
        device.last_ping_latency_ms = (
            float(poll_data.ping_latency_ms)
            if isinstance(poll_data.ping_latency_ms, (int, float))
            else None
        )
        device.consecutive_ping_failures = 0
    elif ping_success is False:
        device.last_ping_success = False
        device.last_ping_latency_ms = None
        device.consecutive_ping_failures = max(
            0,
            int(getattr(device, "consecutive_ping_failures", 0) or 0),
        ) + 1
    else:
        device.last_ping_success = None
        device.last_ping_latency_ms = None
    return build_device_ping_snapshot(device)


def build_poll_snapshot(device) -> DevicePollSnapshot:
    """
    Build an immutable snapshot of device poll settings and monitor configuration.

    Args:
        device: Device model instance.

    Returns:
        DevicePollSnapshot: Poll snapshot with resolved SNMP credentials/metadata.
    """
    monitors: list[MonitorSnapshot] = []
    for monitor in device.monitored_oids:
        if not monitor.enabled:
            continue
        monitors.append(
            MonitorSnapshot(
                id=monitor.id,
                oid=monitor.oid,
                label=monitor.label,
                data_type=monitor.data_type,
                metric=monitor.metric,
                unit=monitor.unit,
            )
        )

    community = None
    community_error = None
    v3_user = device.snmp_v3_user
    v3_auth_key = None
    v3_priv_key = None
    v3_auth_protocol = device.snmp_v3_auth_protocol
    v3_priv_protocol = device.snmp_v3_priv_protocol
    if device.snmp_secret_id or device.snmp_community_encrypted:
        try:
            community = device.snmp_community
        except Exception as exc:
            logger.warning(
                "SNMP community decrypt failed for device %s: %s",
                device.id,
                exc,
            )
            community_error = "SNMP community decrypt failed."
    if device.snmp_v3_auth_secret_id:
        try:
            v3_auth_key = device.snmp_v3_auth_key
        except Exception as exc:
            logger.warning(
                "SNMPv3 auth key decrypt failed for device %s: %s",
                device.id,
                exc,
            )
            community_error = "SNMPv3 auth key decrypt failed."
    if device.snmp_v3_priv_secret_id:
        try:
            v3_priv_key = device.snmp_v3_priv_key
        except Exception as exc:
            logger.warning(
                "SNMPv3 priv key decrypt failed for device %s: %s",
                device.id,
                exc,
            )
            community_error = "SNMPv3 priv key decrypt failed."

    return DevicePollSnapshot(
        device_id=device.id,
        hostname=device.hostname,
        ip_address=device.ip_address,
        alive_check_method=(device.alive_check_method or "ping").lower(),
        snmp_port=device.snmp_port or 161,
        snmp_community=community,
        snmp_community_error=community_error,
        snmp_v3_user=v3_user,
        snmp_v3_auth_key=v3_auth_key,
        snmp_v3_auth_protocol=v3_auth_protocol,
        snmp_v3_priv_key=v3_priv_key,
        snmp_v3_priv_protocol=v3_priv_protocol,
        monitors=monitors,
    )


def _snapshot_log_context(snapshot: DevicePollSnapshot) -> str:
    hostname = (snapshot.hostname or "").strip() or "n/a"
    ip_address = (snapshot.ip_address or "").strip() or "n/a"
    return (
        f"device_id={snapshot.device_id} "
        f"hostname={hostname} "
        f"ip={ip_address}"
    )


def _resolve_inventory_snmp_runtime(
    *,
    snmp_timeout: int,
    snmp_retries: int,
    configured_timeout: object | None = None,
    configured_retries: object | None = None,
) -> tuple[int, int]:
    """Return bounded runtime settings for walk-heavy inventory discovery."""
    try:
        inventory_timeout = int(configured_timeout or 0)
    except (TypeError, ValueError):
        inventory_timeout = 0
    if inventory_timeout <= 0:
        inventory_timeout = max(1, min(int(snmp_timeout or 1), 10))

    try:
        inventory_retries = int(configured_retries)
    except (TypeError, ValueError):
        inventory_retries = -1
    if inventory_retries < 0:
        inventory_retries = max(0, min(int(snmp_retries or 0), 1))

    return inventory_timeout, inventory_retries


def collect_device_poll(
    snapshot: DevicePollSnapshot,
    *,
    ping_enabled: bool,
    ping_timeout: float,
    force_snmp: bool = False,
    snmp_enabled_override: bool | None = None,
    snmp_timeout: int = 1,
    snmp_retries: int = 1,
    inventory_snmp_timeout: int | None = None,
    inventory_snmp_retries: int | None = None,
    temperature_oids: list[str] | None = None,
    mib_dir=None,
    mib_modules: list[str] | None = None,
    include_inventory: bool = True,
) -> PollData:
    """
    Collect ping/SNMP data for a device snapshot and assemble poll results.

    Args:
        snapshot (DevicePollSnapshot): Immutable device poll configuration.
        ping_enabled (bool): Whether to execute ping.
        ping_timeout (float): Ping timeout in seconds.
        force_snmp (bool): Force SNMP collection regardless of alive-check method.
        snmp_enabled_override (bool | None): Explicit SNMP enable/disable override.
        snmp_timeout (int): SNMP timeout in seconds.
        snmp_retries (int): Number of SNMP retries.
        inventory_snmp_timeout (int | None): Timeout used for interface/route walks.
        inventory_snmp_retries (int | None): Retry count used for interface/route walks.
        temperature_oids (list[str] | None): Additional OIDs for temperature fallback.
        mib_dir: Optional MIB directory for SNMP operations.
        mib_modules (list[str] | None): Optional MIB module list.
        include_inventory (bool): Whether to run interface/route discovery.

    Returns:
        PollData: Consolidated poll result payload.
    """
    ping_success = None
    ping_latency_ms = None
    if ping_enabled:
        ping_success, ping_latency_ms = ping_host(
            snapshot.ip_address,
            timeout=ping_timeout,
        )

    snmp_enabled = snapshot.alive_check_method in {"snmpv2", "snmpv3"} or force_snmp
    if snmp_enabled_override is not None:
        snmp_enabled = snmp_enabled_override

    snmp_success: bool | None = None
    snmp_data: dict[str, object] = {}
    error: str | None = None
    uptime_ticks = None
    uptime_display = None
    interfaces: dict[int, InterfaceInfo] | None = None
    routes: list[RouteInfo] | None = None
    snmp_diagnostics: list[str] = []
    inventory_attempted = False
    log_context = _snapshot_log_context(snapshot)
    inventory_timeout = max(1, int(inventory_snmp_timeout or snmp_timeout or 1))
    inventory_retries = max(0, int(inventory_snmp_retries or snmp_retries or 0))

    if snmp_enabled:
        snmp_success = False
        snmp_version = (
            "v3" if snapshot.alive_check_method == "snmpv3" else "v2c"
        )
        logger.debug(
            "SNMP collection starting. %s version=%s timeout=%ss retries=%s monitors=%s",
            log_context,
            snmp_version,
            snmp_timeout,
            snmp_retries,
            len(snapshot.monitors),
        )
        if snapshot.snmp_community_error:
            error = snapshot.snmp_community_error
            snmp_diagnostics.append(error)
            logger.warning(
                "SNMP collection blocked before request. %s error=%s",
                log_context,
                error,
            )
        elif snmp_version == "v2c" and not snapshot.snmp_community:
            error = "SNMP community not configured."
            snmp_diagnostics.append(error)
            logger.warning(
                "SNMP collection blocked before request. %s error=%s",
                log_context,
                error,
            )
        elif snmp_version == "v3" and not snapshot.snmp_v3_user:
            error = "SNMPv3 user not configured."
            snmp_diagnostics.append(error)
            logger.warning(
                "SNMP collection blocked before request. %s error=%s",
                log_context,
                error,
            )
        else:
            monitors = snapshot.monitors
            oids: dict[str, str] = dict(DEFAULT_OIDS)
            monitor_key_map: dict[str, MonitorSnapshot] = {}
            for monitor in monitors:
                key = f"monitor_{monitor.id}"
                oids[key] = monitor.oid
                monitor_key_map[key] = monitor

            request_started = time.monotonic()
            snmp_success, fetched_data, error = fetch_snmp_data(
                snapshot.ip_address,
                snapshot.snmp_community,
                port=snapshot.snmp_port,
                timeout=snmp_timeout,
                retries=snmp_retries,
                oids=oids,
                mib_dir=mib_dir,
                mib_modules=mib_modules,
                include_display=True,
                snmp_version=snmp_version,
                v3_user=snapshot.snmp_v3_user,
                v3_auth_key=snapshot.snmp_v3_auth_key,
                v3_auth_protocol=snapshot.snmp_v3_auth_protocol,
                v3_priv_key=snapshot.snmp_v3_priv_key,
                v3_priv_protocol=snapshot.snmp_v3_priv_protocol,
            )
            request_duration_ms = int((time.monotonic() - request_started) * 1000)
            snmp_data = cast(dict[str, object], fetched_data)
            logger.debug(
                "SNMP request completed. %s success=%s duration_ms=%s error=%s keys=%s",
                log_context,
                snmp_success,
                request_duration_ms,
                error or "none",
                len(snmp_data),
            )
            if snmp_success:
                logger.debug(
                    "SNMP request succeeded. %s",
                    log_context,
                )
            elif error:
                logger.warning(
                    "SNMP request failed. %s error=%s",
                    log_context,
                    error,
                )

            display_map_obj = snmp_data.get("_display")
            display_count = (
                len(display_map_obj) if isinstance(display_map_obj, dict) else 0
            )
            raw_mib_errors = snmp_data.pop("_mib_errors", None)
            mib_error_count = 0
            if isinstance(raw_mib_errors, list):
                mib_error_count = len(raw_mib_errors)
                for item in raw_mib_errors:
                    text = str(item or "").strip()
                    if not text:
                        continue
                    message = f"MIB decode: {text}"
                    if message not in snmp_diagnostics:
                        snmp_diagnostics.append(message)
            logger.debug(
                "SNMP MIB parsing completed. %s display_values=%s mib_errors=%s",
                log_context,
                display_count,
                mib_error_count,
            )
            if error:
                snmp_diagnostics.append(error)

            if snmp_success:
                vendor = resolve_vendor(_to_optional_str(snmp_data.get("sysObjectID")))
                if vendor:
                    snmp_data["manufacturer"] = vendor
                uptime_ticks, uptime_display = _format_uptime_ticks(
                    _to_optional_str(snmp_data.get("sysUpTime"))
                )
                if uptime_ticks is not None:
                    snmp_data["sysUpTime_ticks"] = uptime_ticks
                if uptime_display:
                    snmp_data["sysUpTime_display"] = uptime_display
                    if isinstance(display_map_obj, dict):
                        display_map = cast(dict[str, object], display_map_obj)
                        display_map.setdefault("sysUpTime", uptime_display)

            monitored_values: dict[str, dict[str, object | None]] = {}
            display_map: dict[str, str] = (
                cast(dict[str, str], display_map_obj)
                if isinstance(display_map_obj, dict)
                else {}
            )
            for key, monitor in monitor_key_map.items():
                raw_value = snmp_data.pop(key, None)
                if raw_value is None:
                    continue
                parsed_value = _coerce_snmp_value(raw_value, monitor.data_type)
                monitored_values[str(monitor.id)] = {
                    "oid": monitor.oid,
                    "label": monitor.label,
                    "metric": monitor.metric,
                    "unit": monitor.unit,
                    "value": parsed_value,
                    "raw": raw_value,
                    "display": display_map.get(key),
                }
                if monitor.metric == "temperature" and isinstance(
                    parsed_value, (int, float)
                ):
                    snmp_data["temperature_c"] = float(parsed_value)

            if monitored_values:
                snmp_data["monitored"] = monitored_values
            logger.debug(
                "SNMP monitor parsing completed. %s monitor_values=%s",
                log_context,
                len(monitored_values),
            )

            if "temperature_c" not in snmp_data:
                for oid in temperature_oids or []:
                    temp_success, temp_data, _temp_error = fetch_snmp_data(
                        snapshot.ip_address,
                        snapshot.snmp_community,
                        port=snapshot.snmp_port,
                        timeout=snmp_timeout,
                        retries=snmp_retries,
                        oids={"temperature": oid},
                        snmp_version=snmp_version,
                        v3_user=snapshot.snmp_v3_user,
                        v3_auth_key=snapshot.snmp_v3_auth_key,
                        v3_auth_protocol=snapshot.snmp_v3_auth_protocol,
                        v3_priv_key=snapshot.snmp_v3_priv_key,
                        v3_priv_protocol=snapshot.snmp_v3_priv_protocol,
                    )
                    if temp_success and temp_data.get("temperature"):
                        snmp_data["temperature_raw"] = temp_data["temperature"]
                        parsed = _parse_temperature(temp_data["temperature"])
                        if parsed is not None:
                            snmp_data["temperature_c"] = parsed
                        break

            if snmp_success and include_inventory:
                inventory_attempted = True
                interface_ok, interface_map, _addr_map, _neighbor_map, _inv_error = (
                    discover_interfaces(
                        snapshot.ip_address,
                        snapshot.snmp_community,
                        port=snapshot.snmp_port,
                        timeout=inventory_timeout,
                        retries=inventory_retries,
                        mib_dir=mib_dir,
                        snmp_version=snmp_version,
                        v3_user=snapshot.snmp_v3_user,
                        v3_auth_key=snapshot.snmp_v3_auth_key,
                        v3_auth_protocol=snapshot.snmp_v3_auth_protocol,
                        v3_priv_key=snapshot.snmp_v3_priv_key,
                        v3_priv_protocol=snapshot.snmp_v3_priv_protocol,
                    )
                )
                if interface_ok:
                    interfaces = interface_map
                    logger.debug(
                        "SNMP interface discovery completed. %s interfaces=%s",
                        log_context,
                        len(interface_map),
                    )
                elif _inv_error:
                    snmp_diagnostics.append(f"Interface discovery failed: {_inv_error}")
                    logger.warning(
                        "Interface discovery failed. %s error=%s",
                        log_context,
                        _inv_error,
                    )

                routes_ok, routes_data, route_error = discover_routes(
                    snapshot.ip_address,
                    snapshot.snmp_community,
                    port=snapshot.snmp_port,
                    timeout=inventory_timeout,
                    retries=inventory_retries,
                    mib_dir=mib_dir,
                    snmp_version=snmp_version,
                    v3_user=snapshot.snmp_v3_user,
                    v3_auth_key=snapshot.snmp_v3_auth_key,
                    v3_auth_protocol=snapshot.snmp_v3_auth_protocol,
                    v3_priv_key=snapshot.snmp_v3_priv_key,
                    v3_priv_protocol=snapshot.snmp_v3_priv_protocol,
                )
                if routes_ok:
                    routes = routes_data
                    default_gateway = pick_default_gateway(routes_data)
                    if default_gateway:
                        snmp_data["default_gateway"] = default_gateway
                    logger.debug(
                        "SNMP route discovery completed. %s routes=%s",
                        log_context,
                        len(routes_data),
                    )
                elif route_error:
                    snmp_diagnostics.append(f"Route discovery failed: {route_error}")
                    logger.warning(
                        "Route discovery failed. %s error=%s",
                        log_context,
                        route_error,
                    )
        logger.debug(
            "SNMP collection finished. %s success=%s diagnostics=%s",
            log_context,
            snmp_success,
            len(snmp_diagnostics),
        )

    return PollData(
        ping_success=ping_success,
        ping_latency_ms=ping_latency_ms,
        snmp_success=snmp_success,
        error=error,
        snmp_data=snmp_data,
        interfaces=interfaces,
        routes=routes,
        uptime_ticks=uptime_ticks,
        uptime_display=uptime_display,
        snmp_enabled=snmp_enabled,
        snmp_diagnostics=snmp_diagnostics,
        inventory_attempted=inventory_attempted,
    )


def collect_device_inventory(
    snapshot: DevicePollSnapshot,
    *,
    snmp_timeout: int,
    snmp_retries: int,
    mib_dir=None,
    mib_modules: list[str] | None = None,
) -> InventoryData:
    log_context = _snapshot_log_context(snapshot)
    diagnostics: list[str] = []
    default_gateway: str | None = None
    interfaces: dict[int, InterfaceInfo] | None = None
    routes: list[RouteInfo] | None = None

    snmp_enabled = snapshot.alive_check_method in {"snmpv2", "snmpv3"}
    if not snmp_enabled:
        return InventoryData(
            success=False,
            error="Inventory discovery requires an SNMP monitoring method.",
            interfaces=None,
            routes=None,
            default_gateway=None,
            diagnostics=["Inventory discovery skipped because SNMP is disabled."],
        )

    snmp_version = "v3" if snapshot.alive_check_method == "snmpv3" else "v2c"
    if snapshot.snmp_community_error:
        return InventoryData(
            success=False,
            error=snapshot.snmp_community_error,
            interfaces=None,
            routes=None,
            default_gateway=None,
            diagnostics=[snapshot.snmp_community_error],
        )
    if snmp_version == "v2c" and not snapshot.snmp_community:
        return InventoryData(
            success=False,
            error="SNMP community not configured.",
            interfaces=None,
            routes=None,
            default_gateway=None,
            diagnostics=["SNMP community not configured."],
        )
    if snmp_version == "v3" and not snapshot.snmp_v3_user:
        return InventoryData(
            success=False,
            error="SNMPv3 user not configured.",
            interfaces=None,
            routes=None,
            default_gateway=None,
            diagnostics=["SNMPv3 user not configured."],
        )

    interface_ok, interface_map, _addr_map, _neighbor_map, interface_error = (
        discover_interfaces(
            snapshot.ip_address,
            snapshot.snmp_community,
            port=snapshot.snmp_port,
            timeout=snmp_timeout,
            retries=snmp_retries,
            mib_dir=mib_dir,
            snmp_version=snmp_version,
            v3_user=snapshot.snmp_v3_user,
            v3_auth_key=snapshot.snmp_v3_auth_key,
            v3_auth_protocol=snapshot.snmp_v3_auth_protocol,
            v3_priv_key=snapshot.snmp_v3_priv_key,
            v3_priv_protocol=snapshot.snmp_v3_priv_protocol,
        )
    )
    if interface_ok:
        interfaces = interface_map
        logger.debug(
            "Inventory interface discovery completed. %s interfaces=%s",
            log_context,
            len(interface_map),
        )
    elif interface_error:
        diagnostics.append(f"Interface discovery failed: {interface_error}")
        logger.warning(
            "Inventory interface discovery failed. %s error=%s",
            log_context,
            interface_error,
        )

    routes_ok, routes_data, route_error = discover_routes(
        snapshot.ip_address,
        snapshot.snmp_community,
        port=snapshot.snmp_port,
        timeout=snmp_timeout,
        retries=snmp_retries,
        mib_dir=mib_dir,
        snmp_version=snmp_version,
        v3_user=snapshot.snmp_v3_user,
        v3_auth_key=snapshot.snmp_v3_auth_key,
        v3_auth_protocol=snapshot.snmp_v3_auth_protocol,
        v3_priv_key=snapshot.snmp_v3_priv_key,
        v3_priv_protocol=snapshot.snmp_v3_priv_protocol,
    )
    if routes_ok:
        routes = routes_data
        default_gateway = pick_default_gateway(routes_data)
        logger.debug(
            "Inventory route discovery completed. %s routes=%s",
            log_context,
            len(routes_data),
        )
    elif route_error:
        diagnostics.append(f"Route discovery failed: {route_error}")
        logger.warning(
            "Inventory route discovery failed. %s error=%s",
            log_context,
            route_error,
        )

    error = interface_error or route_error
    return InventoryData(
        success=bool(interface_ok or routes_ok),
        error=error,
        interfaces=interfaces,
        routes=routes,
        default_gateway=default_gateway,
        diagnostics=diagnostics,
    )


def apply_device_poll_result(
    device,
    poll_data: PollData,
    *,
    record_snmp: bool,
    update_fields: bool,
    ping_enabled: bool,
    sample_type: str | None = None,
) -> HealthResult:
    """
    Apply collected poll data to persistence and derive the resulting health status.

    Args:
        device: Device model instance to update.
        poll_data (PollData): Collected poll payload.
        record_snmp (bool): Whether to persist a sample row for this poll.
        update_fields (bool): Whether to update device/interface/route fields.
        ping_enabled (bool): Whether ping was executed in this poll run.
        sample_type (str | None): Optional explicit sample type marker.

    Returns:
        HealthResult: Computed health result for the device.
    """
    snmp_data = poll_data.snmp_data
    snmp_success = poll_data.snmp_success

    interface_down = False
    current_status = (device.status or "Unknown").strip() or "Unknown"
    snmp_managed_device = (device.alive_check_method or "ping").lower() in {
        "snmpv2",
        "snmpv3",
    }
    if snmp_managed_device:
        interface_down = _has_down_interfaces_from_db(device.id)

    recorded_at = datetime.utcnow()
    if ping_enabled:
        ping_state = _update_device_ping_state(
            device,
            poll_data,
            recorded_at=recorded_at,
        )
    else:
        ping_state = build_device_ping_snapshot(
            device,
            max_age_seconds=get_ping_status_max_age_seconds(),
        )
    status_ping_success = ping_state.success
    status_ping_latency_ms = ping_state.latency_ms

    latency_threshold = current_app.config.get("LATENCY_HIGH_THRESHOLD_MS", 0)
    high_latency = (
        status_ping_success
        and isinstance(status_ping_latency_ms, (int, float))
        and isinstance(latency_threshold, (int, float))
        and latency_threshold > 0
        and status_ping_latency_ms > latency_threshold
    )

    if snmp_success and update_fields:
        _apply_snmp_fields(device, snmp_data)
        apply_profile_monitors(device.id, _to_optional_str(snmp_data.get("sysObjectID")))
        if poll_data.uptime_ticks is not None:
            device.system_uptime_ticks = poll_data.uptime_ticks
        if poll_data.uptime_display:
            device.system_uptime_display = poll_data.uptime_display

    if snmp_success and poll_data.interfaces is not None:
        _apply_interface_inventory(device.id, poll_data.interfaces)
        if snmp_managed_device:
            interface_down = _has_down_interfaces_from_db(device.id)
    if snmp_success and poll_data.routes is not None:
        _apply_routes(device.id, poll_data.routes)

    if record_snmp and ping_enabled:
        ping_sample = DevicePingSample(
            device_id=device.id,
            collected_at=recorded_at,
            success=bool(poll_data.ping_success),
            latency_ms=(
                float(poll_data.ping_latency_ms)
                if isinstance(poll_data.ping_latency_ms, (int, float))
                else None
            ),
            error=(poll_data.error if poll_data.snmp_enabled is False else None),
        )
        db.session.add(ping_sample)

    if record_snmp and poll_data.snmp_enabled:
        meta: dict[str, object] = {"snmp_enabled": poll_data.snmp_enabled}
        if sample_type:
            meta["sample_type"] = sample_type
        if poll_data.snmp_diagnostics:
            meta["snmp_diagnostics"] = poll_data.snmp_diagnostics

        data_payload = snmp_data if snmp_success else {}
        if data_payload:
            data_payload = {**data_payload, "_meta": meta}
        else:
            data_payload = {"_meta": meta}
        sample_success = bool(snmp_success)
        sample = DeviceSnmpSample(
            device_id=device.id,
            collected_at=recorded_at,
            success=sample_success,
            data=data_payload,
            error=poll_data.error,
        )
        db.session.add(sample)

    if current_status == "Maintenance":
        status = "Maintenance"
    elif poll_data.snmp_enabled:
        if snmp_success:
            status = "Warning" if ping_state.online is False else "Online"
        elif status_ping_success:
            status = "Warning"
        elif ping_state.online is False:
            status = "Offline"
        elif ping_state.consecutive_failures > 0:
            status = "Warning"
        else:
            status = "Unknown"
    else:
        if status_ping_success:
            status = "Online"
        elif ping_state.online is False:
            status = "Offline"
        elif ping_state.consecutive_failures > 0:
            status = "Warning"
        else:
            status = "Unknown"
    if status == "Online" and (high_latency or interface_down):
        status = "Warning"

    return HealthResult(
        status=status,
        ping_success=poll_data.ping_success,
        ping_latency_ms=poll_data.ping_latency_ms,
        snmp_success=snmp_success,
        error=poll_data.error,
        snmp_data=snmp_data,
    )


def apply_device_inventory_result(
    device,
    inventory_data: InventoryData,
    *,
    mark_interfaces_unknown_on_failure: bool = True,
) -> None:
    if inventory_data.interfaces is not None:
        _apply_interface_inventory(device.id, inventory_data.interfaces)
    elif mark_interfaces_unknown_on_failure and bool(inventory_data.success):
        mark_interfaces_unknown(device.id)

    if inventory_data.routes is not None:
        _apply_routes(device.id, inventory_data.routes)

    if inventory_data.default_gateway:
        device.management_default_gateway = inventory_data.default_gateway


def collect_snmp_walk_data(
    snapshot: DevicePollSnapshot,
    roots: list[str],
    *,
    snmp_timeout: int,
    snmp_retries: int,
    max_oids: int | None,
    mib_dir,
    mib_modules: list[str] | None,
    resolve_mib: bool,
) -> WalkData:
    """
    Execute an SNMP walk for configured root OIDs and collect walk metadata.

    Args:
        snapshot (DevicePollSnapshot): Immutable device poll configuration.
        roots (list[str]): Root OIDs to walk.
        snmp_timeout (int): SNMP timeout in seconds.
        snmp_retries (int): Number of SNMP retries.
        max_oids (int | None): Optional limit on returned OIDs.
        mib_dir: Optional MIB directory for lookups.
        mib_modules (list[str] | None): Optional MIB modules for lookup.
        resolve_mib (bool): Whether to resolve OID/value display names.

    Returns:
        WalkData: SNMP walk result payload and metadata.
    """
    roots = [root.strip() for root in roots if root and root.strip()]
    if snapshot.snmp_community_error:
        return WalkData(
            success=False,
            data={},
            mib_data={},
            error=snapshot.snmp_community_error,
            duration_ms=0,
            root_oids=roots,
            oid_count=0,
            sysobjectid=None,
        )
    if snapshot.alive_check_method == "snmpv3" and not snapshot.snmp_v3_user:
        return WalkData(
            success=False,
            data={},
            mib_data={},
            error="SNMPv3 user not configured.",
            duration_ms=0,
            root_oids=roots,
            oid_count=0,
            sysobjectid=None,
        )
    if snapshot.alive_check_method != "snmpv3" and not snapshot.snmp_community:
        return WalkData(
            success=False,
            data={},
            mib_data={},
            error="SNMP community not configured.",
            duration_ms=0,
            root_oids=roots,
            oid_count=0,
            sysobjectid=None,
        )
    if not roots:
        return WalkData(
            success=False,
            data={},
            mib_data={},
            error="SNMP walk roots not configured.",
            duration_ms=0,
            root_oids=roots,
            oid_count=0,
            sysobjectid=None,
        )

    start = time.monotonic()
    success, data, error, display_data = walk_snmp_data(
        snapshot.ip_address,
        snapshot.snmp_community,
        roots=roots,
        port=snapshot.snmp_port,
        timeout=snmp_timeout,
        retries=snmp_retries,
        max_oids=max_oids,
        mib_dir=mib_dir,
        mib_modules=mib_modules,
        include_display=resolve_mib,
        snmp_version=(
            "v3" if snapshot.alive_check_method == "snmpv3" else "v2c"
        ),
        v3_user=snapshot.snmp_v3_user,
        v3_auth_key=snapshot.snmp_v3_auth_key,
        v3_auth_protocol=snapshot.snmp_v3_auth_protocol,
        v3_priv_key=snapshot.snmp_v3_priv_key,
        v3_priv_protocol=snapshot.snmp_v3_priv_protocol,
    )
    mib_data: dict[str, object] = {}
    if success and resolve_mib:
        names = resolve_oid_names(list(data.keys()), mib_dir, mib_modules)
        if names:
            mib_data["names"] = names
        if display_data:
            mib_data["values"] = display_data
    duration_ms = int((time.monotonic() - start) * 1000)
    sysobjectid = find_sysobjectid(data) if success else None
    return WalkData(
        success=success,
        data=data,
        mib_data=mib_data or {},
        error=error,
        duration_ms=duration_ms,
        root_oids=roots,
        oid_count=len(data),
        sysobjectid=sysobjectid,
    )


def apply_snmp_walk_data(
    device,
    walk_data: WalkData,
) -> tuple[bool, DeviceSnmpWalk | None, str | None]:
    """
    Persist SNMP walk data and trigger profile/temperature discovery on success.

    Args:
        device: Device model instance.
        walk_data (WalkData): Collected SNMP walk payload.

    Returns:
        tuple[bool, DeviceSnmpWalk | None, str | None]: Success flag, persisted walk
        row, and error message.
    """
    walk = DeviceSnmpWalk(
        device_id=device.id,
        collected_at=datetime.utcnow(),
        root_oids=",".join(walk_data.root_oids) if walk_data.root_oids else None,
        data=walk_data.data,
        mib_data=walk_data.mib_data or {},
        oid_count=walk_data.oid_count,
        duration_ms=walk_data.duration_ms,
        error=walk_data.error,
    )
    db.session.add(walk)

    if walk_data.success:
        apply_profile_monitors(device.id, walk_data.sysobjectid)
        apply_temperature_discovery(device.id, walk_data.data)

    return walk_data.success, walk, walk_data.error


def run_snmp_walk(device, roots: list[str] | None = None) -> tuple[bool, DeviceSnmpWalk | None, str | None]:
    """
    Run an SNMP walk for a device using application configuration defaults.

    Args:
        device: Device model instance.
        roots (list[str] | None): Optional root OIDs override.

    Returns:
        tuple[bool, DeviceSnmpWalk | None, str | None]: Success flag, persisted walk
        row, and error message.
    """
    roots = roots or current_app.config.get("SNMP_WALK_ROOT_OIDS", [])
    snapshot = build_poll_snapshot(device)
    timeout = int(current_app.config.get("SNMP_TIMEOUT_SECONDS", 1))
    retries = int(current_app.config.get("SNMP_RETRIES", 1))
    max_oids = int(current_app.config.get("SNMP_WALK_MAX_OIDS", 0)) or None
    mib_dir = current_app.config.get("SNMP_MIB_DIR")
    mib_modules = current_app.config.get("SNMP_MIB_MODULES")
    resolve_mib = current_app.config.get("SNMP_MIB_RESOLUTION_ENABLED", True)

    walk_data = collect_snmp_walk_data(
        snapshot,
        roots,
        snmp_timeout=timeout,
        snmp_retries=retries,
        max_oids=max_oids,
        mib_dir=mib_dir,
        mib_modules=mib_modules,
        resolve_mib=resolve_mib,
    )
    return apply_snmp_walk_data(device, walk_data)


def check_device_health(
    device,
    record_snmp: bool = False,
    update_fields: bool = True,
    force_snmp: bool = False,
    snmp_enabled_override: bool | None = None,
    ping_enabled: bool = True,
    sample_type: str | None = None,
) -> HealthResult:
    """
    Perform a full health check for a device and return normalized health output.

    Args:
        device: Device model instance.
        record_snmp (bool): Whether to persist a sample row.
        update_fields (bool): Whether to update discovered device fields.
        force_snmp (bool): Force SNMP collection.
        snmp_enabled_override (bool | None): Explicit SNMP enable/disable override.
        ping_enabled (bool): Whether to run ping checks.
        sample_type (str | None): Optional explicit sample type marker.

    Returns:
        HealthResult: Computed health status and telemetry.
    """
    ping_timeout = current_app.config.get("PING_TIMEOUT_SECONDS", 1)
    try:
        ping_timeout = float(ping_timeout)
    except (TypeError, ValueError):
        ping_timeout = 1.0
    if ping_timeout <= 0:
        ping_timeout = 1.0

    snmp_timeout = int(current_app.config.get("SNMP_TIMEOUT_SECONDS", 1))
    snmp_retries = int(current_app.config.get("SNMP_RETRIES", 1))
    inventory_snmp_timeout, inventory_snmp_retries = _resolve_inventory_snmp_runtime(
        snmp_timeout=snmp_timeout,
        snmp_retries=snmp_retries,
        configured_timeout=current_app.config.get("SNMP_INVENTORY_TIMEOUT_SECONDS", 0),
        configured_retries=current_app.config.get("SNMP_INVENTORY_RETRIES", -1),
    )
    temperature_oids = current_app.config.get("SNMP_TEMPERATURE_OIDS", [])
    mib_dir = current_app.config.get("SNMP_MIB_DIR")
    mib_modules = current_app.config.get("SNMP_MIB_MODULES")

    snapshot = build_poll_snapshot(device)
    poll_data = collect_device_poll(
        snapshot,
        ping_enabled=ping_enabled,
        ping_timeout=ping_timeout,
        force_snmp=force_snmp,
        snmp_enabled_override=snmp_enabled_override,
        snmp_timeout=snmp_timeout,
        snmp_retries=snmp_retries,
        inventory_snmp_timeout=inventory_snmp_timeout,
        inventory_snmp_retries=inventory_snmp_retries,
        temperature_oids=temperature_oids,
        mib_dir=mib_dir,
        mib_modules=mib_modules,
    )

    return apply_device_poll_result(
        device,
        poll_data,
        record_snmp=record_snmp,
        update_fields=update_fields,
        ping_enabled=ping_enabled,
        sample_type=sample_type,
    )


def check_device_ping(device, record_sample: bool = False) -> HealthResult:
    """
    Run a ping-only health check wrapper.

    Args:
        device: Device model instance.
        record_sample (bool): Whether to persist a sample row.

    Returns:
        HealthResult: Health result for the ping-only check.
    """
    return check_device_health(
        device,
        record_snmp=record_sample,
        update_fields=False,
        force_snmp=False,
        snmp_enabled_override=False,
        ping_enabled=True,
        sample_type="ping",
    )


def check_device_snmp(
    device,
    record_sample: bool = False,
    update_fields: bool = True,
    force_snmp: bool = False,
) -> HealthResult:
    """
    Run an SNMP-only health check wrapper.

    Args:
        device: Device model instance.
        record_sample (bool): Whether to persist a sample row.
        update_fields (bool): Whether to apply discovered field updates.
        force_snmp (bool): Force SNMP collection for the check.

    Returns:
        HealthResult: Health result for the SNMP-only check.
    """
    return check_device_health(
        device,
        record_snmp=record_sample,
        update_fields=update_fields,
        force_snmp=force_snmp,
        ping_enabled=False,
        sample_type="snmp",
    )
