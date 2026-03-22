from datetime import datetime, timedelta, timezone
import ipaddress
import re
from typing import cast

from flask import (
    current_app,
    flash,
    jsonify,
    redirect,
    render_template,
    request,
    url_for,
)
from flask.typing import ResponseReturnValue
from flask_login import current_user
from sqlalchemy import and_, case, func
from sqlalchemy.exc import IntegrityError, OperationalError
from werkzeug.datastructures import MultiDict

from yaar.access_control import require_admin
from yaar.change_log import record_device_change
from yaar.device_types import DEVICE_TYPE_OTHER, normalize_device_type
from yaar.extensions import db
from yaar.forms import DeviceForm
from yaar.health_checks import (
    build_device_ping_snapshot,
    get_ping_failure_offline_threshold,
    get_ping_status_max_age_seconds,
    run_snmp_walk,
)
from yaar.ipam_service import release_device_ip, sync_device_ip_assignment
from yaar.models import (
    Device,
    DeviceChange,
    DeviceConfigBackup,
    DeviceInterface,
    DeviceInterfaceAddress,
    DeviceInterfaceNeighbor,
    DeviceInterfaceSample,
    DeviceMonitoredOid,
    DeviceOidAlias,
    DevicePingSample,
    DeviceSnmpSample,
    DeviceSnmpWalk,
    DeviceRoute,
    ScriptExecution,
    Site,
    SiteElement,
)
from yaar.routes import bp
from yaar.security import FERNET_AVAILABLE
from yaar.snmp_client import (
    DEFAULT_OIDS,
    check_snmp_availability,
    decode_cdp_capabilities,
    fetch_snmp_data,
)
from yaar.snmp_discovery import resolve_vendor
from yaar.snmp_inventory import discover_routes, pick_default_gateway
from yaar.snmp_scraper import (
    acquire_device_task_lock,
    commit_with_retry,
    db_write_lock,
    enqueue_poll_job,
    release_device_task_lock,
)
from yaar.socketio_events import emit_device_update


def _sync_ipam_assignment(ip_address: str | None, hostname: str | None) -> None:
    try:
        sync_device_ip_assignment(ip_address, hostname)
        db.session.commit()
    except Exception as exc:
        db.session.rollback()
        current_app.logger.warning(
            "IPAM sync failed for %s: %s",
            ip_address,
            exc,
        )


def _release_ipam_assignment(ip_address: str | None) -> None:
    try:
        release_device_ip(ip_address)
        db.session.commit()
    except Exception as exc:
        db.session.rollback()
        current_app.logger.warning(
            "IPAM release failed for %s: %s",
            ip_address,
            exc,
        )


def _build_site_choices():
    sites = Site.query.order_by(Site.name).all()
    choices = [(0, "No site")]
    choices.extend((site.id, site.name) for site in sites)
    return choices


def _populate_device_form(form: DeviceForm, device: Device | None = None) -> None:
    form.site_id.choices = _build_site_choices()
    if device is None:
        form.has_snmp_community = False
        form.has_ssh_password = False
        if not form.is_submitted():
            form.device_type.data = DEVICE_TYPE_OTHER
            form.alive_check_method.data = "ping"
            form.poller_group.data = "default"
            form.snmp_port.data = 161
            form.device_criticality.data = 3
            form.script_execution_enabled.data = False
        return
    form.has_snmp_community = bool(
        device.snmp_secret_id or device.snmp_community_encrypted
    )
    form.has_snmp_v3_auth = bool(device.snmp_v3_auth_secret_id)
    form.has_snmp_v3_priv = bool(device.snmp_v3_priv_secret_id)
    form.has_ssh_password = bool(device.ssh_password_secret_id)
    if form.is_submitted():
        return
    form.hostname.data = device.hostname
    form.ip_address.data = device.ip_address
    form.device_type.data = device.normalized_device_type
    form.ipv6_address.data = device.ipv6_address or ""
    form.serial_number.data = device.serial_number or ""
    form.firmware_version.data = device.firmware_version or ""
    form.management_vlan.data = device.management_vlan or ""
    form.managagement_subnet.data = device.managagement_subnet or ""
    form.management_default_gateway.data = device.management_default_gateway or ""
    form.management_ipv6_address.data = device.management_ipv6_address or ""
    form.management_ipv6_prefixlen.data = device.management_ipv6_prefixlen
    form.management_ipv6_gateway.data = device.management_ipv6_gateway or ""
    form.model.data = device.model or ""
    form.manufacturer.data = device.manufacturer or ""
    form.status.data = device.status or "Unknown"
    form.site_id.data = device.site_id or 0
    form.device_criticality.data = max(1, min(5, int(device.criticality or 3)))
    form.alive_check_method.data = device.alive_check_method or "ping"
    form.poller_group.data = (device.poller_group or "default").strip() or "default"
    form.snmp_port.data = device.snmp_port or 161
    form.snmp_v3_user.data = device.snmp_v3_user or ""
    form.snmp_v3_auth_protocol.data = device.snmp_v3_auth_protocol or "none"
    form.snmp_v3_priv_protocol.data = device.snmp_v3_priv_protocol or "none"
    form.script_execution_enabled.data = bool(device.script_execution_enabled)
    form.ssh_username.data = device.ssh_username or ""


def _apply_device_form(device: Device, form: DeviceForm) -> None:
    old_values = {}
    if device.id:
        tracked_fields = [
            "hostname",
            "ip_address",
            "device_type",
            "ipv6_address",
            "serial_number",
            "firmware_version",
            "management_vlan",
            "managagement_subnet",
            "management_default_gateway",
            "management_ipv6_address",
            "management_ipv6_prefixlen",
            "management_ipv6_gateway",
            "model",
            "manufacturer",
            "status",
            "criticality",
            "alive_check_method",
            "poller_group",
            "snmp_port",
            "script_execution_enabled",
            "ssh_username",
        ]
        old_values = {field: getattr(device, field) for field in tracked_fields}

    device.hostname = form.hostname.data.strip()
    device.ip_address = form.ip_address.data.strip()
    device.device_type = normalize_device_type(form.device_type.data)
    device.ipv6_address = (form.ipv6_address.data or "").strip() or None
    device.serial_number = (form.serial_number.data or "").strip() or None
    device.firmware_version = (form.firmware_version.data or "").strip() or None
    device.management_vlan = (form.management_vlan.data or "").strip() or None
    device.managament_ip = device.ip_address
    device.managagement_subnet = (
        (form.managagement_subnet.data or "").strip() or None
    )
    device.management_default_gateway = (
        (form.management_default_gateway.data or "").strip() or None
    )
    device.management_ipv6_address = (
        (form.management_ipv6_address.data or "").strip() or None
    )
    device.management_ipv6_prefixlen = form.management_ipv6_prefixlen.data
    device.management_ipv6_gateway = (
        (form.management_ipv6_gateway.data or "").strip() or None
    )
    device.model = (form.model.data or "").strip() or None
    device.manufacturer = (form.manufacturer.data or "").strip() or None
    device.status = form.status.data or "Unknown"
    raw_criticality = form.device_criticality.data
    try:
        parsed_criticality = int(raw_criticality)
    except (TypeError, ValueError):
        parsed_criticality = 3
    device.criticality = max(1, min(5, parsed_criticality))
    device.site_id = form.site_id.data or None
    device.alive_check_method = form.alive_check_method.data or "ping"
    device.poller_group = ((form.poller_group.data or "").strip() or "default")
    device.snmp_port = form.snmp_port.data or 161
    if form.snmp_community.data:
        device.snmp_community = form.snmp_community.data.strip()
    device.snmp_v3_user = (form.snmp_v3_user.data or "").strip() or None
    device.snmp_v3_auth_protocol = (
        (form.snmp_v3_auth_protocol.data or "").strip().lower() or None
    )
    device.snmp_v3_priv_protocol = (
        (form.snmp_v3_priv_protocol.data or "").strip().lower() or None
    )
    if form.snmp_v3_auth_key.data:
        device.snmp_v3_auth_key = form.snmp_v3_auth_key.data.strip()
    if form.snmp_v3_priv_key.data:
        device.snmp_v3_priv_key = form.snmp_v3_priv_key.data.strip()
    can_manage_scripts = False
    try:
        can_manage_scripts = bool(
            current_user.is_authenticated
            and bool(getattr(current_user, "is_admin", False))
        )
    except Exception:
        can_manage_scripts = False
    if can_manage_scripts:
        device.script_execution_enabled = bool(form.script_execution_enabled.data)
    device.ssh_username = (form.ssh_username.data or "").strip() or None
    if form.ssh_password.data:
        device.ssh_password = form.ssh_password.data.strip()
    device.last_updated = datetime.utcnow()

    if old_values:
        for field, old_value in old_values.items():
            new_value = getattr(device, field)
            if old_value != new_value:
                record_device_change(
                    device.id,
                    field,
                    old_value,
                    new_value,
                    "manual",
                )


def _find_device_conflicts(device: Device) -> list[tuple[str, str]]:
    errors: list[tuple[str, str]] = []
    query = Device.query
    if device.id:
        query = query.filter(Device.id != device.id)

    if device.hostname:
        existing = query.filter(Device.hostname == device.hostname).first()
        if existing:
            errors.append(
                ("hostname", f"Hostname already in use by {existing.ip_address}.")
            )
    if device.ip_address:
        existing = query.filter(Device.ip_address == device.ip_address).first()
        if existing:
            errors.append(
                ("ip_address", f"IP address already in use by {existing.hostname}.")
            )
    if device.serial_number:
        existing = query.filter(Device.serial_number == device.serial_number).first()
        if existing:
            errors.append(
                (
                    "serial_number",
                    f"Serial number already in use by {existing.hostname}.",
                )
            )
    return errors


def _device_form_payload_from_device(device: Device) -> dict[str, str]:
    return {
        "hostname": device.hostname or "",
        "ip_address": device.ip_address or "",
        "device_type": device.normalized_device_type or DEVICE_TYPE_OTHER,
        "ipv6_address": device.ipv6_address or "",
        "serial_number": device.serial_number or "",
        "firmware_version": device.firmware_version or "",
        "management_vlan": device.management_vlan or "",
        "managagement_subnet": device.managagement_subnet or "",
        "management_default_gateway": device.management_default_gateway or "",
        "management_ipv6_address": device.management_ipv6_address or "",
        "management_ipv6_prefixlen": (
            str(device.management_ipv6_prefixlen)
            if device.management_ipv6_prefixlen is not None
            else ""
        ),
        "management_ipv6_gateway": device.management_ipv6_gateway or "",
        "model": device.model or "",
        "manufacturer": device.manufacturer or "",
        "status": device.status or "Unknown",
        "device_criticality": str(max(1, min(5, int(device.criticality or 3)))),
        "alive_check_method": device.alive_check_method or "ping",
        "poller_group": (device.poller_group or "default").strip() or "default",
        "snmp_port": str(device.snmp_port or 161),
        "snmp_community": "",
        "snmp_v3_user": device.snmp_v3_user or "",
        "snmp_v3_auth_protocol": device.snmp_v3_auth_protocol or "none",
        "snmp_v3_auth_key": "",
        "snmp_v3_priv_protocol": device.snmp_v3_priv_protocol or "none",
        "snmp_v3_priv_key": "",
        "script_execution_enabled": "y" if device.script_execution_enabled else "",
        "ssh_username": device.ssh_username or "",
        "ssh_password": "",
        "site_id": str(device.site_id or 0),
    }


def _parse_datetime(value: str | None) -> datetime | None:
    if not value:
        return None
    try:
        parsed = datetime.fromisoformat(value)
    except ValueError:
        return None
    if parsed.tzinfo is None:
        local_tz = datetime.now().astimezone().tzinfo
        parsed = parsed.replace(tzinfo=local_tz)
    return parsed.astimezone(timezone.utc).replace(tzinfo=None)


def _parse_int(value: str | None) -> int | None:
    if not value:
        return None
    try:
        return int(value)
    except ValueError:
        return None


def _format_timedelta(seconds: float) -> str:
    seconds = int(seconds)
    days, remainder = divmod(seconds, 86400)
    hours, remainder = divmod(remainder, 3600)
    minutes, seconds = divmod(remainder, 60)
    if days:
        return f"{days}d {hours:02d}:{minutes:02d}:{seconds:02d}"
    return f"{hours:02d}:{minutes:02d}:{seconds:02d}"


def _format_snmp_uptime(raw: str | None) -> str | None:
    if not raw:
        return None
    try:
        ticks = int(float(raw))
    except ValueError:
        return None
    seconds = ticks / 100.0
    return _format_timedelta(seconds)


_SNMP_FIRMWARE_RE = re.compile(
    r"(?:Version|version|ver|Ver)\s*[:]?\s*([A-Za-z0-9._-]+)"
)
_SNMP_HOSTNAME_RE = re.compile(r"^[A-Za-z0-9._-]+$")
_SNMP_TEST_OIDS = {
    "sysName": "1.3.6.1.2.1.1.5.0",
    "sysDescr": "1.3.6.1.2.1.1.1.0",
}
_SNMP_ONBOARDING_OIDS = {
    **DEFAULT_OIDS,
    "sysServices": "1.3.6.1.2.1.1.7.0",
    "ipForwarding": "1.3.6.1.2.1.4.1.0",
}
_SAFE_TEXT_RE = re.compile(DeviceForm.SAFE_TEXT_RE)


def _is_snmp_placeholder(value: str | None) -> bool:
    if not value:
        return True
    lowered = value.lower()
    return "no such" in lowered or "not supported" in lowered


def _snmp_display_value(snmp_data: dict[str, object], key: str) -> object | None:
    display = snmp_data.get("_display")
    if isinstance(display, dict) and key in display:
        return display.get(key)
    return snmp_data.get(key)


def _clean_snmp_text(value: object, limit: int) -> str | None:
    if value is None:
        return None
    text = str(value).strip()
    if not text or _is_snmp_placeholder(text):
        return None
    return text[:limit] if len(text) > limit else text


def _clean_snmp_safe_text(value: object, limit: int) -> str | None:
    text = _clean_snmp_text(value, limit)
    if not text:
        return None
    if not _SAFE_TEXT_RE.match(text):
        return None
    return text


def _clean_snmp_ipv4(value: object) -> str | None:
    text = _clean_snmp_text(value, 45)
    if not text:
        return None
    try:
        parsed = ipaddress.ip_address(text)
    except ValueError:
        return None
    if parsed.version != 4:
        return None
    return text


def _extract_firmware(sys_descr: str | None) -> str | None:
    if not sys_descr:
        return None
    match = _SNMP_FIRMWARE_RE.search(sys_descr)
    if not match:
        return None
    return match.group(1)


def _derive_snmp_fields(
    snmp_data: dict[str, object],
    ip_address: str | None = None,
) -> tuple[dict[str, str | None], list[str]]:
    warnings: list[str] = []
    sys_descr_raw = _snmp_display_value(snmp_data, "sysDescr")
    sys_descr = _clean_snmp_text(sys_descr_raw, 255)
    hostname = _clean_snmp_text(
        _snmp_display_value(snmp_data, "hostname")
        or _snmp_display_value(snmp_data, "sysName"),
        64,
    )
    if hostname and not _SNMP_HOSTNAME_RE.match(hostname):
        warnings.append("SNMP hostname format was invalid.")
        hostname = None
    if not hostname and ip_address:
        hostname = f"ip-{ip_address.replace('.', '-').replace(':', '-')}"
        warnings.append("SNMP hostname missing; using IP-based hostname.")

    serial_number = _clean_snmp_safe_text(
        _snmp_display_value(snmp_data, "serial_number")
        or _snmp_display_value(snmp_data, "serialNumber"),
        64,
    )
    manufacturer = _clean_snmp_safe_text(
        _snmp_display_value(snmp_data, "manufacturer"),
        64,
    )
    if not manufacturer:
        manufacturer = _clean_snmp_safe_text(
            _snmp_display_value(snmp_data, "sysObjectID"),
            64,
        )
    model = _clean_snmp_safe_text(_snmp_display_value(snmp_data, "model"), 64)
    if not model and sys_descr_raw:
        model = _clean_snmp_safe_text(sys_descr_raw, 64)
    firmware_version = _clean_snmp_safe_text(
        _snmp_display_value(snmp_data, "firmware_version"),
        64,
    )
    if not firmware_version and sys_descr:
        firmware_version = _extract_firmware(sys_descr)
        firmware_version = _clean_snmp_safe_text(firmware_version, 64)

    system_location = _clean_snmp_text(
        _snmp_display_value(snmp_data, "sysLocation"),
        128,
    )
    default_gateway = _clean_snmp_ipv4(snmp_data.get("default_gateway"))

    fields = {
        "hostname": hostname,
        "serial_number": serial_number,
        "manufacturer": manufacturer,
        "model": model,
        "firmware_version": firmware_version,
        "system_description": sys_descr,
        "system_location": system_location,
        "management_default_gateway": default_gateway,
    }
    return fields, warnings


def _parse_snmp_port(value: str | None) -> int:
    if not value:
        return 161
    try:
        port = int(value)
    except ValueError:
        return 161
    if port < 1 or port > 65535:
        return 161
    return port


def _queue_device_poll_job(
    device_id: int,
    task_key: str,
    task_name: str,
    *,
    priority: int = 50,
) -> bool:
    return enqueue_poll_job(
        current_app._get_current_object(),
        device_id,
        task_key,
        task_name,
        scheduled_for=datetime.utcnow(),
        priority=priority,
    )


def _queue_device_monitoring_jobs(
    device: Device,
    *,
    reason_prefix: str,
    priority: int = 50,
) -> dict[str, bool]:
    method = (device.alive_check_method or "ping").strip().lower()
    if method in {"snmpv2", "snmpv3"}:
        job_specs = (
            ("snmp", f"{reason_prefix}_snmp_poll", priority),
            ("inventory", f"{reason_prefix}_inventory_poll", max(0, priority - 5)),
        )
    else:
        job_specs = (("ping", f"{reason_prefix}_ping_poll", priority),)
    results: dict[str, bool] = {}
    for task_key, task_name, task_priority in job_specs:
        results[task_key] = _queue_device_poll_job(
            device.id,
            task_key,
            task_name,
            priority=task_priority,
        )
    return results


def _complete_pending_ipam_enrollment(device: Device) -> tuple[bool, str | None]:
    """Mark a pending IPAM device as managed once its monitoring method is valid."""
    if device.normalized_enrollment_source != "ipam" or bool(device.enrollment_completed):
        return False, None

    method = (device.alive_check_method or "ping").strip().lower()
    if method == "snmpv3":
        if not device.snmp_v3_user:
            return False, None
        task_key = "snmp"
    elif method == "snmpv2":
        if not (device.snmp_secret_id or device.snmp_community_encrypted):
            return False, None
        task_key = "snmp"
    else:
        task_key = "ping"

    device.enrollment_completed = True
    return True, task_key


def _validate_ip_address(ip_address: str) -> str | None:
    if not ip_address:
        return "IP address is required."
    try:
        ipaddress.ip_address(ip_address)
    except ValueError:
        return "Invalid IP address."
    return None


def _validate_snmpv3_credentials_for_onboarding(
    *,
    v3_user: str | None,
    v3_auth_protocol: str | None,
    v3_auth_key: str | None,
    v3_priv_protocol: str | None,
    v3_priv_key: str | None,
    operation: str,
) -> str | None:
    op = (operation or "operation").strip()
    auth_protocol = (v3_auth_protocol or "none").strip().lower() or "none"
    priv_protocol = (v3_priv_protocol or "none").strip().lower() or "none"
    user = (v3_user or "").strip()
    auth_key = (v3_auth_key or "").strip()
    priv_key = (v3_priv_key or "").strip()

    if not user:
        return f"SNMPv3 user is required for {op}."
    if auth_protocol not in {"none", "sha", "md5"}:
        return f"Unsupported SNMPv3 auth protocol for {op}."
    if priv_protocol not in {"none", "aes", "des"}:
        return f"Unsupported SNMPv3 privacy protocol for {op}."
    if auth_protocol != "none" and not auth_key:
        return "SNMPv3 auth key is required when an auth protocol is selected."
    if auth_protocol == "none" and auth_key:
        return "SNMPv3 auth key was provided but auth protocol is set to none."
    if priv_protocol != "none" and auth_protocol == "none":
        return "SNMPv3 privacy protocol requires an auth protocol."
    if priv_protocol != "none" and not priv_key:
        return "SNMPv3 privacy key is required when a privacy protocol is selected."
    if priv_protocol == "none" and priv_key:
        return "SNMPv3 privacy key was provided but privacy protocol is set to none."
    return None


def _guess_equipment_type(snmp_data: dict[str, object]) -> str | None:
    sys_descr = str(_snmp_display_value(snmp_data, "sysDescr") or "").lower()
    model = str(_snmp_display_value(snmp_data, "model") or "").lower()
    vendor = str(_snmp_display_value(snmp_data, "manufacturer") or "").lower()
    ip_forwarding = str(_snmp_display_value(snmp_data, "ipForwarding") or "").strip()
    sys_services_raw = _snmp_display_value(snmp_data, "sysServices")
    sys_services = None
    try:
        sys_services = int(float(sys_services_raw))
    except (TypeError, ValueError):
        sys_services = None

    if any(token in sys_descr for token in ("linux", "ubuntu", "debian", "centos", "red hat", "redhat", "rhel", "suse", "fedora")):
        return "Linux Server"
    if "windows" in sys_descr or "microsoft" in sys_descr:
        return "Windows Server"
    if "vmware" in sys_descr or "esxi" in sys_descr:
        return "VMware Host"
    if "firewall" in sys_descr or "firewall" in model:
        return "Firewall"
    if "access point" in sys_descr or "wireless" in sys_descr:
        return "Wireless AP"
    if "router" in sys_descr or "router" in model or "router" in vendor:
        return "Router"
    if "switch" in sys_descr or "switch" in model:
        return "Switch"

    if ip_forwarding == "1":
        return "Router"
    if sys_services is not None:
        has_l2 = bool(sys_services & 2)
        has_l3 = bool(sys_services & 4)
        has_app = bool(sys_services & 64)
        if has_l2 and not has_l3:
            return "Switch"
        if has_l3 and not has_app:
            return "Router"
        if has_l3 and has_app:
            return "Network Host"
    return None


def _fetch_onboarding_snmp_data(
    ip_address: str,
    community: str | None,
    port: int,
    *,
    snmp_version: str | None = None,
    v3_user: str | None = None,
    v3_auth_key: str | None = None,
    v3_auth_protocol: str | None = None,
    v3_priv_key: str | None = None,
    v3_priv_protocol: str | None = None,
) -> tuple[bool, dict[str, object], str | None]:
    timeout = int(current_app.config.get("SNMP_TIMEOUT_SECONDS", 1))
    retries = int(current_app.config.get("SNMP_RETRIES", 1))
    mib_dir = current_app.config.get("SNMP_MIB_DIR")
    mib_modules = current_app.config.get("SNMP_MIB_MODULES")
    success, snmp_data, error = fetch_snmp_data(
        ip_address,
        community,
        port=port,
        timeout=timeout,
        retries=retries,
        oids=_SNMP_ONBOARDING_OIDS,
        mib_dir=mib_dir,
        mib_modules=mib_modules,
        include_display=True,
        snmp_version=snmp_version,
        v3_user=v3_user,
        v3_auth_key=v3_auth_key,
        v3_auth_protocol=v3_auth_protocol,
        v3_priv_key=v3_priv_key,
        v3_priv_protocol=v3_priv_protocol,
    )
    if not success:
        return False, {}, error

    vendor = resolve_vendor(snmp_data.get("sysObjectID"))
    if vendor:
        snmp_data["manufacturer"] = vendor

    mib_dir = current_app.config.get("SNMP_MIB_DIR")
    routes_ok, routes, route_error = discover_routes(
        ip_address,
        community,
        port=port,
        timeout=timeout,
        retries=retries,
        mib_dir=mib_dir,
        snmp_version=snmp_version,
        v3_user=v3_user,
        v3_auth_key=v3_auth_key,
        v3_auth_protocol=v3_auth_protocol,
        v3_priv_key=v3_priv_key,
        v3_priv_protocol=v3_priv_protocol,
    )
    if routes_ok:
        default_gateway = pick_default_gateway(routes)
        if default_gateway:
            snmp_data["default_gateway"] = default_gateway
    elif route_error:
        current_app.logger.warning(
            "Route discovery failed during onboarding for %s: %s",
            ip_address,
            route_error,
        )

    return True, snmp_data, None


def _format_speed(speed_bps: int | None) -> str:
    if not speed_bps:
        return "-"
    if speed_bps >= 1_000_000_000:
        return f"{speed_bps / 1_000_000_000:.1f} Gbps"
    if speed_bps >= 1_000_000:
        return f"{speed_bps / 1_000_000:.1f} Mbps"
    if speed_bps >= 1_000:
        return f"{speed_bps / 1_000:.1f} Kbps"
    return f"{speed_bps} bps"


def _format_bps(rate_bps: float | None) -> str:
    if rate_bps is None:
        return "-"
    return _format_speed(int(round(rate_bps)))


def _format_counter(value: int | float | None) -> str:
    if value is None:
        return "-"
    try:
        return f"{int(value):,}"
    except (TypeError, ValueError):
        return str(value)


def _format_utilization(
    utilization_pct: float | None,
    in_bps: float | None,
    out_bps: float | None,
) -> str:
    if utilization_pct is None or (in_bps is None and out_bps is None):
        return "-"
    peak_bps = max(value for value in (in_bps, out_bps) if value is not None)
    return f"{utilization_pct:.1f}% ({peak_bps / 1_000_000:.1f} Mbps)"


def _counter_delta(new_value: int | None, old_value: int | None) -> int | None:
    if new_value is None or old_value is None:
        return None
    if new_value < old_value:
        return None
    return new_value - old_value


def _snmp_display_map(data: dict[str, object] | None) -> dict[str, str]:
    if not isinstance(data, dict):
        return {}
    display = data.get("_display")
    if isinstance(display, dict):
        return display
    return {}


def _build_snmp_display_payload(data: dict[str, object] | None) -> dict[str, object]:
    if not isinstance(data, dict):
        return {}
    display_map = _snmp_display_map(data)
    output: dict[str, object] = {}
    for key, value in data.items():
        if key == "_display":
            continue
        if key == "monitored" and isinstance(value, dict):
            monitored_out: dict[str, object] = {}
            for monitor_id, entry in value.items():
                if isinstance(entry, dict):
                    display_value = entry.get("display")
                    if display_value is None:
                        display_value = entry.get("value")
                        if display_value is None:
                            display_value = entry.get("raw")
                    cleaned = dict(entry)
                    cleaned["value"] = display_value
                    cleaned.pop("raw", None)
                    cleaned.pop("display", None)
                    monitored_out[str(monitor_id)] = cleaned
                else:
                    monitored_out[str(monitor_id)] = entry
            output[key] = monitored_out
        else:
            output[key] = display_map.get(key, value)
    return output


def _extract_walk_mib_data(walk: DeviceSnmpWalk | None) -> tuple[dict[str, str], dict[str, str]]:
    if not walk or not isinstance(walk.mib_data, dict):
        return {}, {}
    mib_data = walk.mib_data
    if "names" in mib_data or "values" in mib_data:
        names = mib_data.get("names")
        values = mib_data.get("values")
        return (
            names if isinstance(names, dict) else {},
            values if isinstance(values, dict) else {},
        )
    return mib_data, {}


def _format_cdp_capabilities(value: str | None) -> str | None:
    decoded = decode_cdp_capabilities(value)
    if decoded:
        return decoded
    return value


def _admin_status_label(admin_status: int | None) -> str:
    if admin_status == 1:
        return "Up"
    if admin_status == 2:
        return "Down"
    if admin_status == 3:
        return "Testing"
    return "Unknown"


def _oper_status_label(oper_status: int | None) -> str:
    if oper_status == 1:
        return "Up"
    if oper_status == 2:
        return "Down"
    if oper_status == 3:
        return "Testing"
    if oper_status == 5:
        return "Dormant"
    if oper_status in (6, 7):
        return "Down"
    return "Unknown"


def _format_interface_addresses(addresses: list[DeviceInterfaceAddress]) -> str:
    if not addresses:
        return "-"
    output: list[str] = []
    for address in addresses:
        if address.prefix_length is not None:
            output.append(f"{address.ip_address}/{address.prefix_length}")
        elif address.netmask:
            output.append(f"{address.ip_address} ({address.netmask})")
        else:
            output.append(address.ip_address)
    return ", ".join(output) if output else "-"


def _interface_status(
    admin_status: int | None,
    oper_status: int | None,
) -> tuple[str, str]:
    if admin_status == 2:
        return "Admin Down", "text-muted"
    if admin_status == 1 and oper_status == 1:
        return "Up", "text-success"
    if admin_status == 1 and oper_status in (2, 6, 7):
        return "Down", "text-danger"
    if admin_status == 1 and oper_status == 3:
        return "Testing", "text-warning"
    if admin_status == 1 and oper_status == 5:
        return "Dormant", "text-warning"
    if admin_status == 3:
        return "Testing", "text-warning"
    return "Unknown", "text-muted"


def _device_manager_alive_source(device: Device) -> str:
    method = (device.alive_check_method or "").lower()
    if method == "snmpv2":
        return "SNMPv2"
    if method == "snmpv3":
        return "SNMPv3"
    return "Ping"


def _build_device_manager_search_text(
    device: Device,
    summary: dict[str, object],
    *,
    status: str,
) -> str:
    alerts = summary.get("alerts") if isinstance(summary, dict) else []
    interface_states = (
        summary.get("interface_states") if isinstance(summary, dict) else {}
    )
    if not isinstance(interface_states, dict):
        interface_states = {}
    search_parts = [
        device.hostname or "",
        device.ip_address or "",
        device.manufacturer or "",
        device.model or "",
        device.site.name if device.site else "",
        status,
        device.serial_number or "",
        device.firmware_version or "",
        str(summary.get("uptime") or ""),
        (
            ""
            if summary.get("average_latency_ms") is None
            else str(summary.get("average_latency_ms"))
        ),
        str(summary.get("alive_source") or ""),
        str(summary.get("last_seen") or ""),
        str(summary.get("recent_ping_failures") or 0),
        str(summary.get("interface_total") or 0),
        str(interface_states.get("up") or 0),
        str(interface_states.get("down") or 0),
        str(interface_states.get("admin_down") or 0),
        str(interface_states.get("testing") or 0),
        str(interface_states.get("dormant") or 0),
        str(interface_states.get("unknown") or 0),
        " ".join(str(item or "") for item in alerts if str(item or "").strip()),
        device.normalized_enrollment_source,
        "pending enrollment" if not device.enrollment_completed else "enrollment complete",
    ]
    return " ".join(part for part in search_parts if str(part).strip())


def _build_device_manager_context(
    devices: list[Device],
) -> tuple[dict[str, int], dict[int, dict[str, object]], set[int]]:
    status_counts = {
        "Online": 0,
        "Offline": 0,
        "Warning": 0,
        "Maintenance": 0,
        "Unknown": 0,
    }
    snmpv2_count = 0
    snmpv3_count = 0
    waiting_onboarding_count = 0
    device_summaries: dict[int, dict[str, object]] = {}
    device_ids: list[int] = []

    for device in devices:
        device_ids.append(device.id)
        status = (device.status or "Unknown").strip() or "Unknown"
        if status in status_counts:
            status_counts[status] += 1
        else:
            status_counts["Unknown"] += 1
        method = (device.alive_check_method or "").lower()
        if method == "snmpv2":
            snmpv2_count += 1
        elif method == "snmpv3":
            snmpv3_count += 1
        if (
            device.normalized_enrollment_source == "ipam"
            and not bool(device.enrollment_completed)
        ):
            waiting_onboarding_count += 1
        device_summaries[device.id] = {
            "status": status,
            "uptime": device.system_uptime_display,
            "average_latency_ms": None,
            "recent_ping_failures": 0,
            "ping_online": None,
            "alerts": [],
            "alerts_count": 0,
            "interface_total": 0,
            "interface_states": {
                "up": 0,
                "down": 0,
                "admin_down": 0,
                "testing": 0,
                "dormant": 0,
                "unknown": 0,
            },
            "last_seen": device.last_updated.strftime("%Y-%m-%d %H:%M")
            if device.last_updated
            else "-",
            "alive_source": _device_manager_alive_source(device),
            "search_text": "",
        }

    ping_summary_max_age = current_app.config.get("PING_SUMMARY_MAX_AGE_SECONDS")
    if isinstance(ping_summary_max_age, (int, float)):
        ping_summary_max_age = float(ping_summary_max_age)
    else:
        ping_summary_max_age = None
    if not ping_summary_max_age or ping_summary_max_age <= 0:
        ping_summary_max_age = get_ping_status_max_age_seconds(current_app.config)
    summary_now = datetime.utcnow()
    ping_failure_threshold = get_ping_failure_offline_threshold(current_app.config)
    ping_alert_window_seconds = 300
    ping_alert_window_start = summary_now - timedelta(seconds=ping_alert_window_seconds)
    ping_loss_threshold_pct = 20.0
    latency_high_threshold = float(
        current_app.config.get("LATENCY_HIGH_THRESHOLD_MS", 0) or 0
    )
    snmp_interval_seconds = max(
        1,
        int(current_app.config.get("SNMP_SCRAPE_INTERVAL", 30) or 30),
    )
    snmp_alert_window_seconds = max(ping_alert_window_seconds, snmp_interval_seconds * 2)
    snmp_alert_window_start = summary_now - timedelta(seconds=snmp_alert_window_seconds)
    recent_ping_metrics: dict[int, dict[str, object]] = {}
    recent_snmp_metrics: dict[int, dict[str, int]] = {}

    if device_ids:
        interfaces = DeviceInterface.query.filter(
            DeviceInterface.device_id.in_(device_ids)
        ).all()
        for interface in interfaces:
            summary = device_summaries.get(interface.device_id)
            if not summary or interface.is_monitored is False:
                continue
            states = summary.get("interface_states")
            if not isinstance(states, dict):
                continue
            status_label, _status_class = _interface_status(
                interface.admin_status,
                interface.oper_status,
            )
            summary["interface_total"] = int(summary.get("interface_total") or 0) + 1
            if status_label == "Up":
                states["up"] = int(states.get("up") or 0) + 1
            elif status_label == "Down":
                states["down"] = int(states.get("down") or 0) + 1
            elif status_label == "Admin Down":
                states["admin_down"] = int(states.get("admin_down") or 0) + 1
            elif status_label == "Testing":
                states["testing"] = int(states.get("testing") or 0) + 1
            elif status_label == "Dormant":
                states["dormant"] = int(states.get("dormant") or 0) + 1
            else:
                states["unknown"] = int(states.get("unknown") or 0) + 1

        high_latency_condition = and_(
            DevicePingSample.success.is_(True),
            DevicePingSample.latency_ms.isnot(None),
            DevicePingSample.latency_ms >= latency_high_threshold,
        )
        recent_ping_rows = (
            db.session.query(
                DevicePingSample.device_id,
                func.count(DevicePingSample.id),
                func.sum(
                    case((DevicePingSample.success.is_(False), 1), else_=0)
                ),
                func.sum(
                    case(
                        (high_latency_condition, 1),
                        else_=0,
                    )
                ),
                func.max(
                    case(
                        (high_latency_condition, DevicePingSample.latency_ms),
                        else_=None,
                    )
                ),
            )
            .filter(
                DevicePingSample.device_id.in_(device_ids),
                DevicePingSample.collected_at >= ping_alert_window_start,
            )
            .group_by(DevicePingSample.device_id)
            .all()
        )
        for (
            device_id,
            sample_total,
            failed_total,
            high_latency_total,
            peak_latency_ms,
        ) in recent_ping_rows:
            total = int(sample_total or 0)
            failures = int(failed_total or 0)
            high_latency_samples = int(high_latency_total or 0)
            recent_ping_metrics[int(device_id)] = {
                "sample_total": total,
                "failed_total": failures,
                "loss_pct": (failures / total * 100.0) if total > 0 else 0.0,
                "high_latency_total": high_latency_samples,
                "peak_latency_ms": (
                    round(float(peak_latency_ms), 2)
                    if isinstance(peak_latency_ms, (int, float))
                    else None
                ),
            }

        recent_snmp_rows = (
            db.session.query(
                DeviceSnmpSample.device_id,
                func.sum(case((DeviceSnmpSample.success.is_(False), 1), else_=0)),
                func.sum(case((DeviceSnmpSample.success.is_(True), 1), else_=0)),
            )
            .filter(
                DeviceSnmpSample.device_id.in_(device_ids),
                DeviceSnmpSample.collected_at >= snmp_alert_window_start,
            )
            .group_by(DeviceSnmpSample.device_id)
            .all()
        )
        for device_id, failure_total, success_total in recent_snmp_rows:
            recent_snmp_metrics[int(device_id)] = {
                "failed_total": int(failure_total or 0),
                "success_total": int(success_total or 0),
            }

    learned_device_ids: set[int] = {
        int(device.id) for device in devices if device.last_snmp_poll_at is not None
    }

    for device in devices:
        summary = device_summaries.get(device.id)
        if not summary:
            continue
        ping_state = build_device_ping_snapshot(
            device,
            max_age_seconds=ping_summary_max_age,
            now=summary_now,
        )
        summary["average_latency_ms"] = (
            round(float(ping_state.latency_ms), 2)
            if isinstance(ping_state.latency_ms, (int, float))
            else None
        )
        summary["recent_ping_failures"] = (
            int(ping_state.consecutive_failures)
            if ping_state.is_recent and ping_state.success is not True
            else 0
        )
        summary["ping_online"] = ping_state.success if ping_state.is_recent else None
        ping_metrics = recent_ping_metrics.get(device.id, {})
        recent_ping_total = int(ping_metrics.get("sample_total") or 0)
        recent_ping_failed = int(ping_metrics.get("failed_total") or 0)
        recent_ping_loss_pct = float(ping_metrics.get("loss_pct") or 0.0)
        high_latency_samples = int(ping_metrics.get("high_latency_total") or 0)
        peak_latency_ms = ping_metrics.get("peak_latency_ms")
        summary["recent_ping_sample_total"] = recent_ping_total
        summary["recent_ping_loss_pct"] = round(recent_ping_loss_pct, 1)
        summary["high_latency_samples"] = high_latency_samples
        summary["peak_latency_ms"] = peak_latency_ms
        snmp_metrics = recent_snmp_metrics.get(device.id, {})
        recent_snmp_failures = int(snmp_metrics.get("failed_total") or 0)
        recent_snmp_successes = int(snmp_metrics.get("success_total") or 0)
        summary["recent_snmp_failures"] = recent_snmp_failures
        states = summary.get("interface_states")
        down_count = int(states.get("down") or 0) if isinstance(states, dict) else 0
        alerts: list[str] = []
        status = str(summary.get("status") or "Unknown").strip() or "Unknown"
        if not ping_state.is_recent:
            alerts.append("No recent ping result")
        elif (
            ping_state.success is False
            and int(ping_state.consecutive_failures or 0) >= ping_failure_threshold
        ):
            alerts.append(
                f"No ping response ({int(ping_state.consecutive_failures or 0)} consecutive failures)"
            )
        if recent_ping_total >= 3 and recent_ping_loss_pct >= ping_loss_threshold_pct:
            alerts.append(
                "Ping loss "
                f"{recent_ping_loss_pct:.0f}% in last 5m "
                f"({recent_ping_failed}/{recent_ping_total} failed)"
            )
        if high_latency_samples > 0 and latency_high_threshold > 0:
            peak_text = (
                f", peak {float(peak_latency_ms):.1f} ms"
                if isinstance(peak_latency_ms, (int, float))
                else ""
            )
            alerts.append(
                f"{high_latency_samples} latency spikes >= {latency_high_threshold:.0f} ms in last 5m{peak_text}"
            )
        if (
            (device.alive_check_method or "").strip().lower() in {"snmpv2", "snmpv3"}
            and recent_snmp_failures > 0
        ):
            if recent_snmp_successes == 0:
                alerts.append("No recent SNMP response")
            else:
                alerts.append(
                    f"{recent_snmp_failures} SNMP poll failures in last {max(1, snmp_alert_window_seconds // 60)}m"
                )
        if down_count:
            alerts.append(f"{down_count} monitored interfaces down")
        summary["alerts"] = alerts
        summary["alerts_count"] = len(alerts)
        summary["search_text"] = _build_device_manager_search_text(
            device,
            summary,
            status=status,
        )

    managed_count = max(0, len(devices) - waiting_onboarding_count)
    device_stats = {
        "total": len(devices),
        "online": status_counts["Online"],
        "offline": status_counts["Offline"],
        "warning": status_counts["Warning"],
        "maintenance": status_counts["Maintenance"],
        "unknown": status_counts["Unknown"],
        "attention": (
            status_counts["Warning"]
            + status_counts["Maintenance"]
            + status_counts["Unknown"]
        ),
        "snmpv2": snmpv2_count,
        "snmpv3": snmpv3_count,
        "managed": managed_count,
        "waiting_onboarding": waiting_onboarding_count,
    }
    return device_stats, device_summaries, learned_device_ids


def _serialize_device_manager_snapshot(
    device: Device,
    summary: dict[str, object] | None,
) -> dict[str, object]:
    summary = summary or {}
    interface_states = summary.get("interface_states")
    if not isinstance(interface_states, dict):
        interface_states = {
            "up": 0,
            "down": 0,
            "admin_down": 0,
            "testing": 0,
            "dormant": 0,
            "unknown": 0,
        }
    alerts = summary.get("alerts")
    if not isinstance(alerts, list):
        alerts = []
    return {
        "id": int(device.id),
        "hostname": device.hostname,
        "ip_address": device.ip_address,
        "manufacturer": device.manufacturer or "-",
        "model": device.model or "-",
        "site_label": device.site.name if device.site else "-",
        "site_filter_label": device.site.name if device.site else "Unassigned",
        "status": str(summary.get("status") or device.status or "Unknown"),
        "alive_check_method": device.alive_check_method or "ping",
        "serial_number": device.serial_number or "",
        "firmware_version": device.firmware_version or "",
        "enrollment_source": device.normalized_enrollment_source,
        "enrollment_completed": bool(device.enrollment_completed),
        "summary": {
            "uptime": summary.get("uptime"),
            "average_latency_ms": summary.get("average_latency_ms"),
            "recent_ping_failures": int(summary.get("recent_ping_failures") or 0),
            "ping_online": summary.get("ping_online"),
            "alerts": alerts,
            "alerts_count": int(summary.get("alerts_count") or 0),
            "interface_total": int(summary.get("interface_total") or 0),
            "interface_states": {
                "up": int(interface_states.get("up") or 0),
                "down": int(interface_states.get("down") or 0),
                "admin_down": int(interface_states.get("admin_down") or 0),
                "testing": int(interface_states.get("testing") or 0),
                "dormant": int(interface_states.get("dormant") or 0),
                "unknown": int(interface_states.get("unknown") or 0),
            },
            "last_seen": str(summary.get("last_seen") or "-"),
            "alive_source": str(
                summary.get("alive_source") or _device_manager_alive_source(device)
            ),
            "search_text": str(summary.get("search_text") or ""),
        },
    }


_ROUTE_PROTO_CODE_NAME = {
    1: "other",
    2: "local",
    3: "netmgmt",
    4: "icmp",
    5: "egp",
    6: "ggp",
    7: "hello",
    8: "rip",
    9: "isis",
    10: "esis",
    11: "ciscoigrp",
    12: "bbnspfigp",
    13: "ospf",
    14: "bgp",
    15: "idpr",
    16: "ciscoeigrp",
    17: "dvmrp",
    18: "rpl",
    19: "dhcp",
}

_ROUTE_PROTO_LABELS = {
    "other": "Other",
    "local": "Locally connected",
    "connected": "Locally connected",
    "direct": "Locally connected",
    "directlyconnected": "Locally connected",
    "netmgmt": "Static",
    "static": "Static",
    "icmp": "ICMP",
    "egp": "EGP",
    "ggp": "GGP",
    "hello": "HELLO",
    "rip": "RIP",
    "isis": "IS-IS",
    "esis": "ES-IS",
    "ciscoigrp": "Cisco IGRP",
    "bbnspfigp": "BBN SPF IGP",
    "ospf": "OSPF",
    "bgp": "BGP",
    "idpr": "IDPR",
    "ciscoeigrp": "Cisco EIGRP",
    "dvmrp": "DVMRP",
    "rpl": "RPL",
    "dhcp": "DHCP",
}


def _route_protocol_key(label: str) -> str:
    cleaned = re.sub(r"[^a-z0-9]+", "-", label.lower()).strip("-")
    return cleaned or "unknown"


def _format_route_protocol(protocol: str | None) -> tuple[str, str]:
    if not protocol:
        return "-", "unknown"
    raw = str(protocol).strip()
    if not raw:
        return "-", "unknown"

    name = None
    code = None
    match = re.match(r"^([A-Za-z][A-Za-z0-9-]*)\s*\((\d+)\)$", raw)
    if match:
        name = match.group(1)
        code = int(match.group(2))
    elif raw.isdigit():
        code = int(raw)
    else:
        name = raw

    label = None
    if name:
        key = name.strip().lower()
        label = _ROUTE_PROTO_LABELS.get(key) or name.strip()
    if label is None and code is not None:
        key = _ROUTE_PROTO_CODE_NAME.get(code)
        if key:
            label = _ROUTE_PROTO_LABELS.get(key, key.upper())
        else:
            label = f"Unknown ({code})"
    if label is None:
        label = raw

    return label, _route_protocol_key(label)


def _build_route_network(
    destination: str | None,
    prefix_length: int | None,
    mask: str | None,
) -> str | None:
    destination_text = (destination or "").strip()
    if not destination_text or destination_text == "-":
        return None
    try:
        if prefix_length is not None:
            network = ipaddress.ip_network(
                f"{destination_text}/{int(prefix_length)}",
                strict=False,
            )
        else:
            mask_text = (mask or "").strip()
            if not mask_text or mask_text == "-":
                return None
            network = ipaddress.ip_network(
                f"{destination_text}/{mask_text}",
                strict=False,
            )
    except (TypeError, ValueError):
        return None
    return str(network)


def _resolve_site_path(element: SiteElement | None) -> dict[str, int | None]:
    path = {
        "sublocation_id": None,
        "room_id": None,
        "rack_id": None,
        "rack_unit_id": None,
    }
    cursor = element
    while cursor:
        if cursor.element_type == "rack_unit":
            path["rack_unit_id"] = cursor.id
        elif cursor.element_type == "rack":
            path["rack_id"] = cursor.id
        elif cursor.element_type == "room":
            path["room_id"] = cursor.id
        elif cursor.element_type == "sublocation":
            path["sublocation_id"] = cursor.id
        cursor = cursor.parent
    return path


def _build_site_summary(device: Device) -> dict[str, str | None]:
    summary = {
        "site": None,
        "sublocation": None,
        "room": None,
        "rack": None,
        "rack_unit": None,
    }
    if device.site:
        summary["site"] = device.site.name
    element = device.site_element
    while element:
        element_type = element.element_type
        if element_type in summary and not summary[element_type]:
            summary[element_type] = element.name
        element = element.parent
    if not summary["site"] and device.site_element and device.site_element.site:
        summary["site"] = device.site_element.site.name
    return summary


def _build_site_placement(device: Device) -> dict[str, object]:
    icon_map = {
        "site": "bi-geo-alt",
        "sublocation": "bi-buildings",
        "room": "bi-door-closed",
        "rack": "bi-server",
        "rack_unit": "bi-hdd-stack",
    }
    label_map = {
        "site": "Site",
        "sublocation": "Building / Sublocation",
        "room": "Room",
        "rack": "Rack",
        "rack_unit": "Rack unit",
    }
    site = device.site
    if not site and device.site_element and device.site_element.site:
        site = device.site_element.site

    root = {
        "name": site.name if site else "Unassigned",
        "type": "site",
        "label": label_map["site"],
        "icon": icon_map["site"],
        "children": [],
        "device": None,
    }

    path_elements: list[SiteElement] = []
    cursor = device.site_element
    while cursor:
        path_elements.append(cursor)
        cursor = cursor.parent
    path_elements.reverse()

    node = root
    for element in path_elements:
        element_type = element.element_type
        child = {
            "name": element.name,
            "type": element_type,
            "label": label_map.get(element_type, element_type.replace("_", " ").title()),
            "icon": icon_map.get(element_type, "bi-diagram-3"),
            "children": [],
            "device": None,
        }
        node["children"].append(child)
        node = child

    node["device"] = {
        "hostname": device.hostname,
        "ip_address": device.ip_address,
    }
    return root


def _build_device_summary(
    device: Device,
    latest_sample: DeviceSnmpSample | None,
) -> tuple[list[dict[str, str]], list[dict[str, str]], datetime | None]:
    snmp_rows: list[dict[str, str]] = []
    snmp_timestamp: datetime | None = None
    if latest_sample and isinstance(latest_sample.data, dict):
        display_map = _snmp_display_map(latest_sample.data)
        snmp_data = {
            key: value
            for key, value in latest_sample.data.items()
            if key not in {"_meta", "monitored", "_display"}
        }
        if snmp_data:
            for key in sorted(snmp_data.keys()):
                value = display_map.get(key, snmp_data.get(key))
                snmp_rows.append(
                    {
                        "label": key,
                        "value": "" if value is None else str(value),
                    }
                )
            snmp_timestamp = latest_sample.collected_at

    manual_fields = [
        ("Hostname", device.hostname),
        ("IP address", device.ip_address),
        ("IPv6 address", device.ipv6_address),
        ("Serial number", device.serial_number),
        ("Model", device.model),
        ("Manufacturer", device.manufacturer),
        ("Firmware version", device.firmware_version),
        ("System description", device.system_description),
        ("System location", device.system_location),
        ("System uptime", device.system_uptime_display),
        ("Management VLAN", device.management_vlan),
        ("Management IP", device.managament_ip),
        ("Management subnet", device.managagement_subnet),
        ("Management gateway", device.management_default_gateway),
        ("Management IPv6", device.management_ipv6_address),
        ("Management IPv6 prefix", device.management_ipv6_prefixlen),
        ("Management IPv6 gateway", device.management_ipv6_gateway),
        ("Alive check", device.alive_check_method),
        ("SNMP port", device.snmp_port),
        ("Status", device.status),
        ("Last updated", device.last_updated.strftime("%Y-%m-%d %H:%M")),
    ]
    manual_rows = []
    for label, value in manual_fields:
        manual_rows.append(
            {
                "label": label,
                "value": "" if value in (None, "") else str(value),
            }
        )
    return snmp_rows, manual_rows, snmp_timestamp


def _has_snmp_payload(sample: DeviceSnmpSample | None) -> bool:
    if not sample or not isinstance(sample.data, dict):
        return False
    for key in sample.data.keys():
        if key not in {"_meta", "monitored"}:
            return True
    return False


def _has_ping_meta(sample: DeviceSnmpSample | None) -> bool:
    if not sample or not isinstance(sample.data, dict):
        return False
    meta = sample.data.get("_meta")
    if not isinstance(meta, dict):
        return False
    ping_success = meta.get("ping_success")
    if isinstance(ping_success, bool):
        return True
    latency = meta.get("ping_latency_ms")
    return isinstance(latency, (int, float))


def _extract_ping_from_legacy_snmp_sample(
    sample: DeviceSnmpSample | None,
) -> tuple[bool | None, float | None] | None:
    if not _has_ping_meta(sample) or not sample or not isinstance(sample.data, dict):
        return None
    meta = sample.data.get("_meta")
    if not isinstance(meta, dict):
        return None
    ping_success = meta.get("ping_success")
    if not isinstance(ping_success, bool):
        ping_success = None
    latency = meta.get("ping_latency_ms")
    if isinstance(latency, (int, float)):
        latency = float(latency)
    else:
        latency = None
    if ping_success is None and latency is None:
        return None
    return ping_success, latency


def _extract_snmp_diagnostics(sample: DeviceSnmpSample | None) -> list[str]:
    if not sample or not isinstance(sample.data, dict):
        return []
    meta = sample.data.get("_meta")
    if not isinstance(meta, dict):
        return []
    diagnostics: list[str] = []
    raw_diagnostics = meta.get("snmp_diagnostics")
    if isinstance(raw_diagnostics, list):
        for item in raw_diagnostics:
            text = str(item or "").strip()
            if text and text not in diagnostics:
                diagnostics.append(text)
    raw_error = meta.get("snmp_error")
    if isinstance(raw_error, str):
        text = raw_error.strip()
        if text and text not in diagnostics:
            diagnostics.append(text)
    return diagnostics


def _has_snmp_attempt(sample: DeviceSnmpSample | None) -> bool:
    if not sample or not isinstance(sample.data, dict):
        return False
    meta = sample.data.get("_meta")
    if isinstance(meta, dict):
        if meta.get("snmp_enabled") is True:
            return True
        sample_type = meta.get("sample_type")
        if isinstance(sample_type, str) and sample_type.lower() in {"snmp", "combined"}:
            return True
    return _has_snmp_payload(sample)


def _select_latest_snmp_sample(device_id: int) -> DeviceSnmpSample | None:
    query = (
        DeviceSnmpSample.query.filter_by(device_id=device_id)
        .order_by(DeviceSnmpSample.collected_at.desc())
    )
    batch_size = 500
    max_batches = 20
    offset = 0
    for _ in range(max_batches):
        batch = query.offset(offset).limit(batch_size).all()
        if not batch:
            break
        for sample in batch:
            if _has_snmp_payload(sample):
                return sample
        offset += batch_size
    return None


def _inventory_stale_cutoff(device: Device) -> datetime | None:
    latest_inventory_at = device.last_inventory_success_at or device.last_inventory_poll_at
    if latest_inventory_at is None:
        return None
    inventory_interval = max(
        60,
        int(current_app.config.get("SNMP_INVENTORY_INTERVAL_SECONDS", 900) or 900),
    )
    inventory_timeout = max(
        1,
        int(current_app.config.get("SNMP_INVENTORY_TIMEOUT_SECONDS", 10) or 10),
    )
    configured_retries = int(current_app.config.get("SNMP_INVENTORY_RETRIES", -1) or -1)
    inventory_retries = configured_retries if configured_retries >= 0 else 1
    grace_seconds = max(30, inventory_timeout * max(1, inventory_retries) + 10)
    grace_seconds = min(grace_seconds, max(30, int(inventory_interval / 2)))
    return latest_inventory_at - timedelta(seconds=grace_seconds)


def _require_admin() -> ResponseReturnValue | None:
    """Return an admin-required denial response for page requests."""
    return require_admin(response_mode="html")


def _build_time_filter(args) -> tuple[datetime | None, datetime | None, str, str, str]:
    now = datetime.utcnow()
    default_range = "1h"
    range_key = (args.get("range") or default_range).lower()
    start_raw = args.get("start", "").strip()
    end_raw = args.get("end", "").strip()

    start = _parse_datetime(start_raw)
    end = _parse_datetime(end_raw)
    ranges = {
        "5m": timedelta(minutes=5),
        "15m": timedelta(minutes=15),
        "30m": timedelta(minutes=30),
        "1h": timedelta(hours=1),
        "6h": timedelta(hours=6),
        "24h": timedelta(hours=24),
        "7d": timedelta(days=7),
        "30d": timedelta(days=30),
        "all": None,
    }
    if range_key not in ranges:
        range_key = default_range
    if start or end:
        if start and end and end < start:
            start, end = end, start
        if not end:
            end = now
        if not start:
            delta = ranges.get(range_key, ranges[default_range])
            if delta is not None:
                start = end - delta
        return start, end, range_key, start_raw, end_raw
    delta = ranges.get(range_key, ranges[default_range])
    if delta is None:
        return None, None, range_key, "", ""
    return now - delta, now, range_key, "", ""


def _build_latency_context(
    device: Device,
    args,
) -> dict[str, object]:
    start, end, range_key, start_raw, end_raw = _build_time_filter(args)
    samples_query = DeviceSnmpSample.query.filter_by(device_id=device.id)
    if start:
        samples_query = samples_query.filter(DeviceSnmpSample.collected_at >= start)
    if end:
        samples_query = samples_query.filter(DeviceSnmpSample.collected_at <= end)
    samples = samples_query.order_by(DeviceSnmpSample.collected_at.asc()).all()
    snmp_samples = [sample for sample in samples if _has_snmp_payload(sample)]
    ping_query = DevicePingSample.query.filter_by(device_id=device.id)
    if start:
        ping_query = ping_query.filter(DevicePingSample.collected_at >= start)
    if end:
        ping_query = ping_query.filter(DevicePingSample.collected_at <= end)
    ping_samples = ping_query.order_by(DevicePingSample.collected_at.asc()).all()
    legacy_ping_samples = [
        sample for sample in samples if _has_ping_meta(sample)
    ] if not ping_samples else []

    interval_seconds = max(
        1,
        int(current_app.config.get("PING_POLL_INTERVAL_SECONDS", 3)),
    )
    now = datetime.utcnow()
    range_start = start
    range_end = end
    if range_end is None:
        if ping_samples:
            range_end = ping_samples[-1].collected_at
        elif legacy_ping_samples:
            range_end = legacy_ping_samples[-1].collected_at
        elif samples:
            range_end = samples[-1].collected_at
        else:
            range_end = now
    if range_start is None:
        if ping_samples:
            range_start = ping_samples[0].collected_at
        elif legacy_ping_samples:
            range_start = legacy_ping_samples[0].collected_at
        elif samples:
            range_start = samples[0].collected_at
        else:
            range_start = range_end - timedelta(seconds=interval_seconds)
    if range_start > range_end:
        range_start, range_end = range_end, range_start

    timestamps: list[str] = []
    latency_series: list[float | None] = []
    ping_failure_series: list[bool] = []
    ping_total = 0
    ping_ok = 0
    snmp_total = len(snmp_samples)
    snmp_ok = sum(1 for sample in snmp_samples if sample.success)
    uptime_display = None
    for sample in reversed(snmp_samples):
        data = sample.data or {}
        uptime_value = _format_snmp_uptime(data.get("sysUpTime"))
        if uptime_value:
            uptime_display = uptime_value
            break
    if ping_samples:
        for sample in ping_samples:
            timestamps.append(sample.collected_at.isoformat())
            ping_success = bool(sample.success)
            ping_total += 1
            if ping_success:
                ping_ok += 1
            latency_value = (
                float(sample.latency_ms)
                if isinstance(sample.latency_ms, (int, float))
                else None
            )
            if not ping_success:
                latency_series.append(None)
                ping_failure_series.append(True)
                continue
            ping_failure_series.append(False)
            latency_series.append(latency_value)
    else:
        for sample in legacy_ping_samples:
            timestamps.append(sample.collected_at.isoformat())
            parsed = _extract_ping_from_legacy_snmp_sample(sample)
            ping_success = parsed[0] if parsed else None
            latency_value = parsed[1] if parsed else None
            if ping_success is not None:
                ping_total += 1
                if ping_success:
                    ping_ok += 1
            ping_failed = ping_success is False
            if ping_failed:
                latency_series.append(None)
                ping_failure_series.append(True)
                continue
            ping_failure_series.append(False)
            latency_series.append(latency_value)

    expected_samples = 0
    if (ping_samples or legacy_ping_samples) and range_start and range_end:
        total_seconds = max(0.0, (range_end - range_start).total_seconds())
        expected_samples = int(total_seconds // interval_seconds) + 1
    ping_return_percentage = (
        round((ping_ok / expected_samples) * 100.0, 1)
        if expected_samples
        else None
    )
    snmp_percentage = (
        round((snmp_ok / snmp_total) * 100.0, 1) if snmp_total else None
    )
    refresh_seconds = max(3, interval_seconds)

    return {
        "samples": samples,
        "timestamps": timestamps,
        "latency_series": latency_series,
        "ping_failure_series": ping_failure_series,
        "ping_total": ping_total,
        "ping_ok": ping_ok,
        "ping_expected": expected_samples,
        "ping_return_percentage": ping_return_percentage,
        "snmp_total": snmp_total,
        "snmp_ok": snmp_ok,
        "snmp_percentage": snmp_percentage,
        "uptime_display": uptime_display,
        "range_key": range_key,
        "start_raw": start_raw,
        "end_raw": end_raw,
        "start_value": start_raw,
        "end_value": end_raw,
        "has_latency_samples": bool(ping_samples or legacy_ping_samples),
        "latency_refresh_seconds": refresh_seconds,
    }


def _interface_availability_value(
    admin_status: int | None,
    oper_status: int | None,
) -> int | None:
    label, _status_class = _interface_status(admin_status, oper_status)
    if label == "Up":
        return 1
    if label in {"Admin Down", "Down", "Testing", "Dormant"}:
        return 0
    return None


def _build_interface_history_context(
    interface_id: int,
    args,
) -> dict[str, object]:
    start, end, range_key, start_raw, end_raw = _build_time_filter(args)
    query = DeviceInterfaceSample.query.filter_by(interface_id=interface_id)
    if start:
        query = query.filter(DeviceInterfaceSample.collected_at >= start)
    if end:
        query = query.filter(DeviceInterfaceSample.collected_at <= end)
    samples = query.order_by(DeviceInterfaceSample.collected_at.asc()).all()

    base_interval = max(
        1,
        int(current_app.config.get("SNMP_SCRAPE_INTERVAL", 30)),
    )
    now = datetime.utcnow()
    range_end = end
    range_start = start
    if range_end is None:
        range_end = samples[-1].collected_at if samples else now
    if range_start is None:
        range_start = (
            samples[0].collected_at
            if samples
            else range_end - timedelta(seconds=base_interval)
        )
    if range_start > range_end:
        range_start, range_end = range_end, range_start

    total_seconds = max(0.0, (range_end - range_start).total_seconds())
    target_points = 300
    interval_seconds = max(
        base_interval,
        int(total_seconds / target_points) if total_seconds else base_interval,
    )
    bucket_count = int(total_seconds // interval_seconds) + 1

    sample_by_bucket: dict[int, DeviceInterfaceSample] = {}
    for sample in samples:
        if sample.collected_at < range_start or sample.collected_at > range_end:
            continue
        offset_seconds = (sample.collected_at - range_start).total_seconds()
        bucket_index = int(offset_seconds // interval_seconds)
        existing = sample_by_bucket.get(bucket_index)
        if not existing or sample.collected_at > existing.collected_at:
            sample_by_bucket[bucket_index] = sample

    timestamps: list[str] = []
    in_bps_series: list[float | None] = []
    out_bps_series: list[float | None] = []
    utilization_series: list[float | None] = []
    errors_in_series: list[int | None] = []
    errors_out_series: list[int | None] = []
    discards_in_series: list[int | None] = []
    discards_out_series: list[int | None] = []
    availability_series: list[int | None] = []

    last_counter_sample: DeviceInterfaceSample | None = None
    for bucket_index in range(bucket_count):
        slot_time = range_start + timedelta(seconds=bucket_index * interval_seconds)
        timestamps.append(slot_time.isoformat())
        sample = sample_by_bucket.get(bucket_index)
        if not sample:
            in_bps_series.append(None)
            out_bps_series.append(None)
            utilization_series.append(None)
            errors_in_series.append(None)
            errors_out_series.append(None)
            discards_in_series.append(None)
            discards_out_series.append(None)
            availability_series.append(None)
            continue
        in_bps_series.append(sample.in_bps)
        out_bps_series.append(sample.out_bps)
        utilization_series.append(sample.utilization_pct)
        availability_series.append(
            _interface_availability_value(
                sample.admin_status,
                sample.oper_status,
            )
        )
        if last_counter_sample:
            errors_in_series.append(
                _counter_delta(sample.in_errors, last_counter_sample.in_errors)
            )
            errors_out_series.append(
                _counter_delta(sample.out_errors, last_counter_sample.out_errors)
            )
            discards_in_series.append(
                _counter_delta(sample.in_discards, last_counter_sample.in_discards)
            )
            discards_out_series.append(
                _counter_delta(sample.out_discards, last_counter_sample.out_discards)
            )
        else:
            errors_in_series.append(None)
            errors_out_series.append(None)
            discards_in_series.append(None)
            discards_out_series.append(None)
        last_counter_sample = sample

    refresh_seconds = max(3, base_interval)
    return {
        "timestamps": timestamps,
        "in_bps": in_bps_series,
        "out_bps": out_bps_series,
        "utilization": utilization_series,
        "errors_in": errors_in_series,
        "errors_out": errors_out_series,
        "discards_in": discards_in_series,
        "discards_out": discards_out_series,
        "availability": availability_series,
        "range_key": range_key,
        "start_value": start_raw,
        "end_value": end_raw,
        "has_samples": bool(samples),
        "refresh_seconds": refresh_seconds,
    }


@bp.route("/device_manager", methods=["GET", "POST"])
def device_manager():
    form = DeviceForm()
    _populate_device_form(form)

    if form.validate_on_submit():
        device = Device(
            hostname="",
            ip_address="",
            serial_number=None,
            firmware_version=None,
            management_vlan=None,
            managament_ip="",
            managagement_subnet=None,
            management_default_gateway=None,
            model=None,
            manufacturer=None,
            created_at=datetime.utcnow(),
            last_updated=datetime.utcnow(),
            enrollment_source="manual",
            enrollment_completed=True,
        )
        _apply_device_form(device, form)
        conflicts = _find_device_conflicts(device)
        if conflicts:
            for field, message in conflicts:
                getattr(form, field).errors.append(message)
            flash("Device not added. Resolve the highlighted fields.", "warning")
        else:
            db.session.add(device)
            try:
                db.session.commit()
            except OperationalError:
                db.session.rollback()
                flash(
                    "Database is busy. Please retry adding the device in a moment.",
                    "warning",
                )
            except IntegrityError:
                db.session.rollback()
                flash(
                    "Device not added. A device with the same hostname, IP, or serial already exists.",
                    "warning",
                )
            else:
                _sync_ipam_assignment(device.ip_address, device.hostname)
                flash("Device added.", "success")
                return redirect(url_for("main.device_manager"))
    elif request.method == "POST":
        flash("Device not added. Resolve the highlighted fields.", "warning")

    devices = Device.query.order_by(Device.hostname).all()
    device_stats, device_summaries, learned_device_ids = _build_device_manager_context(
        devices
    )
    return render_template(
        "device_manager.html",
        devices=devices,
        device_form=form,
        learned_device_ids=learned_device_ids,
        device_stats=device_stats,
        device_summaries=device_summaries,
    )


@bp.route("/device_manager/live_snapshot", methods=["GET"])
def device_manager_live_snapshot():
    raw_ids = (request.args.get("ids") or "").strip()
    requested_ids: list[int] = []
    if raw_ids:
        for raw_value in raw_ids.split(","):
            raw_value = raw_value.strip()
            if not raw_value:
                continue
            try:
                requested_ids.append(int(raw_value))
            except (TypeError, ValueError):
                continue
    query = Device.query.order_by(Device.hostname.asc(), Device.id.asc())
    if requested_ids:
        query = query.filter(Device.id.in_(requested_ids))
    devices = query.all()
    _device_stats, device_summaries, _learned_device_ids = _build_device_manager_context(
        devices
    )
    return jsonify(
        {
            "ok": True,
            "devices": [
                _serialize_device_manager_snapshot(
                    device,
                    device_summaries.get(device.id),
                )
                for device in devices
            ],
        }
    )


@bp.route("/device_manager/<int:device_id>/edit", methods=["GET", "POST"])
def edit_device(device_id: int):
    device = Device.query.get_or_404(device_id)
    form = DeviceForm()
    _populate_device_form(form, device)
    previous_ip_address = device.ip_address
    pending_ipam_before_save = (
        device.normalized_enrollment_source == "ipam"
        and not bool(device.enrollment_completed)
    )

    if form.validate_on_submit():
        _apply_device_form(device, form)
        enrollment_completed = False
        if pending_ipam_before_save:
            enrollment_completed, _enrollment_task_key = _complete_pending_ipam_enrollment(
                device
            )
        conflicts = _find_device_conflicts(device)
        if conflicts:
            db.session.rollback()
            for field, message in conflicts:
                getattr(form, field).errors.append(message)
            flash("Device not updated. Resolve the highlighted fields.", "warning")
        else:
            try:
                db.session.commit()
            except OperationalError:
                db.session.rollback()
                flash(
                    "Database is busy. Please retry updating the device in a moment.",
                    "warning",
                )
            except IntegrityError:
                db.session.rollback()
                flash(
                    "Device not updated. A device with the same hostname, IP, or serial already exists.",
                    "warning",
                )
            else:
                if previous_ip_address and previous_ip_address != device.ip_address:
                    _release_ipam_assignment(previous_ip_address)
                _sync_ipam_assignment(device.ip_address, device.hostname)
                if enrollment_completed:
                    queued_results = _queue_device_monitoring_jobs(
                        device,
                        reason_prefix="ipam_enrollment",
                        priority=80,
                    )
                    if queued_results and all(queued_results.values()):
                        flash(
                            "Device updated. Pending IPAM enrollment completed.",
                            "success",
                        )
                    elif any(queued_results.values()):
                        flash(
                            "Device updated and IPAM enrollment completed, but not every initial monitoring job could be queued.",
                            "warning",
                        )
                    else:
                        flash(
                            "Device updated and IPAM enrollment completed, but the initial monitoring job could not be queued.",
                            "warning",
                        )
                else:
                    flash("Device updated.", "success")
                emit_device_update(device.id, "settings")
                return redirect(url_for("main.device_manager"))

    return render_template("device_edit.html", device=device, device_form=form)


@bp.route("/device_manager/<int:device_id>/complete_enrollment", methods=["GET", "POST"])
def complete_ipam_enrollment(device_id: int):
    device = Device.query.get_or_404(device_id)
    if device.normalized_enrollment_source != "ipam":
        flash(
            "This device was not enrolled from IPAM. Use the regular edit page instead.",
            "warning",
        )
        return redirect(url_for("main.edit_device", device_id=device.id))

    form = DeviceForm()
    _populate_device_form(form, device)
    previous_ip_address = device.ip_address

    if request.method == "POST":
        merged_payload = _device_form_payload_from_device(device)
        for key in merged_payload:
            if key in request.form:
                merged_payload[key] = request.form.get(key, "")
        merged_payload["csrf_token"] = request.form.get("csrf_token", "")
        form = DeviceForm(formdata=MultiDict(merged_payload))
        _populate_device_form(form, device)

        if form.validate():
            _apply_device_form(device, form)
            conflicts = _find_device_conflicts(device)
            if conflicts:
                db.session.rollback()
                for field, message in conflicts:
                    getattr(form, field).errors.append(message)
                flash("Enrollment not completed. Resolve the highlighted fields.", "warning")
            else:
                device.enrollment_source = "ipam"
                device.enrollment_completed = True
                try:
                    db.session.commit()
                except OperationalError:
                    db.session.rollback()
                    flash(
                        "Database is busy. Please retry completing enrollment.",
                        "warning",
                    )
                except IntegrityError:
                    db.session.rollback()
                    flash(
                        "Enrollment not completed. A conflicting hostname, IP, or serial exists.",
                        "warning",
                    )
                else:
                    if (
                        previous_ip_address
                        and previous_ip_address != device.ip_address
                    ):
                        _release_ipam_assignment(previous_ip_address)
                    _sync_ipam_assignment(device.ip_address, device.hostname)
                    _queue_device_monitoring_jobs(
                        device,
                        reason_prefix="ipam_enrollment",
                        priority=80,
                    )
                    flash(
                        "IPAM enrollment completed. Device monitoring settings saved.",
                        "success",
                    )
                    emit_device_update(device.id, "settings")
                    return redirect(url_for("main.device_manager", view="waiting"))
        else:
            flash("Enrollment not completed. Resolve the highlighted fields.", "warning")

    return render_template(
        "device_complete_enrollment.html",
        device=device,
        device_form=form,
    )


@bp.route("/device_manager/<int:device_id>/delete", methods=["POST"])
def delete_device(device_id: int):
    device = Device.query.get_or_404(device_id)
    ip_address = device.ip_address
    db.session.delete(device)
    try:
        db.session.commit()
    except OperationalError:
        db.session.rollback()
        flash("Database is busy. Please retry deleting the device.", "warning")
    else:
        _release_ipam_assignment(ip_address)
        flash("Device deleted.", "success")
    return redirect(url_for("main.device_manager"))


@bp.route("/device_manager/<int:device_id>/ping", methods=["POST"])
def ping_device(device_id: int):
    device = Device.query.get_or_404(device_id)
    task_key = "ping"
    queued = _queue_device_poll_job(
        device.id,
        task_key,
        f"manual_{task_key}_poll",
    )
    if not queued:
        flash("Database is busy. Please retry the request.", "warning")
    else:
        flash(f"Ping queued for {device.ip_address}.", "info")
    return redirect(url_for("main.device_manager"))


@bp.route("/device_manager/<int:device_id>/learn", methods=["POST"])
def learn_device(device_id: int):
    device = Device.query.get_or_404(device_id)
    method = (device.alive_check_method or "ping").lower()
    if method not in {"snmpv2", "snmpv3"}:
        flash("SNMP learn is only available for SNMP devices.", "warning")
        return redirect(url_for("main.device_manager"))
    if method == "snmpv3":
        if not device.snmp_v3_user:
            flash("SNMPv3 user not configured for this device.", "warning")
            return redirect(url_for("main.device_manager"))
    elif not (device.snmp_secret_id or device.snmp_community_encrypted):
        flash("SNMP community not configured for this device.", "warning")
        return redirect(url_for("main.device_manager"))

    queued_results = _queue_device_monitoring_jobs(
        device,
        reason_prefix="manual_learn",
        priority=70,
    )
    if not queued_results or not any(queued_results.values()):
        flash("Database is busy. Please retry the request.", "warning")
    else:
        flash(
            "SNMP learn queued. Device details will update when the poller completes.",
            "info",
        )
    return redirect(url_for("main.device_manager"))


@bp.route("/device_manager/<int:device_id>/relearn", methods=["POST"])
def relearn_device(device_id: int):
    device = Device.query.get_or_404(device_id)
    method = (device.alive_check_method or "ping").lower()
    if method not in {"snmpv2", "snmpv3"}:
        flash("SNMP re-learn is only available for SNMP devices.", "warning")
        return redirect(url_for("main.device_manager"))

    if method == "snmpv3":
        if not device.snmp_v3_user:
            flash("SNMPv3 user not configured for this device.", "warning")
            return redirect(url_for("main.device_manager"))
    else:
        if not (device.snmp_secret_id or device.snmp_community_encrypted):
            flash("SNMP community not configured for this device.", "warning")
            return redirect(url_for("main.device_manager"))
        try:
            _ = device.snmp_community
        except Exception as exc:
            current_app.logger.warning(
                "SNMP community decrypt failed for device %s: %s",
                device.id,
                exc,
            )
            flash("SNMP community decrypt failed.", "warning")
            return redirect(url_for("main.device_manager"))

    queued_results = _queue_device_monitoring_jobs(
        device,
        reason_prefix="manual_relearn",
        priority=70,
    )
    if not queued_results or not any(queued_results.values()):
        flash("Database is busy. Please retry the request.", "warning")
    else:
        flash(
            "SNMP re-learn queued. Device details will update when the poller completes.",
            "info",
        )
    return redirect(url_for("main.device_manager"))


@bp.route("/device_manager/snmp_test", methods=["POST"])
def snmp_onboard_test():
    payload = request.get_json(silent=True) or {}
    ip_address = (payload.get("ip_address") or "").strip()
    community = (payload.get("snmp_community") or "").strip()
    port = _parse_snmp_port(str(payload.get("snmp_port") or "").strip())
    snmp_mode = (payload.get("snmp_mode") or "snmpv3").strip().lower()
    if snmp_mode not in {"snmpv2", "snmpv3"}:
        snmp_mode = "snmpv3"
    v3_user = (payload.get("snmp_v3_user") or "").strip() or None
    v3_auth_protocol = (payload.get("snmp_v3_auth_protocol") or "").strip().lower()
    v3_auth_key = (payload.get("snmp_v3_auth_key") or "").strip() or None
    v3_priv_protocol = (payload.get("snmp_v3_priv_protocol") or "").strip().lower()
    v3_priv_key = (payload.get("snmp_v3_priv_key") or "").strip() or None

    error = _validate_ip_address(ip_address)
    if error:
        return jsonify({"ok": False, "error": error}), 400

    available, error = check_snmp_availability()
    if not available:
        detail = f" ({error})" if error else ""
        return jsonify(
            {"ok": False, "error": f"SNMP is unavailable{detail}."}
        ), 400

    if snmp_mode == "snmpv2":
        if not community:
            return jsonify(
                {"ok": False, "error": "SNMP community is required for testing."}
            ), 400
    else:
        v3_error = _validate_snmpv3_credentials_for_onboarding(
            v3_user=v3_user,
            v3_auth_protocol=v3_auth_protocol,
            v3_auth_key=v3_auth_key,
            v3_priv_protocol=v3_priv_protocol,
            v3_priv_key=v3_priv_key,
            operation="testing",
        )
        if v3_error:
            return jsonify({"ok": False, "error": v3_error}), 400

    timeout = int(current_app.config.get("SNMP_TIMEOUT_SECONDS", 1))
    retries = int(current_app.config.get("SNMP_RETRIES", 1))
    mib_dir = current_app.config.get("SNMP_MIB_DIR")
    mib_modules = current_app.config.get("SNMP_MIB_MODULES")
    success, snmp_data, error = fetch_snmp_data(
        ip_address,
        community,
        port=port,
        timeout=timeout,
        retries=retries,
        oids=_SNMP_TEST_OIDS,
        mib_dir=mib_dir,
        mib_modules=mib_modules,
        include_display=True,
        snmp_version="v3" if snmp_mode == "snmpv3" else "v2c",
        v3_user=v3_user,
        v3_auth_key=v3_auth_key,
        v3_auth_protocol=v3_auth_protocol,
        v3_priv_key=v3_priv_key,
        v3_priv_protocol=v3_priv_protocol,
    )
    if not success:
        message = error or "SNMP test failed."
        return jsonify({"ok": False, "error": message}), 400

    return jsonify(
        {
            "ok": True,
            "summary": {
                "sysName": snmp_data.get("sysName"),
                "sysDescr": snmp_data.get("sysDescr"),
            },
        }
    )


@bp.route("/device_manager/snmp_preview", methods=["POST"])
def snmp_onboard_preview():
    payload = request.get_json(silent=True) or {}
    ip_address = (payload.get("ip_address") or "").strip()
    community = (payload.get("snmp_community") or "").strip()
    port = _parse_snmp_port(str(payload.get("snmp_port") or "").strip())
    snmp_mode = (payload.get("snmp_mode") or "snmpv3").strip().lower()
    if snmp_mode not in {"snmpv2", "snmpv3"}:
        snmp_mode = "snmpv3"
    v3_user = (payload.get("snmp_v3_user") or "").strip() or None
    v3_auth_protocol = (payload.get("snmp_v3_auth_protocol") or "").strip().lower()
    v3_auth_key = (payload.get("snmp_v3_auth_key") or "").strip() or None
    v3_priv_protocol = (payload.get("snmp_v3_priv_protocol") or "").strip().lower()
    v3_priv_key = (payload.get("snmp_v3_priv_key") or "").strip() or None

    error = _validate_ip_address(ip_address)
    if error:
        return jsonify({"ok": False, "error": error}), 400

    available, error = check_snmp_availability()
    if not available:
        detail = f" ({error})" if error else ""
        return jsonify(
            {"ok": False, "error": f"SNMP is unavailable{detail}."}
        ), 400

    if snmp_mode == "snmpv2":
        if not community:
            return jsonify(
                {"ok": False, "error": "SNMP community is required for discovery."}
            ), 400
    else:
        v3_error = _validate_snmpv3_credentials_for_onboarding(
            v3_user=v3_user,
            v3_auth_protocol=v3_auth_protocol,
            v3_auth_key=v3_auth_key,
            v3_priv_protocol=v3_priv_protocol,
            v3_priv_key=v3_priv_key,
            operation="discovery",
        )
        if v3_error:
            return jsonify({"ok": False, "error": v3_error}), 400

    success, snmp_data, error = _fetch_onboarding_snmp_data(
        ip_address,
        community,
        port,
        snmp_version="v3" if snmp_mode == "snmpv3" else "v2c",
        v3_user=v3_user,
        v3_auth_key=v3_auth_key,
        v3_auth_protocol=v3_auth_protocol,
        v3_priv_key=v3_priv_key,
        v3_priv_protocol=v3_priv_protocol,
    )
    if not success:
        message = error or "SNMP discovery failed."
        return jsonify({"ok": False, "error": message}), 400

    fields, warnings = _derive_snmp_fields(snmp_data, ip_address=ip_address)
    equipment_type = _guess_equipment_type(snmp_data)

    return jsonify(
        {
            "ok": True,
            "fields": fields,
            "warnings": warnings,
            "equipment_type": equipment_type,
        }
    )


@bp.route("/device_manager/snmp_enroll", methods=["POST"])
def snmp_onboard_enroll():
    ip_address = (
        request.form.get("snmp_ip_address")
        or request.form.get("ip_address")
        or ""
    ).strip()
    community = (request.form.get("snmp_onboard_community") or "").strip()
    port = _parse_snmp_port((request.form.get("snmp_onboard_port") or "").strip())
    snmp_mode = (request.form.get("snmp_onboard_mode") or "snmpv3").strip().lower()
    if snmp_mode not in {"snmpv2", "snmpv3"}:
        snmp_mode = "snmpv3"
    v3_user = (request.form.get("snmp_onboard_v3_user") or "").strip() or None
    v3_auth_protocol = (
        request.form.get("snmp_onboard_v3_auth_protocol") or ""
    ).strip().lower()
    v3_auth_key = (request.form.get("snmp_onboard_v3_auth_key") or "").strip() or None
    v3_priv_protocol = (
        request.form.get("snmp_onboard_v3_priv_protocol") or ""
    ).strip().lower()
    v3_priv_key = (request.form.get("snmp_onboard_v3_priv_key") or "").strip() or None

    error = _validate_ip_address(ip_address)
    if error:
        return jsonify({"ok": False, "error": error}), 400

    available, error = check_snmp_availability()
    if not available:
        detail = f" ({error})" if error else ""
        return jsonify(
            {"ok": False, "error": f"SNMP is unavailable{detail}."}
        ), 400

    if not FERNET_AVAILABLE:
        return jsonify(
            {
                "ok": False,
                "error": "cryptography is required to store SNMP community strings.",
            }
        ), 400

    if snmp_mode == "snmpv2":
        if not community:
            return jsonify(
                {"ok": False, "error": "SNMP community is required to enroll."}
            ), 400
    else:
        v3_error = _validate_snmpv3_credentials_for_onboarding(
            v3_user=v3_user,
            v3_auth_protocol=v3_auth_protocol,
            v3_auth_key=v3_auth_key,
            v3_priv_protocol=v3_priv_protocol,
            v3_priv_key=v3_priv_key,
            operation="enrollment",
        )
        if v3_error:
            return jsonify({"ok": False, "error": v3_error}), 400

    fields = {
        "hostname": _clean_snmp_text(
            request.form.get("snmp_preview_hostname"),
            64,
        ),
        "serial_number": _clean_snmp_safe_text(
            request.form.get("snmp_preview_serial_number"),
            64,
        ),
        "manufacturer": _clean_snmp_safe_text(
            request.form.get("snmp_preview_manufacturer"),
            64,
        ),
        "model": _clean_snmp_safe_text(
            request.form.get("snmp_preview_model"),
            64,
        ),
        "firmware_version": _clean_snmp_safe_text(
            request.form.get("snmp_preview_firmware_version"),
            64,
        ),
        "system_description": _clean_snmp_text(
            request.form.get("snmp_preview_system_description"),
            255,
        ),
        "system_location": _clean_snmp_text(
            request.form.get("snmp_preview_system_location"),
            128,
        ),
        "management_default_gateway": _clean_snmp_ipv4(
            request.form.get("snmp_preview_management_default_gateway")
        ),
    }
    if not fields.get("hostname"):
        return jsonify(
            {
                "ok": False,
                "error": "Run SNMP discovery preview before enrolling the device.",
            }
        ), 400

    form_payload = request.form.to_dict(flat=True)
    form_payload.setdefault("device_type", DEVICE_TYPE_OTHER)
    form_payload.setdefault("status", "Unknown")
    form_payload.setdefault("site_id", "0")
    alive_method = "snmpv3" if snmp_mode == "snmpv3" else "snmpv2"
    form_payload.update(
        {
            "hostname": fields.get("hostname") or "",
            "ip_address": ip_address,
            "serial_number": fields.get("serial_number") or "",
            "manufacturer": fields.get("manufacturer") or "",
            "model": fields.get("model") or "",
            "firmware_version": fields.get("firmware_version") or "",
            "management_default_gateway": fields.get("management_default_gateway")
            or "",
            "alive_check_method": alive_method,
            "snmp_port": str(port),
            "snmp_community": community,
            "snmp_v3_user": v3_user or "",
            "snmp_v3_auth_protocol": v3_auth_protocol or "none",
            "snmp_v3_auth_key": v3_auth_key or "",
            "snmp_v3_priv_protocol": v3_priv_protocol or "none",
            "snmp_v3_priv_key": v3_priv_key or "",
        }
    )

    form = DeviceForm(formdata=MultiDict(form_payload))
    _populate_device_form(form)
    if not form.validate():
        return (
            jsonify(
                {
                    "ok": False,
                    "error": "Device not added. Resolve the highlighted fields.",
                    "field_errors": form.errors,
                }
            ),
            400,
        )

    device = Device(
        hostname="",
        ip_address="",
        serial_number=None,
        firmware_version=None,
        management_vlan=None,
        managament_ip="",
        managagement_subnet=None,
        management_default_gateway=None,
        model=None,
        manufacturer=None,
        created_at=datetime.utcnow(),
        last_updated=datetime.utcnow(),
        enrollment_source="snmp",
        enrollment_completed=True,
    )
    _apply_device_form(device, form)
    device.system_description = fields.get("system_description")
    device.system_location = fields.get("system_location")

    conflicts = _find_device_conflicts(device)
    if conflicts:
        return (
            jsonify(
                {
                    "ok": False,
                    "error": "Device not added. Resolve the highlighted fields.",
                    "field_errors": {field: message for field, message in conflicts},
                }
            ),
            400,
        )

    db.session.add(device)

    try:
        db.session.commit()
    except OperationalError:
        db.session.rollback()
        return (
            jsonify(
                {
                    "ok": False,
                    "error": "Database is busy. Please retry adding the device in a moment.",
                }
            ),
            400,
        )
    except IntegrityError:
        db.session.rollback()
        return (
            jsonify(
                {
                    "ok": False,
                    "error": "Device not added. A device with the same hostname, IP, or serial already exists.",
                }
            ),
            400,
        )

    _sync_ipam_assignment(device.ip_address, device.hostname)

    queued_results = _queue_device_monitoring_jobs(
        device,
        reason_prefix="onboarding",
        priority=100,
    )
    queued = any(queued_results.values()) if queued_results else False
    if not queued:
        current_app.logger.warning(
            "Failed to queue immediate onboarding monitoring jobs for device %s.",
            device.id,
        )

    return jsonify(
        {
            "ok": True,
            "queued_poll": queued,
            "queued_tasks": sorted(
                task_key for task_key, task_ok in queued_results.items() if task_ok
            ),
        }
    )


@bp.route("/device_manager/<int:device_id>/snmp", methods=["GET"])
def snmp_data(device_id: int):
    device = Device.query.get_or_404(device_id)
    query = (
        DeviceSnmpSample.query.filter_by(device_id=device.id)
        .order_by(DeviceSnmpSample.collected_at.desc())
    )
    samples: list[DeviceSnmpSample] = []
    batch_size = 500
    max_batches = 20
    offset = 0
    for _ in range(max_batches):
        batch = query.offset(offset).limit(batch_size).all()
        if not batch:
            break
        for sample in batch:
            if _has_snmp_attempt(sample):
                samples.append(sample)
                if len(samples) >= 200:
                    break
        if len(samples) >= 200:
            break
        offset += batch_size
    for sample in samples:
        sample.display_data = _build_snmp_display_payload(sample.data)
        sample.diagnostic_errors = _extract_snmp_diagnostics(sample)
    return render_template(
        "device_snmp_data.html",
        device=device,
        samples=samples,
    )


@bp.route("/device/<int:device_id>", methods=["GET"])
def device_detail(device_id: int):
    device = Device.query.get_or_404(device_id)
    latest_running_config_backup = (
        DeviceConfigBackup.query.filter_by(
            device_id=device.id,
            source_name="running",
            status="completed",
        )
        .order_by(DeviceConfigBackup.collected_at.desc(), DeviceConfigBackup.id.desc())
        .first()
    )

    latency_context = _build_latency_context(device, request.args)
    samples = latency_context["samples"]
    timestamps = latency_context["timestamps"]
    latency_series = latency_context["latency_series"]
    ping_failure_series = latency_context["ping_failure_series"]
    ping_total = latency_context["ping_total"]
    ping_ok = latency_context["ping_ok"]
    ping_expected = latency_context["ping_expected"]
    ping_return_percentage = latency_context["ping_return_percentage"]
    snmp_total = latency_context["snmp_total"]
    snmp_ok = latency_context["snmp_ok"]
    snmp_percentage = latency_context["snmp_percentage"]
    uptime_display = latency_context["uptime_display"]
    range_key = latency_context["range_key"]
    start_raw = latency_context["start_raw"]
    end_raw = latency_context["end_raw"]
    start_value = latency_context["start_value"]
    end_value = latency_context["end_value"]
    has_latency_samples = latency_context["has_latency_samples"]
    latency_refresh_seconds = latency_context["latency_refresh_seconds"]

    monitors = (
        DeviceMonitoredOid.query.filter_by(device_id=device.id)
        .order_by(DeviceMonitoredOid.id.asc())
        .all()
    )
    latest_sample = _select_latest_snmp_sample(device.id)
    latest_walk = (
        DeviceSnmpWalk.query.filter_by(device_id=device.id)
        .order_by(DeviceSnmpWalk.collected_at.desc())
        .first()
    )
    _, walk_values = _extract_walk_mib_data(latest_walk)
    device_summary_snmp, device_summary_manual, device_summary_timestamp = (
        _build_device_summary(device, latest_sample)
    )
    device_registered_display = (
        device.created_at.strftime("%Y-%m-%d %H:%M") if device.created_at else "Unknown"
    )
    ios_version = (
        (device.firmware_version or "").strip()
        or _extract_firmware(device.system_description)
        or "-"
    )
    quick_device_details = [
        {"label": "Hostname", "value": device.hostname or "-"},
        {"label": "IP Address", "value": device.ip_address or "-"},
        {"label": "Device type", "value": device.normalized_device_type},
        {"label": "Device criticality", "value": max(1, min(5, int(device.criticality or 3)))},
        {"label": "Manufacturer", "value": device.manufacturer or "-"},
        {"label": "Model", "value": device.model or "-"},
        {"label": "IOS Version", "value": ios_version},
    ]
    quick_labels = {item["label"].lower() for item in quick_device_details}
    additional_device_details = [
        {"label": "Device registered", "value": device_registered_display}
    ]
    for row in device_summary_manual:
        label = str(row.get("label") or "").strip()
        if not label or label.lower() in quick_labels:
            continue
        value = row.get("value")
        additional_device_details.append(
            {
                "label": label,
                "value": str(value).strip() if value not in (None, "") else "-",
            }
        )
    monitored_data = {}
    if latest_sample and isinstance(latest_sample.data, dict):
        monitored_data = latest_sample.data.get("monitored", {}) or {}

    monitored_rows = []
    for monitor in monitors:
        entry = monitored_data.get(str(monitor.id))
        value = None
        source = None
        if isinstance(entry, dict):
            value = entry.get("display")
            if value is None:
                value = entry.get("value")
            if value is None:
                value = entry.get("raw")
            source = "poll"
        if value is None and latest_walk and isinstance(latest_walk.data, dict):
            value = walk_values.get(monitor.oid)
            if value is None:
                value = latest_walk.data.get(monitor.oid)
            if value is not None:
                source = "walk"
        monitored_rows.append(
            {
                "id": monitor.id,
                "oid": monitor.oid,
                "label": monitor.label or monitor.oid,
                "metric": monitor.metric,
                "data_type": monitor.data_type,
                "unit": monitor.unit,
                "enabled": monitor.enabled,
                "value": value,
                "source": source,
            }
        )

    interface_stale_cutoff = _inventory_stale_cutoff(device)

    interface_rows = []
    any_interface_stale = False
    stale_interface_count = 0
    down_interface_count = 0
    managed_interface_count = 0
    interfaces = (
        DeviceInterface.query.filter_by(device_id=device.id)
        .order_by(DeviceInterface.if_index.asc())
        .all()
    )
    interface_name_map: dict[int, str] = {}
    for interface in interfaces:
        is_monitored = bool(
            True if interface.is_monitored is None else interface.is_monitored
        )
        interface_criticality = max(1, min(5, int(interface.criticality or 3)))
        status_label, status_class = _interface_status(
            interface.admin_status,
            interface.oper_status,
        )
        interface_stale = False
        if interface_stale_cutoff:
            last_polled = interface.last_polled_at
            if last_polled is None or last_polled < interface_stale_cutoff:
                interface_stale = True
        if interface_stale and is_monitored:
            any_interface_stale = True
            stale_interface_count += 1
        if interface_stale:
            status_label = "Unknown"
            status_class = "text-muted"
        if not is_monitored:
            status_class = "text-muted"
            status_label = "Ignored"
        admin_status_label = (
            "Unknown" if interface_stale else _admin_status_label(interface.admin_status)
        )
        oper_status_label = (
            "Unknown" if interface_stale else _oper_status_label(interface.oper_status)
        )
        description = interface.alias
        if not description and interface.neighbors:
            neighbor = interface.neighbors[0]
            parts = [part for part in [neighbor.remote_device_id, neighbor.remote_port] if part]
            if parts:
                description = " - ".join(parts)
        name = interface.name or interface.descr or f"ifIndex {interface.if_index}"
        interface_name_map[interface.if_index] = name
        addresses_display = _format_interface_addresses(interface.addresses)
        utilization_pct = (
            f"{interface.utilization_pct:.1f}%"
            if interface.utilization_pct is not None
            else "-"
        )
        if is_monitored:
            managed_interface_count += 1
        if is_monitored and status_label == "Down":
            down_interface_count += 1
        metrics = [
            {"label": "Interface", "value": name},
            {"label": "Description", "value": description or "-"},
            {"label": "Managed", "value": "Yes" if is_monitored else "No"},
            {"label": "Criticality", "value": str(interface_criticality)},
            {"label": "Admin status", "value": admin_status_label},
            {"label": "Oper status", "value": oper_status_label},
            {"label": "If index", "value": interface.if_index},
            {"label": "If type", "value": interface.if_type or "-"},
            {"label": "MTU", "value": interface.mtu or "-"},
            {"label": "Speed", "value": _format_speed(interface.speed_bps)},
            {"label": "Utilization", "value": utilization_pct},
            {"label": "In bps", "value": _format_bps(interface.in_bps)},
            {"label": "Out bps", "value": _format_bps(interface.out_bps)},
            {"label": "In errors", "value": _format_counter(interface.in_errors)},
            {"label": "Out errors", "value": _format_counter(interface.out_errors)},
            {"label": "In discards", "value": _format_counter(interface.in_discards)},
            {"label": "Out discards", "value": _format_counter(interface.out_discards)},
            {
                "label": "Last polled",
                "value": interface.last_polled_at.strftime("%Y-%m-%d %H:%M")
                if interface.last_polled_at
                else "-",
            },
            {"label": "IP addresses", "value": addresses_display},
        ]
        interface_rows.append(
            {
                "status_label": status_label,
                "status_class": status_class,
                "name": name,
                "description": description or "-",
                "speed": _format_speed(interface.speed_bps),
                "duplex": "-",
                "utilization": _format_utilization(
                    interface.utilization_pct,
                    interface.in_bps,
                    interface.out_bps,
                ),
                "metrics": metrics,
                "if_index": interface.if_index,
                "is_monitored": is_monitored,
                "criticality": interface_criticality,
                "monitoring_url": url_for(
                    "main.update_interface_monitoring",
                    device_id=device.id,
                    if_index=interface.if_index,
                ),
                "history_link": url_for(
                    "main.device_interfaces",
                    device_id=device.id,
                    if_index=interface.if_index,
                ),
                "last_polled": (
                    interface.last_polled_at.strftime("%Y-%m-%d %H:%M")
                    if interface.last_polled_at
                    else "-"
                ),
            }
        )

    route_rows = []
    route_protocols: list[dict[str, str]] = []
    route_protocol_keys: set[str] = set()
    routes = (
        DeviceRoute.query.filter_by(device_id=device.id)
        .order_by(DeviceRoute.destination.asc(), DeviceRoute.prefix_length.asc())
        .all()
    )
    for route in routes:
        interface_label = (
            interface_name_map.get(route.if_index)
            or (f"ifIndex {route.if_index}" if route.if_index is not None else "-")
        )
        protocol_label, protocol_key = _format_route_protocol(route.protocol)
        if protocol_key not in route_protocol_keys and protocol_label not in {"-", "Unknown"}:
            route_protocol_keys.add(protocol_key)
            route_protocols.append({"key": protocol_key, "label": protocol_label})
        route_rows.append(
            {
                "destination": route.destination or "-",
                "mask": route.mask or "-",
                "prefix": f"/{route.prefix_length}"
                if route.prefix_length is not None
                else "-",
                "prefix_length": route.prefix_length,
                "next_hop": route.next_hop or "-",
                "interface": interface_label,
                "protocol": protocol_label,
                "protocol_key": protocol_key,
                "network_cidr": _build_route_network(
                    route.destination,
                    route.prefix_length,
                    route.mask,
                ),
            }
        )
    route_protocols.sort(key=lambda item: item["label"].lower())

    hostname_lookup: dict[str, int] = {}
    for device_id_value, hostname in Device.query.with_entities(
        Device.id, Device.hostname
    ).all():
        if not hostname:
            continue
        cleaned = hostname.strip().lower()
        if not cleaned:
            continue
        hostname_lookup.setdefault(cleaned, device_id_value)
        short = cleaned.split(".")[0]
        if short:
            hostname_lookup.setdefault(short, device_id_value)

    neighbor_rows = []
    neighbors = (
        DeviceInterfaceNeighbor.query.join(DeviceInterface)
        .filter(DeviceInterface.device_id == device.id)
        .order_by(DeviceInterface.if_index.asc(), DeviceInterfaceNeighbor.id.asc())
        .all()
    )
    for neighbor in neighbors:
        local_interface = None
        if neighbor.interface:
            local_interface = (
                neighbor.interface.name
                or neighbor.interface.descr
                or f"ifIndex {neighbor.interface.if_index}"
            )
        candidate_keys: list[str] = []
        remote_device_id = (neighbor.remote_device_id or "").strip()
        if remote_device_id:
            candidate_keys.append(remote_device_id.lower())
            token = remote_device_id.split()[0].split("(")[0].strip().lower()
            if token:
                candidate_keys.append(token)
            short = token.split(".")[0]
            if short:
                candidate_keys.append(short)
        matched_device_id = next(
            (hostname_lookup.get(key) for key in candidate_keys if key in hostname_lookup),
            None,
        )
        neighbor_rows.append(
            {
                "local_interface": local_interface or "-",
                "remote_device_id": remote_device_id or "-",
                "remote_port": neighbor.remote_port or "-",
                "remote_platform": neighbor.remote_platform or "-",
                "remote_capabilities": _format_cdp_capabilities(
                    neighbor.remote_capabilities
                )
                or "-",
                "protocol": neighbor.protocol or "-",
                "link": url_for("main.device_detail", device_id=matched_device_id)
                if matched_device_id
                else None,
            }
        )

    changes_page = _parse_int(request.args.get("changes_page")) or 1
    if changes_page < 1:
        changes_page = 1
    changes_per_page = 5
    changes_query = DeviceChange.query.filter_by(device_id=device.id)
    changes_total = changes_query.count()
    changes_total_pages = (
        (changes_total + changes_per_page - 1) // changes_per_page
        if changes_total
        else 0
    )
    if changes_total_pages and changes_page > changes_total_pages:
        changes_page = changes_total_pages
    changes_offset = (changes_page - 1) * changes_per_page if changes_total_pages else 0
    recent_changes = (
        changes_query.order_by(DeviceChange.changed_at.desc())
        .offset(changes_offset)
        .limit(changes_per_page)
        .all()
    )

    def _build_changes_url(page: int) -> str:
        params = {key: value for key, value in request.args.items() if value}
        if page <= 1:
            params.pop("changes_page", None)
        else:
            params["changes_page"] = str(page)
        return url_for("main.device_detail", device_id=device.id, **params)

    changes_prev_url = (
        _build_changes_url(changes_page - 1) if changes_page > 1 else None
    )
    changes_next_url = (
        _build_changes_url(changes_page + 1)
        if changes_total_pages and changes_page < changes_total_pages
        else None
    )

    site_placement = _build_site_placement(device)
    tracked_interface_count = managed_interface_count
    latency_high_threshold = float(
        current_app.config.get("LATENCY_HIGH_THRESHOLD_MS", 50) or 50
    )
    numeric_latencies = [
        float(value)
        for value in latency_series
        if isinstance(value, (int, float))
    ]
    average_latency_ms = (
        round(sum(numeric_latencies) / len(numeric_latencies), 2)
        if numeric_latencies
        else None
    )
    high_latency_count = sum(
        1 for value in numeric_latencies if value >= latency_high_threshold
    )
    ping_failure_count = sum(1 for failed in ping_failure_series if failed)
    alert_messages: list[str] = []
    if down_interface_count:
        alert_messages.append(f"{down_interface_count} interfaces down")
    if high_latency_count:
        alert_messages.append(
            f"{high_latency_count} high-latency samples (>= {latency_high_threshold:.0f} ms)"
        )
    if ping_failure_count:
        alert_messages.append(f"{ping_failure_count} ping failures")
    if stale_interface_count:
        alert_messages.append(f"{stale_interface_count} stale interface entries")

    recent_script_executions: list[dict[str, object]] = []
    recent_execution_runs = (
        ScriptExecution.query.order_by(ScriptExecution.created_at.desc())
        .limit(200)
        .all()
    )
    for run in recent_execution_runs:
        device_target = None
        for target in run.device_targets if isinstance(run.device_targets, list) else []:
            if not isinstance(target, dict):
                continue
            try:
                target_device_id = int(target.get("device_id"))
            except (TypeError, ValueError):
                continue
            if target_device_id == device.id:
                device_target = target
                break
        if device_target is None:
            continue
        output_summary = run.output_summary if isinstance(run.output_summary, dict) else {}
        result_target = None
        for target in output_summary.get("targets") if isinstance(output_summary.get("targets"), list) else []:
            if not isinstance(target, dict):
                continue
            try:
                target_device_id = int(target.get("device_id"))
            except (TypeError, ValueError):
                continue
            if target_device_id == device.id:
                result_target = target
                break
        result_ok = (
            bool(result_target.get("ok"))
            if isinstance(result_target, dict) and "ok" in result_target
            else None
        )
        overall_status = str(run.status or "unknown").strip().lower()
        if result_ok is True:
            device_status_label = "Completed"
            device_status_class = "text-bg-success"
        elif result_ok is False:
            device_status_label = "Failed"
            device_status_class = "text-bg-danger"
        elif overall_status in {"completed"}:
            device_status_label = "Completed"
            device_status_class = "text-bg-success"
        elif overall_status in {"failed"}:
            device_status_label = "Failed"
            device_status_class = "text-bg-danger"
        elif overall_status in {"archive", "archived"}:
            device_status_label = "Archived"
            device_status_class = "text-bg-dark"
        else:
            device_status_label = overall_status.replace("_", " ").title() or "Unknown"
            device_status_class = "text-bg-secondary"
        recent_script_executions.append(
            {
                "id": run.id,
                "execution_id": run.execution_id,
                "script_name": run.script_name,
                "script_version": run.script_version,
                "created_at": run.created_at,
                "duration_seconds": run.duration_seconds,
                "runtime": run.runtime,
                "exit_code": run.exit_code,
                "status_label": device_status_label,
                "status_class": device_status_class,
                "credential_source": device_target.get("credential_source"),
                "effective_username": device_target.get("effective_username"),
                "message": (
                    str(result_target.get("message") or "").strip()
                    if isinstance(result_target, dict)
                    else ""
                ),
                "command_count": (
                    len(result_target.get("commands"))
                    if isinstance(result_target, dict)
                    and isinstance(result_target.get("commands"), list)
                    else run.command_count
                ),
                "history_link": url_for("main.history", device_id=device.id)
                + f"#history-run-{run.id}",
            }
        )
        if len(recent_script_executions) >= 6:
            break

    return render_template(
        "device_detail.html",
        device=device,
        samples=samples,
        timestamps=timestamps,
        latency_series=latency_series,
        ping_failure_series=ping_failure_series,
        ping_total=ping_total,
        ping_ok=ping_ok,
        ping_expected=ping_expected,
        ping_return_percentage=ping_return_percentage,
        snmp_total=snmp_total,
        snmp_ok=snmp_ok,
        snmp_percentage=snmp_percentage,
        uptime_display=uptime_display,
        monitors=monitored_rows,
        interfaces=interface_rows,
        routes=route_rows,
        route_protocols=route_protocols,
        neighbors=neighbor_rows,
        recent_changes=recent_changes,
        changes_page=changes_page,
        changes_total_pages=changes_total_pages,
        changes_prev_url=changes_prev_url,
        changes_next_url=changes_next_url,
        device_summary_snmp=device_summary_snmp,
        device_summary_manual=device_summary_manual,
        device_summary_timestamp=device_summary_timestamp,
        quick_device_details=quick_device_details,
        additional_device_details=additional_device_details,
        device_registered_display=device_registered_display,
        tracked_interface_count=tracked_interface_count,
        average_latency_ms=average_latency_ms,
        alerts_count=len(alert_messages),
        alert_messages=alert_messages,
        down_interface_count=down_interface_count,
        high_latency_count=high_latency_count,
        ping_failure_count=ping_failure_count,
        stale_interface_count=stale_interface_count,
        has_latency_samples=has_latency_samples,
        latest_walk=latest_walk,
        walk_enabled=current_app.config.get("SNMP_WALK_ENABLED", True),
        can_manage=current_user.is_authenticated and current_user.is_admin,
        range_key=range_key,
        start_raw=start_raw,
        end_raw=end_raw,
        start_value=start_value,
        end_value=end_value,
        latency_high_threshold=latency_high_threshold,
        latency_refresh_seconds=latency_refresh_seconds,
        site_placement=site_placement,
        interfaces_stale=any_interface_stale,
        recent_script_executions=recent_script_executions,
        latest_running_config_backup=latest_running_config_backup,
    )


def _build_device_interfaces_context(
    device: Device,
    args,
) -> dict[str, object]:
    interfaces = (
        DeviceInterface.query.filter_by(device_id=device.id)
        .order_by(DeviceInterface.if_index.asc())
        .all()
    )
    interface_stale_cutoff = _inventory_stale_cutoff(device)
    interface_options = []
    for interface in interfaces:
        is_monitored = bool(
            True if interface.is_monitored is None else interface.is_monitored
        )
        interface_criticality = max(1, min(5, int(interface.criticality or 3)))
        interface_stale = False
        if interface_stale_cutoff:
            last_polled = interface.last_polled_at
            if last_polled is None or last_polled < interface_stale_cutoff:
                interface_stale = True
        name = interface.name or interface.descr or f"ifIndex {interface.if_index}"
        status_label, status_class = _interface_status(
            interface.admin_status,
            interface.oper_status,
        )
        if interface_stale:
            status_label = "Unknown"
            status_class = "text-muted"
        if not is_monitored:
            status_label = "Ignored"
            status_class = "text-muted"
        interface_options.append(
            {
                "if_index": interface.if_index,
                "label": name,
                "status_label": status_label,
                "status_class": status_class,
                "stale": interface_stale,
                "is_monitored": is_monitored,
                "criticality": interface_criticality,
            }
        )

    selected_if_index = _parse_int(args.get("if_index"))
    if not selected_if_index and interfaces:
        selected_if_index = interfaces[0].if_index
    selected_interface = next(
        (iface for iface in interfaces if iface.if_index == selected_if_index),
        None,
    )
    if selected_interface is None and interfaces:
        selected_interface = interfaces[0]
        selected_if_index = selected_interface.if_index

    interface_summary = None
    if selected_interface:
        interface_stale = False
        if interface_stale_cutoff:
            last_polled = selected_interface.last_polled_at
            if last_polled is None or last_polled < interface_stale_cutoff:
                interface_stale = True
        status_label, status_class = _interface_status(
            selected_interface.admin_status,
            selected_interface.oper_status,
        )
        if interface_stale:
            status_label = "Unknown"
            status_class = "text-muted"
        description = selected_interface.alias or selected_interface.descr or "-"
        name = (
            selected_interface.name
            or selected_interface.descr
            or f"ifIndex {selected_interface.if_index}"
        )
        interface_summary = {
            "name": name,
            "description": description,
            "status_label": status_label,
            "status_class": status_class,
            "is_monitored": bool(
                True
                if selected_interface.is_monitored is None
                else selected_interface.is_monitored
            ),
            "criticality": max(1, min(5, int(selected_interface.criticality or 3))),
            "admin_status": "Unknown"
            if interface_stale
            else _admin_status_label(selected_interface.admin_status),
            "oper_status": "Unknown"
            if interface_stale
            else _oper_status_label(selected_interface.oper_status),
            "speed": _format_speed(selected_interface.speed_bps),
            "mtu": selected_interface.mtu or "-",
            "high_speed": f"{selected_interface.high_speed_mbps} Mbps"
            if selected_interface.high_speed_mbps
            else "-",
            "utilization": _format_utilization(
                selected_interface.utilization_pct,
                selected_interface.in_bps,
                selected_interface.out_bps,
            ),
            "in_bps": _format_bps(selected_interface.in_bps),
            "out_bps": _format_bps(selected_interface.out_bps),
            "last_polled": selected_interface.last_polled_at.strftime("%Y-%m-%d %H:%M")
            if selected_interface.last_polled_at
            else "-",
            "ip_addresses": _format_interface_addresses(selected_interface.addresses),
            "if_index": selected_interface.if_index,
            "if_type": selected_interface.if_type or "-",
            "stale": interface_stale,
            "monitoring_url": url_for(
                "main.update_interface_monitoring",
                device_id=device.id,
                if_index=selected_interface.if_index,
            ),
        }

    if selected_if_index and selected_interface:
        history_context = _build_interface_history_context(
            selected_interface.id,
            args,
        )
    else:
        _start, _end, range_key, start_raw, end_raw = _build_time_filter(args)
        history_context = {
            "timestamps": [],
            "in_bps": [],
            "out_bps": [],
            "utilization": [],
            "errors_in": [],
            "errors_out": [],
            "discards_in": [],
            "discards_out": [],
            "availability": [],
            "range_key": range_key,
            "start_value": start_raw,
            "end_value": end_raw,
            "has_samples": False,
            "refresh_seconds": max(
                3,
                int(current_app.config.get("SNMP_SCRAPE_INTERVAL", 30)),
            ),
        }

    return {
        "interfaces": interface_options,
        "selected_interface": interface_summary,
        "selected_if_index": selected_if_index,
        "interface_history": history_context,
        "range_key": history_context.get("range_key"),
        "start_value": history_context.get("start_value"),
        "end_value": history_context.get("end_value"),
        "has_interface_samples": history_context.get("has_samples"),
        "interface_refresh_seconds": history_context.get("refresh_seconds"),
    }


@bp.route("/device/<int:device_id>/interfaces", methods=["GET"])
def device_interfaces(device_id: int):
    device = Device.query.get_or_404(device_id)
    context = _build_device_interfaces_context(device, request.args)

    return render_template(
        "device_interfaces.html",
        device=device,
        **context,
    )


@bp.route("/device/<int:device_id>/interfaces/data", methods=["GET"])
def device_interfaces_data(device_id: int):
    device = Device.query.get_or_404(device_id)
    selected_if_index = _parse_int(request.args.get("if_index"))
    if not selected_if_index:
        return jsonify({"ok": False, "error": "Interface not specified."}), 400
    context = _build_device_interfaces_context(device, request.args)
    if int(context.get("selected_if_index") or 0) != selected_if_index:
        return jsonify({"ok": False, "error": "Interface not found."}), 404
    history_context = cast(dict[str, object], context.get("interface_history") or {})
    return jsonify(
        {
            "ok": True,
            "selected_if_index": context.get("selected_if_index"),
            "selected_interface": context.get("selected_interface"),
            "interfaces": context.get("interfaces", []),
            "timestamps": history_context.get("timestamps", []),
            "throughput_in": history_context.get("in_bps", []),
            "throughput_out": history_context.get("out_bps", []),
            "utilization": history_context.get("utilization", []),
            "errors_in": history_context.get("errors_in", []),
            "errors_out": history_context.get("errors_out", []),
            "discards_in": history_context.get("discards_in", []),
            "discards_out": history_context.get("discards_out", []),
            "availability": history_context.get("availability", []),
            "refresh_seconds": history_context.get("refresh_seconds"),
            "has_samples": history_context.get("has_samples"),
        }
    )


@bp.route(
    "/device/<int:device_id>/interfaces/<int:if_index>/monitoring",
    methods=["POST"],
)
def update_interface_monitoring(device_id: int, if_index: int):
    device = Device.query.get_or_404(device_id)
    interface = DeviceInterface.query.filter_by(
        device_id=device.id,
        if_index=if_index,
    ).first()
    if not interface:
        flash("Interface not found for this device.", "warning")
        return redirect(url_for("main.device_detail", device_id=device.id))

    old_monitored = bool(True if interface.is_monitored is None else interface.is_monitored)
    old_criticality = max(1, min(5, int(interface.criticality or 3)))

    raw_monitored = request.form.get("is_monitored")
    if raw_monitored is None:
        new_monitored = not old_monitored
    else:
        new_monitored = str(raw_monitored).strip().lower() in {
            "1",
            "true",
            "on",
            "yes",
        }

    raw_criticality = request.form.get("criticality")
    parsed_criticality = _parse_int(raw_criticality)
    if parsed_criticality is None:
        new_criticality = old_criticality
    else:
        new_criticality = max(1, min(5, parsed_criticality))

    interface.is_monitored = new_monitored
    interface.criticality = new_criticality

    if old_monitored != new_monitored:
        record_device_change(
            device.id,
            f"interface_{if_index}_is_monitored",
            old_monitored,
            new_monitored,
            "manual",
        )
    if old_criticality != new_criticality:
        record_device_change(
            device.id,
            f"interface_{if_index}_criticality",
            old_criticality,
            new_criticality,
            "manual",
        )

    db.session.commit()
    emit_device_update(device.id, "interface_settings")
    flash("Interface monitoring settings updated.", "success")
    return redirect(url_for("main.device_detail", device_id=device.id))


@bp.route("/device/<int:device_id>/latency", methods=["GET"])
def device_latency(device_id: int):
    device = Device.query.get_or_404(device_id)
    latency_context = _build_latency_context(device, request.args)
    return jsonify(
        {
            "ok": True,
            "timestamps": latency_context["timestamps"],
            "latency_series": latency_context["latency_series"],
            "ping_failure_series": latency_context["ping_failure_series"],
            "has_latency_samples": latency_context["has_latency_samples"],
        }
    )


@bp.route("/device/<int:device_id>/site_assignment", methods=["POST"])
def update_device_site_assignment(device_id: int):
    device = Device.query.get_or_404(device_id)
    site_id = _parse_int(request.form.get("site_id"))
    sublocation_id = _parse_int(request.form.get("sublocation_id"))
    room_id = _parse_int(request.form.get("room_id"))
    rack_id = _parse_int(request.form.get("rack_id"))
    rack_unit_id = _parse_int(request.form.get("rack_unit_id"))
    new_building = (request.form.get("new_building") or "").strip()

    target_element = None
    if new_building:
        if not site_id:
            flash("Select a site before adding a building.", "warning")
            return redirect(url_for("main.device_detail", device_id=device.id))
        existing = SiteElement.query.filter_by(
            site_id=site_id,
            element_type="sublocation",
            name=new_building,
        ).first()
        if existing:
            target_element = existing
        else:
            target_element = SiteElement(
                site_id=site_id,
                parent_id=None,
                name=new_building,
                element_type="sublocation",
            )
            db.session.add(target_element)
            db.session.flush()
    else:
        selection_order = [
            (rack_unit_id, "rack_unit"),
            (rack_id, "rack"),
            (room_id, "room"),
            (sublocation_id, "sublocation"),
        ]
        for candidate_id, expected_type in selection_order:
            if not candidate_id:
                continue
            element = SiteElement.query.get(candidate_id)
            if not element or element.element_type != expected_type:
                flash("Invalid location selection.", "warning")
                return redirect(url_for("main.device_detail", device_id=device.id))
            target_element = element
            break

    if target_element:
        device.site_id = target_element.site_id
        device.site_element_id = target_element.id
        db.session.commit()
        flash("Device location updated.", "success")
        emit_device_update(device.id, "site")
        return redirect(url_for("main.device_detail", device_id=device.id))

    if site_id:
        site = Site.query.get(site_id)
        if not site:
            flash("Selected site not found.", "warning")
            return redirect(url_for("main.device_detail", device_id=device.id))
        device.site_id = site.id
        device.site_element_id = None
        db.session.commit()
        flash("Device site updated.", "success")
        emit_device_update(device.id, "site")
        return redirect(url_for("main.device_detail", device_id=device.id))

    device.site_id = None
    device.site_element_id = None
    db.session.commit()
    flash("Device site cleared.", "success")
    emit_device_update(device.id, "site")
    return redirect(url_for("main.device_detail", device_id=device.id))


@bp.route("/device/<int:device_id>/snmp_walks", methods=["GET"])
def device_snmp_walks(device_id: int):
    device = Device.query.get_or_404(device_id)
    walks = (
        DeviceSnmpWalk.query.filter_by(device_id=device.id)
        .order_by(DeviceSnmpWalk.collected_at.desc())
        .limit(100)
        .all()
    )
    for walk in walks:
        names, values = _extract_walk_mib_data(walk)
        walk.display_data = values or {}
        walk.display_names = names or {}
    return render_template(
        "device_snmp_walks.html",
        device=device,
        walks=walks,
    )


@bp.route("/device/<int:device_id>/snmp_walk", methods=["POST"])
def device_snmp_walk(device_id: int):
    redirect_response = _require_admin()
    if redirect_response:
        return redirect_response
    device = Device.query.get_or_404(device_id)
    if not current_app.config.get("SNMP_WALK_ENABLED", True):
        flash("SNMP walk is disabled in settings.", "warning")
        return redirect(url_for("main.device_detail", device_id=device.id))
    lock = acquire_device_task_lock(device.id, "walk")
    if not lock:
        flash(
            "Device is busy with another SNMP walk task. Please try again shortly.",
            "warning",
        )
        return redirect(url_for("main.device_detail", device_id=device.id))
    commit_ok = True
    try:
        success, _walk, error = run_snmp_walk(device)
        with db_write_lock():
            commit_ok = commit_with_retry(current_app, "manual snmp walk")
    finally:
        release_device_task_lock(lock)
    if not commit_ok:
        flash("Database is busy. Please retry the request.", "warning")
        return redirect(url_for("main.device_detail", device_id=device.id))
    if success:
        flash("SNMP walk completed.", "success")
    else:
        message = error or "SNMP walk failed."
        flash(message, "warning")
    emit_device_update(device.id, "walk")
    return redirect(url_for("main.device_detail", device_id=device.id))


@bp.route("/device/<int:device_id>/snmp_walk/latest", methods=["GET"])
def device_snmp_walk_latest(device_id: int):
    redirect_response = require_admin(response_mode="json")
    if redirect_response:
        return redirect_response
    device = Device.query.get_or_404(device_id)
    walk = (
        DeviceSnmpWalk.query.filter_by(device_id=device.id)
        .order_by(DeviceSnmpWalk.collected_at.desc())
        .first()
    )
    if not walk or not isinstance(walk.data, dict):
        return jsonify({"ok": False, "error": "No SNMP walk data available."}), 404
    mib_names, mib_values = _extract_walk_mib_data(walk)
    aliases = {
        alias.oid: alias.label
        for alias in DeviceOidAlias.query.filter_by(device_id=device.id).all()
    }
    prefix = (request.args.get("prefix") or "").strip()
    limit_raw = (request.args.get("limit") or "").strip()
    limit = int(limit_raw) if limit_raw.isdigit() else 200
    page_raw = (request.args.get("page") or "").strip()
    page = int(page_raw) if page_raw.isdigit() and int(page_raw) > 0 else 1
    offset = (page - 1) * limit if limit else 0
    total_count = len(walk.data)
    filtered_count = 0
    items = []
    for oid, value in walk.data.items():
        if prefix and not oid.startswith(prefix):
            continue
        filtered_count += 1
        if limit and filtered_count <= offset:
            continue
        if limit and len(items) >= limit:
            continue
        items.append(
            {
                "oid": oid,
                "value": mib_values.get(oid, value),
                "name": mib_names.get(oid),
                "alias": aliases.get(oid),
            }
        )
    total_pages = (
        int((filtered_count + limit - 1) / limit) if limit else 1
    )
    truncated = bool(limit and filtered_count > page * limit)
    return jsonify(
        {
            "ok": True,
            "device_id": device.id,
            "collected_at": walk.collected_at.isoformat(),
            "items": items,
            "total_count": total_count,
            "filtered_count": filtered_count,
            "truncated": truncated,
            "page": page,
            "page_size": limit,
            "total_pages": total_pages,
        }
    )


@bp.route("/device/<int:device_id>/monitored_oids", methods=["POST"])
def add_monitored_oid(device_id: int):
    redirect_response = _require_admin()
    if redirect_response:
        return redirect_response
    device = Device.query.get_or_404(device_id)
    oid = (request.form.get("oid") or "").strip()
    if not oid:
        flash("OID is required.", "warning")
        return redirect(url_for("main.device_detail", device_id=device.id))
    label = (request.form.get("label") or "").strip() or None
    metric = (request.form.get("metric") or "generic").strip().lower()
    data_type = (request.form.get("data_type") or "string").strip().lower()
    unit = (request.form.get("unit") or "").strip() or None

    existing = DeviceMonitoredOid.query.filter_by(
        device_id=device.id,
        oid=oid,
        metric=metric,
    ).first()
    if existing:
        flash("OID is already monitored.", "warning")
        return redirect(url_for("main.device_detail", device_id=device.id))

    monitor = DeviceMonitoredOid(
        device_id=device.id,
        oid=oid,
        label=label,
        metric=metric,
        data_type=data_type,
        unit=unit,
    )
    db.session.add(monitor)
    db.session.commit()
    flash("OID added to monitored list.", "success")
    emit_device_update(device.id, "monitored_oid")
    return redirect(url_for("main.device_detail", device_id=device.id))


@bp.route("/device/<int:device_id>/monitored_oids/<int:monitor_id>/delete", methods=["POST"])
def delete_monitored_oid(device_id: int, monitor_id: int):
    redirect_response = _require_admin()
    if redirect_response:
        return redirect_response
    monitor = DeviceMonitoredOid.query.filter_by(
        device_id=device_id,
        id=monitor_id,
    ).first_or_404()
    db.session.delete(monitor)
    db.session.commit()
    flash("OID removed.", "success")
    emit_device_update(device_id, "monitored_oid")
    return redirect(url_for("main.device_detail", device_id=device_id))


@bp.route("/device/<int:device_id>/walk_mode", methods=["POST"])
def update_device_walk_mode(device_id: int):
    redirect_response = _require_admin()
    if redirect_response:
        return redirect_response
    device = Device.query.get_or_404(device_id)
    mode = (request.form.get("walk_mode") or "on_demand").strip().lower()
    if mode == "default":
        device.snmp_walk_mode = None
    elif mode == "on_demand":
        device.snmp_walk_mode = mode
    elif mode in {"daily", "every_poll"}:
        flash("Scheduled SNMP walks are disabled. Use on-demand walks.", "warning")
        return redirect(url_for("main.device_detail", device_id=device.id))
    else:
        flash("Invalid walk mode selection.", "warning")
        return redirect(url_for("main.device_detail", device_id=device.id))
    db.session.commit()
    flash("Walk mode updated.", "success")
    emit_device_update(device.id, "walk_mode")
    return redirect(url_for("main.device_detail", device_id=device.id))


@bp.route("/device/<int:device_id>/oid_alias", methods=["POST"])
def set_oid_alias(device_id: int):
    redirect_response = _require_admin()
    if redirect_response:
        return redirect_response
    device = Device.query.get_or_404(device_id)
    oid = (request.form.get("oid") or "").strip()
    label = (request.form.get("label") or "").strip()
    if not oid:
        flash("OID is required.", "warning")
        return redirect(url_for("main.device_detail", device_id=device.id))

    existing = DeviceOidAlias.query.filter_by(
        device_id=device.id,
        oid=oid,
    ).first()

    if not label:
        if existing:
            db.session.delete(existing)
            db.session.commit()
            flash("OID label removed.", "success")
            emit_device_update(device.id, "oid_alias")
        else:
            flash("No label to remove.", "warning")
        return redirect(url_for("main.device_detail", device_id=device.id))

    if existing:
        existing.label = label
    else:
        alias = DeviceOidAlias(
            device_id=device.id,
            oid=oid,
            label=label,
        )
        db.session.add(alias)
    db.session.commit()
    flash("OID label saved.", "success")
    emit_device_update(device.id, "oid_alias")
    return redirect(url_for("main.device_detail", device_id=device.id))
