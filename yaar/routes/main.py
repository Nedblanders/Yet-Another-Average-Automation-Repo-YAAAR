from collections import defaultdict
from datetime import datetime, timedelta
import difflib
import ipaddress
import json
import math
import os
import platform
import socket
import sys
import threading
import time
from typing import Any

from flask import Response, abort, current_app, flash, jsonify, redirect, render_template, request, url_for
from flask_login import current_user
from sqlalchemy import and_, case, func, or_

from yaar.access_control import execution_enabled_required, get_client_ip, require_admin, require_execution_enabled
from yaar.audit import record_audit_event
from yaar.config_backups import (
    ConfigBackupProfile,
    ConfigBackupSource,
    build_group_key,
    config_text_sha256,
    normalize_captured_config,
    render_backup_filename,
    resolve_config_backup_profile,
    selected_sources_for_scope,
    source_labels,
)
from yaar.execution_sandbox import (
    ExecutionValidationError,
    ExecutionTarget,
    SandboxExecutionRequest,
    SandboxExecutionError,
    configured_sandbox_runtime,
    describe_sandbox_runtime,
    effective_sandbox_runtime,
    launch_sandbox_execution,
    new_execution_id,
    normalize_commands,
)
from yaar.extensions import db, socketio
from yaar.forms import ConfigBackupRunForm
from yaar.health_checks import (
    build_device_ping_snapshot,
    get_ping_status_max_age_seconds,
    mark_interfaces_unknown,
)
from yaar.models import (
    Device,
    DevicePingSample,
    DeviceInterface,
    DeviceConfigBackup,
    Script,
    ScriptExecution,
    DeviceSnmpSample,
    DeviceSnmpWalk,
    IpamAddress,
    IpamNetwork,
    Site,
    User,
    UserNotification,
)
from yaar.ssh_host_keys import enroll_host_key, find_approved_host_key, set_host_key_status
from yaar.socketio_broker import get_socketio_broker_health
from yaar.snmp_scraper import get_polling_status

from yaar.routes import bp

try:  # pragma: no cover - optional dependency
    import psutil  # type: ignore
except ImportError:  # pragma: no cover - optional dependency
    psutil = None

def _is_snmp_sample(sample: DeviceSnmpSample) -> bool:
    if not sample or not isinstance(sample.data, dict):
        return False
    for key in sample.data.keys():
        if key not in {"_meta", "monitored"}:
            return True
    return False


STATUS_ORDER = ("Online", "Warning", "Offline", "Maintenance", "Unknown")
_CISCO_BLOCKED_COMMAND_PREFIXES: tuple[str, ...] = (
    "reload",
    "write erase",
    "erase startup-config",
    "erase nvram:",
    "delete",
    "format",
    "copy tftp",
    "copy ftp",
    "copy scp",
    "copy http",
    "copy https",
    "archive download-sw",
    "boot system",
    "license install",
    "debug",
)
_CISCO_ALLOWED_COMMAND_PREFIXES: tuple[str, ...] = (
    "show",
    "ping",
    "traceroute",
    "terminal length",
    "terminal width",
    "enable",
    "disable",
    "configure terminal",
    "interface",
    "description",
    "switchport",
    "ip address",
    "ipv6 address",
    "shutdown",
    "no shutdown",
    "duplex",
    "speed",
    "mtu",
    "spanning-tree portfast",
    "copy running-config startup-config",
    "write memory",
    "wr",
    "end",
    "exit",
)
_SCRIPT_LAUNCHER_STATE_LOCK = threading.Lock()
_SCRIPT_LAUNCHER_STATE: dict[str, object] = {
    "runtime_connected": None,
    "runtime_message": "Not checked.",
    "runtime_name": effective_sandbox_runtime(),
    "configured_runtime": "docker",
    "docker_connected": None,
    "docker_message": "Not checked.",
    "execution_mode": "dry-run",
    "execution_state": "idle",
    "execution_id": None,
    "execution_script_name": None,
    "updated_at": datetime.utcnow().isoformat() + "Z",
}
_CONFIG_BACKUP_STATE_LOCK = threading.Lock()
_CONFIG_BACKUP_STATE: dict[str, object] = {
    "runtime_connected": None,
    "runtime_message": "Not checked.",
    "runtime_name": effective_sandbox_runtime(),
    "configured_runtime": "docker",
    "execution_state": "idle",
    "execution_id": None,
    "execution_scope": None,
    "target_count": 0,
    "updated_at": datetime.utcnow().isoformat() + "Z",
}


def _normalize_status(status: str | None) -> str:
    normalized = (status or "Unknown").strip() or "Unknown"
    if normalized not in STATUS_ORDER:
        return "Unknown"
    return normalized


def _set_config_backup_state(
    *,
    runtime_connected: bool | None = None,
    runtime_message: str | None = None,
    runtime_name: str | None = None,
    configured_runtime: str | None = None,
    execution_state: str | None = None,
    execution_id: str | None = None,
    execution_scope: str | None = None,
    target_count: int | None = None,
) -> dict[str, object]:
    with _CONFIG_BACKUP_STATE_LOCK:
        if runtime_connected is not None:
            _CONFIG_BACKUP_STATE["runtime_connected"] = runtime_connected
        if runtime_message is not None:
            _CONFIG_BACKUP_STATE["runtime_message"] = runtime_message
        if runtime_name is not None:
            _CONFIG_BACKUP_STATE["runtime_name"] = runtime_name
        if configured_runtime is not None:
            _CONFIG_BACKUP_STATE["configured_runtime"] = configured_runtime
        if execution_state is not None:
            _CONFIG_BACKUP_STATE["execution_state"] = execution_state
        if execution_id is not None:
            _CONFIG_BACKUP_STATE["execution_id"] = execution_id
        if execution_scope is not None:
            _CONFIG_BACKUP_STATE["execution_scope"] = execution_scope
        if target_count is not None:
            _CONFIG_BACKUP_STATE["target_count"] = max(int(target_count), 0)
        _CONFIG_BACKUP_STATE["updated_at"] = datetime.utcnow().isoformat() + "Z"
        payload = dict(_CONFIG_BACKUP_STATE)
    socketio.emit("config_backup_status", payload)
    return payload


def _current_config_backup_state() -> dict[str, object]:
    with _CONFIG_BACKUP_STATE_LOCK:
        return dict(_CONFIG_BACKUP_STATE)


def _emit_config_backup_output(
    *,
    execution_id: str,
    stream: str,
    line: str,
    target: ExecutionTarget | None = None,
) -> None:
    socketio.emit(
        "config_backup_output",
        {
            "execution_id": execution_id,
            "stream": stream,
            "line": line,
            "device_id": target.device_id if target else None,
            "hostname": target.hostname if target else None,
            "host": target.host if target else None,
            "port": target.port if target else None,
            "timestamp": datetime.utcnow().isoformat() + "Z",
        },
    )


def _emit_config_backup_target_status(
    *,
    execution_id: str,
    target: ExecutionTarget,
    status: str,
    message: str | None = None,
) -> None:
    socketio.emit(
        "config_backup_target_status",
        {
            "execution_id": execution_id,
            "device_id": target.device_id,
            "hostname": target.hostname,
            "host": target.host,
            "port": target.port,
            "status": status,
            "message": message or "",
            "timestamp": datetime.utcnow().isoformat() + "Z",
        },
    )


def _count_snmp_samples() -> int:
    query = DeviceSnmpSample.query.order_by(DeviceSnmpSample.collected_at.desc())
    batch_size = 2000
    offset = 0
    count = 0
    while True:
        batch = query.offset(offset).limit(batch_size).all()
        if not batch:
            break
        for sample in batch:
            if _is_snmp_sample(sample):
                count += 1
        offset += batch_size
    return count


def _format_duration(seconds: float | None) -> str | None:
    if seconds is None:
        return None
    seconds = int(seconds)
    days, remainder = divmod(seconds, 86400)
    hours, remainder = divmod(remainder, 3600)
    minutes, seconds = divmod(remainder, 60)
    if days:
        return f"{days}d {hours:02d}:{minutes:02d}:{seconds:02d}"
    return f"{hours:02d}:{minutes:02d}:{seconds:02d}"


def _get_memory_stats() -> tuple[int | None, int | None, float | None]:
    if psutil:
        mem = psutil.virtual_memory()
        return int(mem.total), int(mem.available), float(mem.percent)

    system = platform.system().lower()
    if system.startswith("win"):
        try:
            import ctypes

            class MemoryStatus(ctypes.Structure):
                _fields_ = [
                    ("length", ctypes.c_ulong),
                    ("memory_load", ctypes.c_ulong),
                    ("total_phys", ctypes.c_ulonglong),
                    ("avail_phys", ctypes.c_ulonglong),
                    ("total_page_file", ctypes.c_ulonglong),
                    ("avail_page_file", ctypes.c_ulonglong),
                    ("total_virtual", ctypes.c_ulonglong),
                    ("avail_virtual", ctypes.c_ulonglong),
                    ("avail_extended_virtual", ctypes.c_ulonglong),
                ]

            status = MemoryStatus()
            status.length = ctypes.sizeof(MemoryStatus)
            if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status)):
                return int(status.total_phys), int(status.avail_phys), float(
                    status.memory_load
                )
        except Exception:
            return None, None, None
    elif hasattr(os, "sysconf"):
        try:
            total = os.sysconf("SC_PHYS_PAGES") * os.sysconf("SC_PAGE_SIZE")
            avail_pages = os.sysconf("SC_AVPHYS_PAGES")
            avail = avail_pages * os.sysconf("SC_PAGE_SIZE")
            used_pct = None
            if total:
                used_pct = ((total - avail) / total) * 100.0
            return int(total), int(avail), used_pct
        except (ValueError, OSError, AttributeError):
            return None, None, None

    return None, None, None


def _get_uptime_seconds() -> float | None:
    if psutil:
        return time.time() - psutil.boot_time()

    system = platform.system().lower()
    if system.startswith("win"):
        try:
            import ctypes

            return ctypes.windll.kernel32.GetTickCount64() / 1000.0
        except Exception:
            return None
    if system == "linux":
        try:
            with open("/proc/uptime", "r", encoding="utf-8") as handle:
                content = handle.read().strip().split()
                if content:
                    return float(content[0])
        except (OSError, ValueError):
            return None
    return None


def _get_system_metrics() -> dict[str, object]:
    hostname = platform.node() or socket.gethostname()
    cpu_count = os.cpu_count() or 0
    cpu_percent = None
    load_avg = None
    if psutil:
        try:
            cpu_percent = float(psutil.cpu_percent(interval=0.1))
        except Exception:
            cpu_percent = None
    if hasattr(os, "getloadavg"):
        try:
            load_avg = os.getloadavg()
        except OSError:
            load_avg = None

    mem_total, mem_available, mem_used_pct = _get_memory_stats()
    uptime_seconds = _get_uptime_seconds()

    return {
        "hostname": hostname,
        "platform": platform.platform(),
        "python_version": sys.version.split()[0],
        "cpu_count": cpu_count,
        "cpu_percent": cpu_percent,
        "load_avg": load_avg,
        "mem_total": mem_total,
        "mem_available": mem_available,
        "mem_used_pct": mem_used_pct,
        "uptime": _format_duration(uptime_seconds),
        "captured_at": datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S UTC"),
    }


def _average_ping_latency(limit: int = 500) -> tuple[float | None, int]:
    samples = (
        DevicePingSample.query.order_by(DevicePingSample.collected_at.desc())
        .limit(limit)
        .all()
    )
    latencies: list[float] = []
    for sample in samples:
        latency = sample.latency_ms
        if isinstance(latency, (int, float)):
            latencies.append(float(latency))
    if not latencies:
        return None, 0
    return sum(latencies) / len(latencies), len(latencies)


def _safe_int(value: object, default: int) -> int:
    try:
        return int(value)
    except (TypeError, ValueError):
        return default


def _normalize_criticality(value: object, default: int = 3) -> int:
    try:
        parsed = int(value)
    except (TypeError, ValueError):
        parsed = default
    return max(1, min(5, parsed))


def _criticality_factor(value: object) -> float:
    criticality = _normalize_criticality(value)
    return max(0.5, min(2.0, criticality / 3.0))


def _poll_window_seconds(alive_method: str) -> int:
    ping_window = max(
        1,
        _safe_int(current_app.config.get("PING_POLL_INTERVAL_SECONDS"), 3),
    )
    snmp_window = max(
        1,
        _safe_int(current_app.config.get("SNMP_SCRAPE_INTERVAL"), 30),
    )
    method = (alive_method or "").strip().lower()
    if method in {"snmpv2", "snmpv3"}:
        return max(ping_window, snmp_window)
    return ping_window


def _apply_poller_offline_device_fallback(
    scraper_status: dict[str, object],
    now_utc: datetime,
) -> dict[str, object]:
    ping_loop_running = bool(scraper_status.get("ping_loop_running"))
    snmp_loop_running = bool(scraper_status.get("snmp_loop_running"))
    stale_device_ids: set[int] = set()
    stale_device_names: list[str] = []
    max_stale_age_seconds = 0

    if ping_loop_running:
        return {
            "stale_device_ids": stale_device_ids,
            "stale_device_names": stale_device_names,
            "stale_device_count": 0,
            "max_stale_age_seconds": 0,
        }

    changed = False
    devices = Device.query.order_by(Device.hostname.asc()).all()
    for device in devices:
        method = (device.alive_check_method or "ping").strip().lower()
        if method in {"snmpv2", "snmpv3"} and snmp_loop_running:
            continue
        poll_window_seconds = _poll_window_seconds(method)
        stale_age_seconds: float | None = None
        if device.last_updated:
            stale_age_seconds = (now_utc - device.last_updated).total_seconds()
            if stale_age_seconds <= float(poll_window_seconds):
                continue
        stale_device_ids.add(int(device.id))
        stale_name = (device.hostname or "").strip() or (device.ip_address or "").strip()
        if stale_name:
            stale_device_names.append(stale_name)
        if stale_age_seconds is not None:
            max_stale_age_seconds = max(max_stale_age_seconds, int(stale_age_seconds))
        current_status = _normalize_status(device.status)
        if current_status != "Maintenance" and current_status != "Warning":
            device.status = "Warning"
            changed = True
        if mark_interfaces_unknown(device.id) > 0:
            changed = True

    if changed:
        try:
            db.session.commit()
        except Exception:
            db.session.rollback()
            current_app.logger.exception(
                "Failed to apply stale poller fallback device statuses."
            )

    stale_device_names = sorted(set(stale_device_names), key=str.lower)
    return {
        "stale_device_ids": stale_device_ids,
        "stale_device_names": stale_device_names,
        "stale_device_count": len(stale_device_ids),
        "max_stale_age_seconds": max_stale_age_seconds,
    }


def _read_site_health_scoring_config() -> dict[str, int]:
    status_offline_weight = max(
        0, _safe_int(current_app.config.get("SITE_HEALTH_STATUS_OFFLINE_WEIGHT"), 35)
    )
    status_warning_weight = max(
        0, _safe_int(current_app.config.get("SITE_HEALTH_STATUS_WARNING_WEIGHT"), 22)
    )
    status_unknown_weight = max(
        0, _safe_int(current_app.config.get("SITE_HEALTH_STATUS_UNKNOWN_WEIGHT"), 18)
    )
    status_maintenance_weight = max(
        0, _safe_int(current_app.config.get("SITE_HEALTH_STATUS_MAINTENANCE_WEIGHT"), 10)
    )
    interface_issue_weight = max(
        0, _safe_int(current_app.config.get("SITE_HEALTH_INTERFACE_ISSUE_WEIGHT"), 6)
    )
    latency_issue_weight = max(
        0, _safe_int(current_app.config.get("SITE_HEALTH_LATENCY_ISSUE_WEIGHT"), 8)
    )
    poller_issue_weight = max(
        0, _safe_int(current_app.config.get("SITE_HEALTH_POLLER_ISSUE_WEIGHT"), 30)
    )
    interface_component_cap = max(
        0, _safe_int(current_app.config.get("SITE_HEALTH_INTERFACE_COMPONENT_CAP"), 20)
    )
    latency_component_cap = max(
        0, _safe_int(current_app.config.get("SITE_HEALTH_LATENCY_COMPONENT_CAP"), 20)
    )
    poller_component_cap = max(
        0, _safe_int(current_app.config.get("SITE_HEALTH_POLLER_COMPONENT_CAP"), 20)
    )
    ipam_unmuted_warning_weight = max(
        0,
        _safe_int(
            current_app.config.get("SITE_HEALTH_IPAM_UNMUTED_WARNING_WEIGHT"),
            8,
        ),
    )
    ipam_component_cap = max(
        0, _safe_int(current_app.config.get("SITE_HEALTH_IPAM_COMPONENT_CAP"), 25)
    )
    warning_threshold = min(
        100, max(0, _safe_int(current_app.config.get("SITE_HEALTH_WARNING_THRESHOLD"), 30))
    )
    elevated_threshold = min(
        100,
        max(
            warning_threshold,
            _safe_int(current_app.config.get("SITE_HEALTH_ELEVATED_THRESHOLD"), 55),
        ),
    )
    critical_threshold = min(
        100,
        max(
            elevated_threshold,
            _safe_int(current_app.config.get("SITE_HEALTH_CRITICAL_THRESHOLD"), 80),
        ),
    )
    return {
        "status_offline_weight": status_offline_weight,
        "status_warning_weight": status_warning_weight,
        "status_unknown_weight": status_unknown_weight,
        "status_maintenance_weight": status_maintenance_weight,
        "interface_issue_weight": interface_issue_weight,
        "latency_issue_weight": latency_issue_weight,
        "poller_issue_weight": poller_issue_weight,
        "interface_component_cap": interface_component_cap,
        "latency_component_cap": latency_component_cap,
        "poller_component_cap": poller_component_cap,
        "ipam_unmuted_warning_weight": ipam_unmuted_warning_weight,
        "ipam_component_cap": ipam_component_cap,
        "warning_threshold": warning_threshold,
        "elevated_threshold": elevated_threshold,
        "critical_threshold": critical_threshold,
    }


def _build_dashboard_data() -> dict[str, object]:
    now_utc = datetime.utcnow()
    warning_window_hours = 24
    warning_window_start = now_utc - timedelta(hours=warning_window_hours)
    health_scoring = _read_site_health_scoring_config()
    scraper_status = get_polling_status()
    stale_fallback = _apply_poller_offline_device_fallback(scraper_status, now_utc)

    device_rows = (
        Device.query.with_entities(
            Device.id,
            Device.hostname,
            Device.ip_address,
            Device.status,
            Device.criticality,
            Device.site_id,
            Device.alive_check_method,
        )
        .order_by(Device.hostname)
        .all()
    )
    device_count = len(device_rows)
    snmp_device_count = sum(
        1
        for device in device_rows
        if (device.alive_check_method or "").lower() in {"snmpv2", "snmpv3"}
    )
    snmp_sample_count = _count_snmp_samples()
    snmp_walk_count = DeviceSnmpWalk.query.count()
    snmp_total = snmp_sample_count + snmp_walk_count
    snmp_max_records = int(current_app.config.get("SNMP_MAX_RECORDS", 0))
    snmp_remaining = (
        max(snmp_max_records - snmp_total, 0)
        if snmp_max_records > 0
        else None
    )
    snmp_percent = (
        (snmp_total / snmp_max_records) * 100.0
        if snmp_max_records > 0
        else None
    )
    snmp_alert = None
    if snmp_percent is not None:
        if snmp_percent >= 100:
            snmp_alert = "danger"
        elif snmp_percent >= 90:
            snmp_alert = "warning"

    sites = Site.query.order_by(Site.name).all()
    site_overview: list[dict[str, object]] = []
    site_lookup: dict[int, dict[str, object]] = {}
    for site in sites:
        entry = {
            "site": {
                "id": site.id,
                "name": site.name,
                "location": site.location,
                "address": site.address,
            },
            "device_count": 0,
            "snmp_device_count": 0,
            "status_counts": {status: 0 for status in STATUS_ORDER},
            "status_devices": {status: [] for status in STATUS_ORDER},
            "devices": [],
            "equipment_issues": [],
            "equipment_issue_count": 0,
            "status_issue_count": 0,
            "interface_issue_count": 0,
            "interface_issue_weighted_count": 0.0,
            "managed_interface_total": 0,
            "down_managed_interface_count": 0,
            "latency_issue_count": 0,
            "latency_issue_weighted_count": 0.0,
            "device_criticality_total": 0,
            "impacted_device_count": 0,
            "poller_issue": False,
            "poller_impacted_device_count": 0,
            "poller_issue_summary": None,
            "health_unknown_due_to_poller": False,
            "subnets": [],
            "subnet_count": 0,
            "ipam_warning_total": 0,
            "recent_unmuted_ipam_warnings": [],
            "recent_unmuted_ipam_warning_count": 0,
            "muted_recent_ipam_warning_count": 0,
            "critical_score": 0,
            "risk_score": 0,
            "risk_band": "Stable",
            "status_component": 0,
            "interface_component": 0,
            "latency_component": 0,
            "ipam_component": 0,
            "poller_component": 0,
            "offline_compound_component": 0,
        }
        site_lookup[site.id] = entry
        site_overview.append(entry)

    status_counts = {status: 0 for status in STATUS_ORDER}
    status_devices = {status: [] for status in STATUS_ORDER}
    device_lookup: dict[int, dict[str, object]] = {}
    site_impacted_devices: dict[int, set[int]] = {site.id: set() for site in sites}

    for device in device_rows:
        status = _normalize_status(device.status)
        device_criticality = _normalize_criticality(device.criticality)
        alive_method = (device.alive_check_method or "").strip().lower()
        device_info = {
            "id": device.id,
            "name": device.hostname,
            "ip_address": device.ip_address,
            "status": status,
            "criticality": device_criticality,
            "alive_check_method": alive_method,
            "detail_url": url_for("main.device_detail", device_id=device.id),
        }
        device_lookup[device.id] = {
            "id": device.id,
            "name": device.hostname,
            "site_id": device.site_id,
            "criticality": device_criticality,
            "alive_check_method": alive_method,
            "detail_url": device_info["detail_url"],
        }
        status_counts[status] += 1
        status_devices[status].append(device_info)
        site_entry = site_lookup.get(device.site_id)
        if site_entry:
            site_entry["device_count"] += 1
            site_entry["device_criticality_total"] += device_criticality
            if alive_method in {"snmpv2", "snmpv3"}:
                site_entry["snmp_device_count"] += 1
            site_entry["status_counts"][status] += 1
            site_entry["status_devices"][status].append(device_info)
            site_entry["devices"].append(device_info)
            if status in {"Offline", "Warning", "Maintenance", "Unknown"}:
                site_entry["status_issue_count"] += 1
                impacted = site_impacted_devices.get(device.site_id)
                if impacted is not None:
                    impacted.add(device.id)
                site_entry["equipment_issues"].append(
                    {
                        "kind": "status",
                        "severity": {
                            "Offline": 5,
                            "Warning": 4,
                            "Maintenance": 3,
                            "Unknown": 3,
                        }.get(status, 2),
                        "device_name": device.hostname,
                        "device_id": device.id,
                        "detail_url": device_info["detail_url"],
                        "summary": (
                            f"{device.hostname} Status is {status} "
                            f"(Criticality {device_criticality})"
                        ),
                    }
                )

    if device_lookup:
        monitored_filter = or_(
            DeviceInterface.is_monitored.is_(True),
            DeviceInterface.is_monitored.is_(None),
        )
        interface_rows = (
            db.session.query(
                DeviceInterface.device_id.label("device_id"),
                func.sum(
                    case(
                        (monitored_filter, 1),
                        else_=0,
                    )
                ).label("managed_interfaces"),
                func.sum(
                    case(
                        (
                            and_(
                                monitored_filter,
                                DeviceInterface.admin_status == 1,
                                DeviceInterface.oper_status.in_((2, 6, 7)),
                            ),
                            1,
                        ),
                        else_=0,
                    )
                ).label("down_interfaces"),
                func.sum(
                    case(
                        (
                            and_(
                                monitored_filter,
                                DeviceInterface.admin_status == 1,
                                DeviceInterface.oper_status.in_((2, 6, 7)),
                            ),
                            func.coalesce(DeviceInterface.criticality, 3),
                        ),
                        else_=0,
                    )
                ).label("down_criticality_sum"),
            )
            .filter(DeviceInterface.device_id.in_(tuple(device_lookup.keys())))
            .group_by(DeviceInterface.device_id)
            .all()
        )
        for row in interface_rows:
            down_interfaces = int(row.down_interfaces or 0)
            managed_interfaces = int(row.managed_interfaces or 0)
            if managed_interfaces > 0:
                meta = device_lookup.get(int(row.device_id))
                if not meta:
                    continue
                site_entry = site_lookup.get(int(meta.get("site_id") or 0))
                if not site_entry:
                    continue
                site_entry["managed_interface_total"] += managed_interfaces
            if down_interfaces <= 0 or managed_interfaces <= 0:
                continue
            meta = device_lookup.get(int(row.device_id))
            if not meta:
                continue
            site_entry = site_lookup.get(int(meta.get("site_id") or 0))
            if not site_entry:
                continue
            ratio = down_interfaces / managed_interfaces
            down_criticality_sum = float(row.down_criticality_sum or (down_interfaces * 3))
            weighted_down = (down_criticality_sum / 3.0) * _criticality_factor(
                meta.get("criticality")
            )
            site_entry["interface_issue_count"] += 1
            site_entry["down_managed_interface_count"] += down_interfaces
            site_entry["interface_issue_weighted_count"] += weighted_down
            impacted = site_impacted_devices.get(int(meta.get("site_id") or 0))
            if impacted is not None and meta.get("id"):
                impacted.add(int(meta["id"]))
            site_entry["equipment_issues"].append(
                {
                    "kind": "interfaces",
                    "severity": 5 if ratio >= 0.5 else 4,
                    "device_name": meta.get("name"),
                    "device_id": meta.get("id"),
                    "detail_url": meta.get("detail_url"),
                    "summary": (
                        f"{meta.get('name')} {down_interfaces}/{managed_interfaces} "
                        "Managed interfaces in the Down State"
                    ),
                    "down_interfaces": down_interfaces,
                    "total_interfaces": managed_interfaces,
                }
            )

    latency_threshold = _safe_int(current_app.config.get("LATENCY_HIGH_THRESHOLD_MS"), 0)
    ping_meta_max_age = get_ping_status_max_age_seconds(current_app.config)

    if device_lookup and latency_threshold > 0:
        for device in device_rows:
            ping_state = build_device_ping_snapshot(
                device,
                max_age_seconds=ping_meta_max_age,
                now=now_utc,
            )
            if ping_state.success is not True:
                continue
            if not isinstance(ping_state.latency_ms, (int, float)):
                continue
            if float(ping_state.latency_ms) <= float(latency_threshold):
                continue
            meta = device_lookup.get(int(device.id))
            if not meta:
                continue
            site_id = int(meta.get("site_id") or 0)
            site_entry = site_lookup.get(site_id)
            if not site_entry:
                continue
            site_entry["latency_issue_count"] += 1
            site_entry["latency_issue_weighted_count"] += _criticality_factor(
                meta.get("criticality")
            )
            impacted = site_impacted_devices.get(site_id)
            if impacted is not None:
                impacted.add(int(device.id))
            site_entry["equipment_issues"].append(
                {
                    "kind": "latency",
                    "severity": 3,
                    "device_name": meta.get("name"),
                    "device_id": meta.get("id"),
                    "detail_url": meta.get("detail_url"),
                    "summary": (
                        f"{meta.get('name')} high latency "
                        f"({round(float(ping_state.latency_ms), 1)} ms)"
                    ),
                    "latency_ms": float(ping_state.latency_ms),
                }
            )

    def _cidr_sort_key(cidr: str | None) -> tuple[int, int, int, str]:
        text = str(cidr or "").strip()
        try:
            parsed = ipaddress.ip_network(text, strict=False)
        except ValueError:
            return (1, 0, 0, text.lower())
        return (0, int(parsed.network_address), int(parsed.prefixlen), text.lower())

    ipam_network_rows = (
        IpamNetwork.query.with_entities(
            IpamNetwork.id,
            IpamNetwork.site_id,
            IpamNetwork.cidr,
            IpamNetwork.vlan,
            IpamNetwork.description,
        )
        .filter(IpamNetwork.site_id.isnot(None))
        .all()
    )
    ipam_network_rows = sorted(
        ipam_network_rows,
        key=lambda item: _cidr_sort_key(item.cidr),
    )
    network_lookup: dict[int, tuple[dict[str, object], dict[str, object]]] = {}
    for network in ipam_network_rows:
        site_entry = site_lookup.get(network.site_id)
        if not site_entry:
            continue
        subnet_payload = {
            "id": network.id,
            "cidr": network.cidr,
            "vlan": network.vlan,
            "description": network.description,
            "warning_total": 0,
            "recent_unmuted_warnings": 0,
            "recent_muted_warnings": 0,
        }
        site_entry["subnets"].append(subnet_payload)
        site_entry["subnet_count"] += 1
        network_lookup[network.id] = (site_entry, subnet_payload)

    if network_lookup:
        warning_rows = (
            IpamAddress.query.with_entities(
                IpamAddress.id,
                IpamAddress.network_id,
                IpamAddress.ip_address,
                IpamAddress.hostname,
                IpamAddress.last_ping_response_at,
                IpamAddress.updated_at,
                IpamAddress.warning_muted_at,
                IpamAddress.warning_muted_by_id,
            )
            .filter(
                IpamAddress.status == "warning",
                IpamAddress.network_id.in_(tuple(network_lookup.keys())),
            )
            .all()
        )
        ipam_url = url_for("main.ipam_manager")
        for row in warning_rows:
            lookup = network_lookup.get(int(row.network_id))
            if not lookup:
                continue
            site_entry, subnet = lookup
            subnet["warning_total"] += 1
            site_entry["ipam_warning_total"] += 1
            last_seen_at = row.last_ping_response_at or row.updated_at
            if not last_seen_at or last_seen_at < warning_window_start:
                continue
            if row.warning_muted_at:
                subnet["recent_muted_warnings"] += 1
                site_entry["muted_recent_ipam_warning_count"] += 1
                continue
            subnet["recent_unmuted_warnings"] += 1
            site_entry["recent_unmuted_ipam_warning_count"] += 1
            site_entry["recent_unmuted_ipam_warnings"].append(
                {
                    "address_id": int(row.id),
                    "network_id": int(row.network_id),
                    "network_cidr": subnet["cidr"],
                    "ip_address": row.ip_address,
                    "hostname": row.hostname,
                    "last_seen_at": last_seen_at.isoformat(),
                    "ipam_url": ipam_url,
                }
            )

    poller_ping_running = bool(scraper_status.get("ping_loop_running"))
    poller_snmp_running = bool(scraper_status.get("snmp_loop_running"))
    queued_jobs = _safe_int(scraper_status.get("queued_jobs"), 0)
    queue_age_seconds = _safe_int(scraper_status.get("queued_oldest_age_seconds"), 0)
    queue_lag_threshold_seconds = max(
        60,
        _safe_int(current_app.config.get("SNMP_SCRAPE_INTERVAL"), 30) * 3,
    )
    backlog_ratio = 0.0
    if (
        device_count > 0
        and queued_jobs > 0
        and queue_age_seconds >= queue_lag_threshold_seconds
    ):
        backlog_ratio = min(1.0, float(queued_jobs) / float(max(1, device_count)))

    poller_issue_reasons: list[str] = []
    if not poller_ping_running:
        poller_issue_reasons.append("Ping poller loop is not running.")
    if snmp_device_count > 0 and not poller_snmp_running:
        poller_issue_reasons.append("SNMP poller loop is not running.")
    if backlog_ratio > 0:
        poller_issue_reasons.append(
            f"Poll queue backlog is stale ({queue_age_seconds}s oldest queued job)."
        )
    poller_issue = bool(poller_issue_reasons)
    poller_issue_summary = " ".join(poller_issue_reasons) if poller_issue_reasons else None

    status_weight_lookup = {
        "Offline": int(health_scoring["status_offline_weight"]),
        "Warning": int(health_scoring["status_warning_weight"]),
        "Unknown": int(health_scoring["status_unknown_weight"]),
        "Maintenance": int(health_scoring["status_maintenance_weight"]),
        "Online": 0,
    }
    interface_issue_weight = int(health_scoring["interface_issue_weight"])
    latency_issue_weight = int(health_scoring["latency_issue_weight"])
    poller_issue_weight = int(health_scoring["poller_issue_weight"])

    for devices in status_devices.values():
        devices.sort(key=lambda item: (item["name"] or "").lower())
    for entry in site_overview:
        site_id = int(entry["site"]["id"])
        devices = entry["devices"]
        devices.sort(key=lambda item: (item["name"] or "").lower())
        for devices in entry["status_devices"].values():
            devices.sort(key=lambda item: (item["name"] or "").lower())

        impacted = site_impacted_devices.setdefault(site_id, set())
        device_ids = [int(item["id"]) for item in entry["devices"] if item.get("id") is not None]
        snmp_device_ids = [
            int(item["id"])
            for item in entry["devices"]
            if item.get("id") is not None
            and str(item.get("alive_check_method") or "").strip().lower()
            in {"snmpv2", "snmpv3"}
        ]
        poller_impacted_count = 0
        health_unknown_due_to_poller = False
        if poller_issue and device_ids:
            if not poller_ping_running:
                impacted.update(device_ids)
                poller_impacted_count = len(device_ids)
                health_unknown_due_to_poller = len(device_ids) > 0
            elif not poller_snmp_running and snmp_device_ids:
                impacted.update(snmp_device_ids)
                poller_impacted_count = len(snmp_device_ids)
            if backlog_ratio > 0:
                backlog_count = min(
                    len(device_ids),
                    max(1, int(math.ceil(len(device_ids) * backlog_ratio))),
                )
                impacted.update(device_ids[:backlog_count])
                poller_impacted_count = max(poller_impacted_count, backlog_count)
        entry["poller_issue"] = poller_impacted_count > 0
        entry["poller_impacted_device_count"] = poller_impacted_count
        entry["poller_issue_summary"] = (
            poller_issue_summary if poller_impacted_count > 0 else None
        )
        entry["health_unknown_due_to_poller"] = health_unknown_due_to_poller
        if poller_impacted_count > 0 and poller_issue_summary:
            entry["equipment_issues"].append(
                {
                    "kind": "poller",
                    "severity": 5,
                    "device_name": "Poller",
                    "device_id": None,
                    "detail_url": None,
                    "summary": (
                        f"Poller issue impacting {poller_impacted_count} device(s): "
                        f"{poller_issue_summary}"
                    ),
                }
            )

        entry["impacted_device_count"] = len(impacted)
        entry["equipment_issues"].sort(
            key=lambda item: (
                -int(item.get("severity") or 0),
                str(item.get("device_name") or "").lower(),
                str(item.get("kind") or ""),
            )
        )
        entry["equipment_issue_count"] = len(entry["equipment_issues"])
        entry["recent_unmuted_ipam_warnings"].sort(
            key=lambda item: str(item.get("last_seen_at") or ""),
            reverse=True,
        )

        status_pressure = 0.0
        offline_count = 0
        total_criticality_factor = 0.0
        offline_criticality_factor = 0.0
        for device_info in entry["devices"]:
            status = _normalize_status(str(device_info.get("status") or "Unknown"))
            criticality_factor = _criticality_factor(device_info.get("criticality"))
            total_criticality_factor += criticality_factor
            status_weight = status_weight_lookup.get(status, 0)
            if status_weight <= 0:
                if status == "Offline":
                    offline_count += 1
                    offline_criticality_factor += criticality_factor
                continue
            status_pressure += float(status_weight) * criticality_factor
            if status == "Offline":
                offline_count += 1
                offline_criticality_factor += criticality_factor

        device_total = max(1, int(entry["device_count"] or 0))
        status_component = status_pressure / float(device_total)
        offline_compound_component = 0.0
        if offline_count > 0 and total_criticality_factor > 0:
            offline_weighted_ratio = min(
                1.0,
                float(offline_criticality_factor) / float(total_criticality_factor),
            )
            offline_compound_scale = float(status_weight_lookup["Offline"]) * 0.85
            offline_compound_component = min(
                40.0,
                (offline_weighted_ratio ** 1.6) * offline_compound_scale,
            )
        interface_component = min(
            float(int(health_scoring["interface_component_cap"])),
            float(entry["interface_issue_weighted_count"]) * float(interface_issue_weight),
        )
        latency_component = min(
            float(int(health_scoring["latency_component_cap"])),
            float(entry["latency_issue_weighted_count"]) * float(latency_issue_weight),
        )
        ipam_component = min(
            float(int(health_scoring["ipam_component_cap"])),
            float(
                int(entry["recent_unmuted_ipam_warning_count"])
                * int(health_scoring["ipam_unmuted_warning_weight"])
            ),
        )
        poller_component = min(
            float(int(health_scoring["poller_component_cap"])),
            (
                float(poller_impacted_count) / float(device_total)
            )
            * float(poller_issue_weight),
        )
        risk_score = int(
            round(
                min(
                    100.0,
                    max(
                        0.0,
                        status_component
                        + offline_compound_component
                        + interface_component
                        + latency_component
                        + ipam_component
                        + poller_component,
                    ),
                )
            )
        )
        if (
            int(entry["device_count"] or 0) > 0
            and offline_count >= int(entry["device_count"] or 0)
            and not bool(entry.get("health_unknown_due_to_poller"))
        ):
            risk_score = 100

        entry["status_component"] = round(status_component, 2)
        entry["offline_compound_component"] = round(offline_compound_component, 2)
        entry["interface_component"] = round(interface_component, 2)
        entry["latency_component"] = round(latency_component, 2)
        entry["ipam_component"] = round(ipam_component, 2)
        entry["poller_component"] = round(poller_component, 2)
        entry["risk_score"] = risk_score
        entry["critical_score"] = risk_score
        if bool(entry.get("health_unknown_due_to_poller")):
            entry["risk_band"] = "Unknown"
        elif risk_score >= int(health_scoring["critical_threshold"]):
            entry["risk_band"] = "Critical"
        elif risk_score >= int(health_scoring["elevated_threshold"]):
            entry["risk_band"] = "Elevated"
        elif risk_score >= int(health_scoring["warning_threshold"]):
            entry["risk_band"] = "Warning"
        else:
            entry["risk_band"] = "Stable"

    avg_ping_ms, ping_samples = _average_ping_latency()
    system_metrics = _get_system_metrics()

    return {
        "device_count": device_count,
        "snmp_device_count": snmp_device_count,
        "snmp_sample_count": snmp_sample_count,
        "snmp_walk_count": snmp_walk_count,
        "snmp_total": snmp_total,
        "snmp_max_records": snmp_max_records,
        "snmp_remaining": snmp_remaining,
        "snmp_percent": snmp_percent,
        "snmp_alert": snmp_alert,
        "site_count": len(sites),
        "site_attention_count": sum(
            1
            for entry in site_overview
            if (
                entry["risk_score"] >= int(health_scoring["warning_threshold"])
                or str(entry.get("risk_band") or "").strip().lower() == "unknown"
            )
        ),
        "site_recent_ipam_warning_count": sum(
            int(entry["recent_unmuted_ipam_warning_count"]) for entry in site_overview
        ),
        "site_muted_recent_ipam_warning_count": sum(
            int(entry["muted_recent_ipam_warning_count"]) for entry in site_overview
        ),
        "site_impacted_device_count": sum(
            int(entry["impacted_device_count"]) for entry in site_overview
        ),
        "poller_issue": poller_issue,
        "poller_issue_summary": poller_issue_summary,
        "poller_issue_reasons": poller_issue_reasons,
        "poller_stale_device_count": int(stale_fallback["stale_device_count"]),
        "poller_stale_device_names": list(stale_fallback["stale_device_names"]),
        "poller_stale_max_age_seconds": int(stale_fallback["max_stale_age_seconds"]),
        "poller_impacted_device_count": sum(
            int(entry["poller_impacted_device_count"]) for entry in site_overview
        ),
        "site_warning_window_hours": warning_window_hours,
        "site_health_scoring": health_scoring,
        "site_overview_generated_at": now_utc.isoformat(),
        "site_overview": site_overview,
        "status_counts": status_counts,
        "status_devices": status_devices,
        "avg_ping_ms": avg_ping_ms,
        "ping_sample_count": ping_samples,
        "scraper_status": scraper_status,
        "system_metrics": system_metrics,
    }


@bp.route("/")
@bp.route("/home")
def index():
    return render_template("index.html", **_build_dashboard_data())


@bp.route("/site_overview")
def site_overview():
    return render_template(
        "site_overview.html",
        **_build_dashboard_data(),
        **_build_site_backup_overview_context(),
    )


@bp.route("/api/dashboard")
def dashboard_data():
    return jsonify(_build_dashboard_data())


@bp.route("/api/site_overview/ipam_warning/ack", methods=["POST"])
def site_overview_ack_ipam_warning():
    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        payload = {}

    raw_address_id = payload.get("address_id")
    try:
        address_id = int(raw_address_id)
    except (TypeError, ValueError):
        return jsonify({"ok": False, "error": "address_id must be an integer."}), 400
    if address_id <= 0:
        return jsonify({"ok": False, "error": "address_id must be greater than zero."}), 400

    row = IpamAddress.query.get(address_id)
    if not row:
        return jsonify({"ok": False, "error": "IPAM warning entry not found."}), 404
    if (row.status or "").strip().lower() != "warning":
        return jsonify({"ok": False, "error": "The selected entry is not in warning state."}), 400

    now_utc = datetime.utcnow()
    row.warning_muted_at = now_utc
    row.warning_muted_by_id = (
        int(current_user.id) if current_user.is_authenticated else None
    )
    db.session.commit()
    record_audit_event(
        actor_id=current_user.id if current_user.is_authenticated else None,
        event_type="ipam_warning_acknowledged",
        entity_type="ipam_address",
        details={
            "ipam_address_id": row.id,
            "network_id": row.network_id,
            "ip_address": row.ip_address,
            "endpoint": request.endpoint,
            "method": request.method,
            "path": request.path,
        },
        ip_address=get_client_ip(),
    )
    return jsonify(
        {
            "ok": True,
            "address_id": row.id,
            "muted_at": now_utc.isoformat(),
        }
    )


@bp.route("/api/health/broker")
def broker_health():
    health = get_socketio_broker_health(current_app)
    return jsonify(health), 200 if health.get("ok") else 503


def _serialize_script_launcher_script(script: Script) -> dict[str, object] | None:
    comments = script.comments if isinstance(script.comments, dict) else {}
    doc_type = str(comments.get("doc_type") or "").strip().lower()
    if doc_type == "config":
        return None
    wrapper_name = _script_wrapper_name(script)
    if wrapper_name != "cisco":
        return None
    commands_text = script.commands or ""
    commands = normalize_commands(commands_text)
    return {
        "id": script.id,
        "name": script.name,
        "description": script.description or "",
        "category": script.category or "",
        "version": script.version,
        "status": script.status,
        "review_status": script.review_status,
        "approved_for_execution": _is_script_approved_for_execution(script),
        "reviewed_at": script.reviewed_at.isoformat() if script.reviewed_at else None,
        "updated_at": script.updated_at.isoformat() if script.updated_at else None,
        "wrapper_name": wrapper_name,
        "commands_preview": commands_text,
        "command_count": len(commands),
        "line_count": len(commands_text.splitlines()) if commands_text else 0,
    }


def _serialize_script_launcher_device(
    device: Device,
    *,
    ping_summary_max_age: float,
) -> dict[str, object]:
    ping_state = build_device_ping_snapshot(
        device,
        max_age_seconds=ping_summary_max_age,
    )
    if ping_state.online is True:
        connectivity_state = "online"
        connectivity_label = "Online"
    elif ping_state.online is False:
        connectivity_state = "offline"
        connectivity_label = "Offline"
    else:
        connectivity_state = "unknown"
        connectivity_label = "Unknown"
    return {
        "id": device.id,
        "hostname": device.hostname,
        "ip_address": device.ip_address,
        "site": device.site.name if device.site else "Unassigned",
        "status": device.status or "Unknown",
        "manufacturer": device.manufacturer or "",
        "model": device.model or "",
        "script_execution_enabled": bool(device.script_execution_enabled),
        "ssh_username": device.ssh_username or "",
        "has_ssh_password": bool(device.ssh_password_secret_id),
        "connectivity_state": connectivity_state,
        "connectivity_label": connectivity_label,
        "last_ping_success": ping_state.success,
        "last_ping_latency_ms": (
            round(float(ping_state.latency_ms), 2)
            if isinstance(ping_state.latency_ms, (int, float))
            else None
        ),
        "recent_ping_failures": int(ping_state.consecutive_failures or 0),
        "last_ping_result_at": (
            ping_state.last_result_at.isoformat() if ping_state.last_result_at else None
        ),
        "search_text": " ".join(
            part
            for part in (
                device.hostname,
                device.ip_address,
                device.site.name if device.site else "Unassigned",
                device.status,
                connectivity_label,
                device.manufacturer,
                device.model,
            )
            if part
        ).lower(),
    }


@bp.route("/script_launcher")
def script_launcher():
    execution_enabled = bool(
        current_app.config.get("SCRIPT_EXECUTION_ENABLED", False)
    )
    runtime_ok, runtime_message, runtime_name, configured_runtime = (
        _check_execution_runtime()
    )
    runtime_state = _set_script_launcher_state(
        runtime_connected=runtime_ok,
        runtime_message=runtime_message,
        runtime_name=runtime_name,
        configured_runtime=configured_runtime,
        execution_mode=_current_sandbox_mode(),
    )
    all_scripts = Script.query.order_by(Script.updated_at.desc(), Script.name.asc()).all()
    scripts: list[dict[str, object]] = []
    for script in all_scripts:
        serialized = _serialize_script_launcher_script(script)
        if serialized:
            scripts.append(serialized)
    enabled_devices = (
        Device.query.filter_by(script_execution_enabled=True)
        .order_by(Device.hostname.asc())
        .all()
    )
    ping_summary_max_age = get_ping_status_max_age_seconds(current_app.config)
    devices = [
        _serialize_script_launcher_device(
            device,
            ping_summary_max_age=ping_summary_max_age,
        )
        for device in enabled_devices
    ]
    can_manage_devices = bool(
        current_user.is_authenticated and getattr(current_user, "is_admin", False)
    )
    return render_template(
        "script_launcher.html",
        script_execution_enabled=execution_enabled,
        launcher_scripts=scripts,
        launcher_devices=devices,
        launcher_runtime_state=runtime_state,
        launcher_can_toggle_mode=can_manage_devices,
    )


def _current_sandbox_mode() -> str:
    """Return current sandbox execution mode label."""
    return (
        "dry-run"
        if bool(current_app.config.get("SCRIPT_SANDBOX_DRY_RUN", True))
        else "production"
    )


def _to_int_list(raw_values: Any) -> list[int]:
    """Normalize a list of integers from request payload values."""
    if not isinstance(raw_values, list):
        return []
    normalized: list[int] = []
    for value in raw_values:
        try:
            item = int(value)
        except (TypeError, ValueError):
            continue
        if item > 0:
            normalized.append(item)
    return normalized


def _is_cisco_device(device: Device) -> bool:
    """Return True when device metadata identifies Cisco as the vendor."""
    candidates = (
        device.manufacturer,
        device.model,
        device.system_description,
    )
    for value in candidates:
        text = str(value or "").strip().lower()
        if "cisco" in text:
            return True
    return False


def _script_wrapper_name(script: Script) -> str:
    """Return normalized wrapper name from script metadata."""
    comments = script.comments if isinstance(script.comments, dict) else {}
    raw = str(comments.get("execution_wrapper") or "cisco").strip().lower()
    return raw or "cisco"


def _resolve_execution_commands(
    payload: dict[str, Any],
) -> tuple[Script, list[str], str]:
    """Resolve approved script and command lines for execution."""
    script_id = payload.get("script_id")
    try:
        numeric_script_id = int(script_id)
    except (TypeError, ValueError):
        raise ExecutionValidationError("script_id must be an integer.") from None
    script = Script.query.get(numeric_script_id)
    if not script:
        raise ExecutionValidationError("Script not found.")
    if not _is_script_approved_for_execution(script):
        raise ExecutionValidationError(
            "Script is not authorized for execution. It must be enabled and approved by an administrator."
        )
    commands = normalize_commands(script.commands or "")
    if not commands:
        raise ExecutionValidationError("Selected script has no executable commands.")
    # The earlier Cisco allow/block policy proved too restrictive for meaningful
    # automation tasks, so enforcement remains disabled for now. Revisit this in
    # a future version if a less disruptive policy is required.
    wrapper_name = _script_wrapper_name(script)
    if wrapper_name != "cisco":
        raise ExecutionValidationError(
            "Only Cisco-destined scripts are currently supported in the launcher."
        )
    return script, commands, wrapper_name


def _normalize_device_credential_overrides(
    raw_value: Any,
) -> dict[int, dict[str, object]]:
    overrides: dict[int, dict[str, object]] = {}
    items: list[dict[str, Any]] = []
    if isinstance(raw_value, list):
        items = [item for item in raw_value if isinstance(item, dict)]
    elif isinstance(raw_value, dict):
        for key, value in raw_value.items():
            if not isinstance(value, dict):
                continue
            item = dict(value)
            item.setdefault("device_id", key)
            items.append(item)
    for item in items:
        try:
            device_id = int(item.get("device_id"))
        except (TypeError, ValueError):
            continue
        if device_id <= 0:
            continue
        enabled_raw = item.get("enabled", item.get("use_override", True))
        enabled = bool(enabled_raw)
        username = str(item.get("username") or "").strip()
        password = item.get("password")
        overrides[device_id] = {
            "enabled": enabled,
            "username": username,
            "password": str(password) if password is not None else "",
        }
    return overrides


def _resolve_requested_concurrency(
    payload: dict[str, Any],
    *,
    target_count: int,
) -> tuple[str, int]:
    mode = str(payload.get("concurrency_mode") or "").strip().lower()
    limit_value = payload.get("concurrency_limit", payload.get("max_parallel_targets"))
    if target_count <= 0:
        return "all-at-once", 1
    if mode in {"serial", "one-at-a-time", "one_at_a_time", "single"}:
        return "one-at-a-time", 1
    if mode in {"limited", "x-at-a-time", "x_at_a_time", "custom"}:
        try:
            limit = int(limit_value)
        except (TypeError, ValueError):
            raise ExecutionValidationError(
                "Provide a valid concurrency limit for x-at-a-time execution."
            ) from None
        if limit < 1:
            raise ExecutionValidationError("Concurrency limit must be at least 1.")
        return "x-at-a-time", max(1, min(limit, target_count))
    return "all-at-once", max(1, target_count)


def _resolve_execution_targets(
    payload: dict[str, Any],
    *,
    require_host_key_approval: bool,
    actor_id: int | None,
    allow_persist: bool = True,
) -> tuple[list[ExecutionTarget], list[dict[str, object]], int]:
    """Resolve execution targets from either explicit targets or device_ids."""
    del actor_id
    device_ids = _to_int_list(payload.get("device_ids"))
    if not device_ids:
        raise ExecutionValidationError("Select at least one device to execute against.")

    ssh_port = payload.get("ssh_port", 22)
    try:
        target_port = int(ssh_port)
    except (TypeError, ValueError):
        raise ExecutionValidationError("ssh_port must be an integer.") from None
    if target_port < 1 or target_port > 65535:
        raise ExecutionValidationError("ssh_port must be between 1 and 65535.")

    provided_username = str(payload.get("ssh_username") or "").strip() or None
    raw_password = payload.get("ssh_password")
    provided_password = str(raw_password) if raw_password is not None else ""
    device_overrides = _normalize_device_credential_overrides(
        payload.get("device_credentials")
    )
    persist_credentials = bool(payload.get("save_ssh_credentials"))
    should_persist = (
        allow_persist
        and persist_credentials
        and bool(provided_username or provided_password or device_overrides)
    )

    devices = Device.query.filter(Device.id.in_(device_ids)).all()
    devices_by_id = {int(device.id): device for device in devices}
    missing_ids = sorted(device_id for device_id in device_ids if device_id not in devices_by_id)
    if missing_ids:
        missing_rendered = ", ".join(str(item) for item in missing_ids)
        raise ExecutionValidationError(
            f"One or more device_ids were not found: {missing_rendered}."
        )

    resolved: list[ExecutionTarget] = []
    metadata: list[dict[str, object]] = []
    persisted_credentials = 0
    credential_errors: list[str] = []
    for device_id in device_ids:
        device = devices_by_id[device_id]
        override = device_overrides.get(device.id) or {}
        override_enabled = bool(override.get("enabled", True))
        override_username = (
            str(override.get("username") or "").strip() if override_enabled else ""
        )
        override_password = (
            str(override.get("password") or "") if override_enabled else ""
        )
        host = (device.ip_address or "").strip()
        if not host:
            raise ExecutionValidationError(
                f"Device {device_id} has no IP address for SSH execution."
            )
        if not _is_cisco_device(device):
            raise ExecutionValidationError(
                f"Device {device.hostname} is not identified as Cisco and cannot run launcher scripts."
            )
        if not bool(device.script_execution_enabled):
            raise ExecutionValidationError(
                f"Script execution is disabled for {device.hostname}. Ask an administrator to enable it."
            )

        ssh_username = (
            override_username
            or provided_username
            or (device.ssh_username or "").strip()
            or None
        )
        ssh_password = override_password or provided_password or (device.ssh_password or "")
        if not ssh_username or not ssh_password:
            credential_errors.append(device.hostname or host)
            continue

        approved_key = find_approved_host_key(host, target_port)
        resolved.append(
            ExecutionTarget(
                host=host,
                port=target_port,
                device_id=device.id,
                hostname=device.hostname,
                username=ssh_username,
                password=ssh_password,
                host_key_type=approved_key.key_type if approved_key else None,
                host_key_data=approved_key.key_data if approved_key else None,
            )
        )
        metadata.append(
            {
                "device_id": device.id,
                "hostname": device.hostname,
                "ip_address": host,
                "port": target_port,
                "site": device.site.name if device.site else "Unassigned",
                "model": device.model,
                "manufacturer": device.manufacturer,
                "is_cisco": True,
                "script_execution_enabled": bool(device.script_execution_enabled),
                "has_approved_host_key": bool(approved_key),
                "effective_username": ssh_username,
                "credential_source": (
                    "device-override"
                    if override_username or override_password
                    else "global"
                    if provided_username or provided_password
                    else "stored"
                ),
            }
        )
        if should_persist:
            saved_any = False
            if override_username:
                device.ssh_username = override_username
                saved_any = True
            elif provided_username:
                device.ssh_username = provided_username
                saved_any = True
            if override_password:
                device.ssh_password = override_password
                saved_any = True
            elif provided_password:
                device.ssh_password = provided_password
                saved_any = True
            if saved_any:
                persisted_credentials += 1

    if credential_errors:
        rendered = ", ".join(credential_errors)
        raise ExecutionValidationError(
            "Missing SSH credentials for one or more devices. "
            f"Provide credentials before executing: {rendered}."
        )

    if should_persist and persisted_credentials:
        db.session.commit()

    return resolved, metadata, persisted_credentials


def _is_script_approved_for_execution(script: Script) -> bool:
    """Return True only when script is enabled and approved by admin workflow."""
    if (script.status or "").strip().lower() != "enabled":
        return False
    if (script.review_status or "").strip().lower() != "approved":
        return False
    reviewer = script.reviewed_by
    if reviewer and bool(getattr(reviewer, "is_admin", False)):
        return True
    creator = script.creator
    if creator and bool(getattr(creator, "is_admin", False)):
        return True
    return False


def _validate_script_commands_allow_list(
    commands: list[str],
) -> tuple[bool, list[str]]:
    """Validate script commands against a Cisco-focused allow-list policy."""
    blocked_commands: list[str] = []
    for raw_command in commands:
        command = str(raw_command or "").strip()
        if not command:
            continue
        if command.startswith("!") or command.startswith("#"):
            continue
        normalized = " ".join(command.lower().split())
        is_blocked = any(
            normalized == prefix or normalized.startswith(prefix + " ")
            for prefix in _CISCO_BLOCKED_COMMAND_PREFIXES
        )
        if is_blocked:
            blocked_commands.append(command)
            continue
        is_allowed = any(
            normalized == prefix or normalized.startswith(prefix + " ")
            for prefix in _CISCO_ALLOWED_COMMAND_PREFIXES
        )
        if not is_allowed:
            blocked_commands.append(command)
    return len(blocked_commands) == 0, blocked_commands


def _find_unapproved_targets(
    targets: list[ExecutionTarget],
    *,
    require_approval: bool,
) -> list[str]:
    """Return targets without approved SSH host keys when approval is required."""
    if not require_approval:
        return []
    missing: list[str] = []
    for target in targets:
        if target.host_key_type and target.host_key_data:
            continue
        if find_approved_host_key(target.host, target.port):
            continue
        missing.append(f"{target.host}:{target.port}")
    return missing


def _persist_container_learned_host_keys(
    summary_targets: list[dict[str, object]],
    *,
    actor_id: int | None,
) -> int:
    """Persist TOFU-approved host keys learned inside the Docker sandbox."""
    persisted = 0
    for item in summary_targets:
        if not isinstance(item, dict):
            continue
        learned = item.get("learned_host_key")
        if not isinstance(learned, dict):
            continue
        host = str(item.get("host") or "").strip()
        if not host:
            continue
        try:
            port = int(item.get("port") or 22)
        except (TypeError, ValueError):
            port = 22
        key_type = str(learned.get("key_type") or "").strip()
        key_data = str(learned.get("key_data") or "").strip()
        if not key_type or not key_data:
            continue
        try:
            host_key, created = enroll_host_key(
                hostname=host,
                port=port,
                key_type=key_type,
                key_data=key_data,
                source="auto-tofu",
                comment="Auto-learned by script launcher container (host key approval disabled).",
            )
            was_approved = bool(host_key.status == "approved")
            if created:
                db.session.add(host_key)
            set_host_key_status(
                host_key=host_key,
                status="approved",
                actor_id=actor_id,
                comment="Auto-approved from script launcher container (host key approval disabled).",
            )
            db.session.commit()
            if created or not was_approved:
                record_audit_event(
                    actor_id=actor_id,
                    event_type="ssh_host_key_auto_approved",
                    entity_type="ssh_host_key",
                    entity_id=host_key.id,
                    details={
                        "hostname": host_key.hostname,
                        "port": host_key.port,
                        "fingerprint_sha256": host_key.fingerprint_sha256,
                        "source": "script_launcher_container",
                    },
                    ip_address=get_client_ip(),
                )
                persisted += 1
        except Exception:
            db.session.rollback()
            continue
    return persisted


def _current_user_is_admin() -> bool:
    return bool(
        current_user.is_authenticated and getattr(current_user, "is_admin", False)
    )


def _production_execution_guardrail_errors() -> list[str]:
    errors: list[str] = []
    if not bool(current_app.config.get("SCRIPT_SANDBOX_REQUIRE_HOST_KEY_APPROVAL", True)):
        errors.append("Approved SSH host keys must be required for production mode.")
    if not bool(
        current_app.config.get("SCRIPT_SANDBOX_REQUIRE_EXECUTION_APPROVAL", True)
    ):
        errors.append("Execution approval workflow must be enabled for production mode.")
    try:
        output_retention_days = int(
            current_app.config.get("SCRIPT_EXECUTION_OUTPUT_RETENTION_DAYS", 30) or 0
        )
    except (TypeError, ValueError):
        output_retention_days = 0
    if output_retention_days < 1:
        errors.append(
            "Execution-output retention must be set to at least 1 day for production mode."
        )
    return errors


def _execution_requires_approval() -> bool:
    return (
        _current_sandbox_mode() == "production"
        and bool(
            current_app.config.get("SCRIPT_SANDBOX_REQUIRE_EXECUTION_APPROVAL", True)
        )
        and not _current_user_is_admin()
    )


def _payload_uses_transient_execution_credentials(payload: dict[str, Any]) -> bool:
    if str(payload.get("ssh_username") or "").strip():
        return True
    if payload.get("ssh_password") not in (None, ""):
        return True
    if bool(payload.get("save_ssh_credentials")):
        return True
    raw_device_credentials = payload.get("device_credentials")
    if not isinstance(raw_device_credentials, list):
        return False
    for item in raw_device_credentials:
        if not isinstance(item, dict):
            continue
        if bool(item.get("enabled")):
            return True
        if str(item.get("username") or "").strip():
            return True
        if item.get("password") not in (None, ""):
            return True
    return False


def _selected_execution_reviewers(
    reviewer_id_raw: object,
    *,
    requester_id: int | None,
) -> tuple[list[User], User | None]:
    reviewer: User | None = None
    if reviewer_id_raw not in (None, ""):
        try:
            reviewer_id = int(reviewer_id_raw)
        except (TypeError, ValueError):
            raise ExecutionValidationError("reviewer_id must be an integer.") from None
        reviewer = User.query.filter_by(id=reviewer_id, is_admin=True).first()
        if reviewer is None:
            raise ExecutionValidationError(
                "Selected execution reviewer is not an administrator."
            )
        if requester_id is not None and reviewer.id == requester_id:
            raise ExecutionValidationError(
                "Select an administrator other than the requester."
            )
        return [reviewer], reviewer

    reviewers = User.query.filter_by(is_admin=True).order_by(User.id.asc()).all()
    filtered = [
        user for user in reviewers if requester_id is None or int(user.id) != requester_id
    ]
    if not filtered:
        raise ExecutionValidationError(
            "No administrator is available to review this production execution request."
        )
    return filtered, None


def _create_execution_notifications(
    *,
    recipient_ids: list[int],
    script_id: int | None,
    event_type: str,
    payload: dict[str, object],
) -> None:
    seen: set[int] = set()
    for recipient_id in recipient_ids:
        if recipient_id in seen:
            continue
        seen.add(recipient_id)
        db.session.add(
            UserNotification(
                user_id=recipient_id,
                script_id=script_id,
                event_type=event_type,
                payload=payload,
            )
        )


def _build_execution_plan(
    *,
    device_ids: list[int],
    ssh_port: int,
    concurrency_mode: str,
    concurrency_limit: int,
    wrapper_name: str,
    commands: list[str],
) -> dict[str, object]:
    return {
        "device_ids": [int(device_id) for device_id in device_ids],
        "ssh_port": int(ssh_port),
        "concurrency_mode": str(concurrency_mode or "all-at-once"),
        "concurrency_limit": max(1, int(concurrency_limit or 1)),
        "wrapper_name": str(wrapper_name or "cisco").strip().lower() or "cisco",
        "commands": [str(command) for command in commands if str(command).strip()],
    }


def _create_pending_execution_request(
    *,
    execution_id: str,
    script: Script,
    requested_by_id: int | None,
    requested_reviewer: User | None,
    approval_request_message: str | None,
    runtime: str,
    target_metadata: list[dict[str, object]],
    command_count: int,
    execution_plan: dict[str, object],
) -> ScriptExecution:
    now = datetime.utcnow()
    run = ScriptExecution(
        execution_id=execution_id,
        script_id=script.id,
        script_version=script.version,
        script_name=script.name,
        requested_by_id=requested_by_id,
        status="approval_pending",
        target_count=len(target_metadata),
        command_count=command_count,
        runtime=runtime,
        device_targets=target_metadata,
        output_summary=None,
        execution_plan=execution_plan,
        stdout=None,
        stderr=None,
        exit_code=None,
        duration_seconds=None,
        approval_state="pending",
        approval_requested_at=now,
        approval_requested_reviewer_id=requested_reviewer.id if requested_reviewer else None,
        approval_request_message=approval_request_message,
        approval_decided_at=None,
        approval_decided_by_id=None,
        approval_decision_message=None,
        started_at=None,
        completed_at=None,
        created_at=now,
    )
    db.session.add(run)
    db.session.commit()
    return run


def _load_execution_plan(run: ScriptExecution) -> dict[str, object]:
    if isinstance(run.execution_plan, dict):
        return dict(run.execution_plan)
    return {}


def _resolve_execution_targets_from_plan(
    run: ScriptExecution,
    *,
    require_host_key_approval: bool,
) -> tuple[list[ExecutionTarget], list[dict[str, object]], str, int]:
    plan = _load_execution_plan(run)
    device_ids = _to_int_list(plan.get("device_ids"))
    if not device_ids:
        raise ExecutionValidationError(
            "Execution request is missing device targets and cannot be approved."
        )
    plan_payload: dict[str, Any] = {
        "device_ids": device_ids,
        "ssh_port": plan.get("ssh_port", 22),
    }
    targets, target_metadata, _ = _resolve_execution_targets(
        plan_payload,
        require_host_key_approval=require_host_key_approval,
        actor_id=run.requested_by_id,
        allow_persist=False,
    )
    concurrency_mode = str(plan.get("concurrency_mode") or "all-at-once").strip().lower()
    try:
        concurrency_limit = int(plan.get("concurrency_limit") or len(targets) or 1)
    except (TypeError, ValueError):
        concurrency_limit = len(targets) or 1
    if concurrency_mode == "one-at-a-time":
        concurrency_limit = 1
    elif concurrency_mode == "x-at-a-time":
        concurrency_limit = max(1, min(concurrency_limit, len(targets) or 1))
    else:
        concurrency_mode = "all-at-once"
        concurrency_limit = max(1, len(targets) or 1)
    return targets, target_metadata, concurrency_mode, concurrency_limit


def _set_script_launcher_state(
    *,
    runtime_connected: bool | None = None,
    runtime_message: str | None = None,
    runtime_name: str | None = None,
    configured_runtime: str | None = None,
    docker_connected: bool | None = None,
    docker_message: str | None = None,
    execution_mode: str | None = None,
    execution_state: str | None = None,
    execution_id: str | None = None,
    execution_script_name: str | None = None,
) -> dict[str, object]:
    """Update launcher runtime state and emit websocket update."""
    if runtime_connected is None and docker_connected is not None:
        runtime_connected = docker_connected
    if runtime_message is None and docker_message is not None:
        runtime_message = docker_message
    with _SCRIPT_LAUNCHER_STATE_LOCK:
        if runtime_connected is not None:
            _SCRIPT_LAUNCHER_STATE["runtime_connected"] = runtime_connected
            _SCRIPT_LAUNCHER_STATE["docker_connected"] = runtime_connected
        if runtime_message is not None:
            _SCRIPT_LAUNCHER_STATE["runtime_message"] = runtime_message
            _SCRIPT_LAUNCHER_STATE["docker_message"] = runtime_message
        if runtime_name is not None:
            _SCRIPT_LAUNCHER_STATE["runtime_name"] = runtime_name
        if configured_runtime is not None:
            _SCRIPT_LAUNCHER_STATE["configured_runtime"] = configured_runtime
        if docker_connected is not None:
            _SCRIPT_LAUNCHER_STATE["docker_connected"] = docker_connected
        if docker_message is not None:
            _SCRIPT_LAUNCHER_STATE["docker_message"] = docker_message
        if execution_mode is not None:
            _SCRIPT_LAUNCHER_STATE["execution_mode"] = execution_mode
        if execution_state is not None:
            _SCRIPT_LAUNCHER_STATE["execution_state"] = execution_state
        if execution_id is not None:
            _SCRIPT_LAUNCHER_STATE["execution_id"] = execution_id
        if execution_script_name is not None:
            _SCRIPT_LAUNCHER_STATE["execution_script_name"] = execution_script_name
        _SCRIPT_LAUNCHER_STATE["updated_at"] = datetime.utcnow().isoformat() + "Z"
        payload = dict(_SCRIPT_LAUNCHER_STATE)
    socketio.emit("script_execution_status", payload)
    return payload


def _emit_script_execution_output(
    *,
    execution_id: str,
    stream: str,
    line: str,
    target: ExecutionTarget | None = None,
) -> None:
    """Emit line-by-line script execution output to launcher clients."""
    socketio.emit(
        "script_execution_output",
        {
            "execution_id": execution_id,
            "stream": stream,
            "line": line,
            "device_id": target.device_id if target else None,
            "hostname": target.hostname if target else None,
            "host": target.host if target else None,
            "port": target.port if target else None,
            "timestamp": datetime.utcnow().isoformat() + "Z",
        },
    )


def _emit_script_execution_target_status(
    *,
    execution_id: str,
    target: ExecutionTarget,
    status: str,
    message: str | None = None,
) -> None:
    """Emit per-target execution status updates to launcher clients."""
    socketio.emit(
        "script_execution_target_status",
        {
            "execution_id": execution_id,
            "device_id": target.device_id,
            "hostname": target.hostname,
            "host": target.host,
            "port": target.port,
            "status": status,
            "message": message or "",
            "timestamp": datetime.utcnow().isoformat() + "Z",
        },
    )


def _current_script_launcher_state() -> dict[str, object]:
    """Return current script launcher runtime state."""
    with _SCRIPT_LAUNCHER_STATE_LOCK:
        return dict(_SCRIPT_LAUNCHER_STATE)


def _check_execution_runtime(timeout_seconds: int = 2) -> tuple[bool, str, str, str]:
    """Check launcher runtime readiness for the current execution model."""
    return describe_sandbox_runtime(current_app.config, timeout_seconds=timeout_seconds)


def _persist_script_execution(
    *,
    execution_id: str,
    script_id: int | None,
    script_name: str,
    script_version: int | None,
    requested_by_id: int | None,
    status: str,
    targets: list[dict[str, object]],
    command_count: int,
    runtime: str | None,
    stdout: str,
    stderr: str,
    exit_code: int | None,
    duration_seconds: float | None,
    started_at: datetime,
    completed_at: datetime,
    output_summary: dict[str, object] | None = None,
    existing_run: ScriptExecution | None = None,
) -> ScriptExecution:
    """Persist an execution record for history views."""
    run = existing_run or ScriptExecution(
        execution_id=execution_id,
        script_id=script_id,
        script_version=script_version,
        script_name=script_name,
        requested_by_id=requested_by_id,
    )
    run.execution_id = execution_id
    run.script_id = script_id
    run.script_version = script_version
    run.script_name = script_name
    run.requested_by_id = requested_by_id
    run.status = status
    run.target_count = len(targets)
    run.command_count = command_count
    run.runtime = runtime
    run.device_targets = targets
    run.output_summary = output_summary
    run.stdout = stdout
    run.stderr = stderr
    run.exit_code = exit_code
    run.duration_seconds = duration_seconds
    run.started_at = started_at
    run.completed_at = completed_at
    db.session.add(run)
    db.session.commit()
    return run


def _extract_execution_output_summary(stdout: str) -> dict[str, object] | None:
    """Extract structured execution summary from sandbox stdout when available."""
    marker = "__YAAR_RESULT__="
    for line in reversed((stdout or "").splitlines()):
        if not line.startswith(marker):
            continue
        payload = line[len(marker):].strip()
        if not payload:
            continue
        try:
            parsed = json.loads(payload)
        except Exception:
            return None
        if isinstance(parsed, dict):
            return parsed
    return None


def _run_script_execution(
    *,
    execution_id: str,
    script_id: int | None,
    script_name: str,
    script_version: int | None,
    requested_by_id: int | None,
    audit_actor_id: int | None,
    commands: list[str],
    wrapper_name: str,
    targets: list[ExecutionTarget],
    target_metadata: list[dict[str, object]],
    concurrency_mode: str,
    max_concurrency: int,
    existing_run: ScriptExecution | None = None,
    ) -> tuple[dict[str, object], int]:
    _set_script_launcher_state(
        execution_state="running",
        execution_id=execution_id,
        execution_script_name=script_name,
    )
    for target in targets:
        _emit_script_execution_target_status(
            execution_id=execution_id,
            target=target,
            status="queued",
            message="Queued for execution.",
        )
    started_at = datetime.utcnow()
    sandbox_request = SandboxExecutionRequest(
        execution_id=execution_id,
        script_name=script_name,
        commands=commands,
        targets=targets,
        requested_by=requested_by_id,
        wrapper_name=wrapper_name,
        max_concurrency_override=max_concurrency,
    )

    def _stream_handler(
        stream: str,
        line: str,
        target: ExecutionTarget | None,
    ) -> None:
        _emit_script_execution_output(
            execution_id=execution_id,
            stream=stream,
            line=line,
            target=target,
        )

    def _status_handler(
        target: ExecutionTarget,
        status: str,
        message: str | None,
    ) -> None:
        _emit_script_execution_target_status(
            execution_id=execution_id,
            target=target,
            status=status,
            message=message,
        )

    try:
        sandbox_result = launch_sandbox_execution(
            sandbox_request,
            current_app.config,
            output_handler=_stream_handler,
            status_handler=_status_handler,
        )
    except SandboxExecutionError as exc:
        try:
            configured_sandbox_runtime(
                current_app.config.get("SCRIPT_SANDBOX_RUNTIME", "docker")
            )
            persisted_runtime = effective_sandbox_runtime(wrapper_name=wrapper_name)
        except SandboxExecutionError:
            persisted_runtime = (
                str(current_app.config.get("SCRIPT_SANDBOX_RUNTIME", "docker") or "")
                .strip()
                .lower()
                or "docker"
            )
        completed_at = datetime.utcnow()
        _set_script_launcher_state(
            execution_state="failed",
            execution_id=execution_id,
            execution_script_name=script_name,
        )
        for target in targets:
            _emit_script_execution_target_status(
                execution_id=execution_id,
                target=target,
                status="failed",
                message=str(exc),
            )
        _persist_script_execution(
            execution_id=execution_id,
            script_id=script_id,
            script_name=script_name,
            script_version=script_version,
            requested_by_id=requested_by_id,
            status="failed",
            targets=target_metadata,
            command_count=len(commands),
            runtime=persisted_runtime,
            stdout="",
            stderr=str(exc),
            exit_code=None,
            duration_seconds=0.0,
            started_at=started_at,
            completed_at=completed_at,
            output_summary=None,
            existing_run=existing_run,
        )
        record_audit_event(
            actor_id=audit_actor_id,
            event_type="execution_attempt_denied",
            entity_type="script_execution",
            details={
                "reason": "sandbox_unavailable",
                "message": str(exc),
                "execution_id": execution_id,
                "execution_row_id": existing_run.id if existing_run else None,
                "target_count": len(targets),
                "command_count": len(commands),
                "wrapper_name": wrapper_name,
                "endpoint": request.endpoint,
                "method": request.method,
                "path": request.path,
            },
            ip_address=get_client_ip(),
        )
        return {
            "ok": False,
            "error": str(exc),
            "status": "failed",
            "execution_id": execution_id,
            "execution_row_id": existing_run.id if existing_run else None,
            "approval_state": existing_run.approval_state if existing_run else "not_required",
        }, 503

    event_type = "execution_sandbox_started"
    if sandbox_result.ok and not sandbox_result.started:
        event_type = "execution_sandbox_prepared"
    elif not sandbox_result.ok:
        event_type = "execution_sandbox_failed"

    completed_at = datetime.utcnow()
    status = "completed" if sandbox_result.ok else "failed"
    output_summary = _extract_execution_output_summary(sandbox_result.stdout)
    summary_targets = (
        output_summary.get("targets")
        if isinstance(output_summary, dict)
        and isinstance(output_summary.get("targets"), list)
        else []
    )
    auto_approved_host_keys = _persist_container_learned_host_keys(
        summary_targets,
        actor_id=audit_actor_id,
    )
    _set_script_launcher_state(
        execution_state="completed" if sandbox_result.ok else "failed",
        execution_id=sandbox_result.execution_id,
        execution_script_name=script_name,
    )
    _persist_script_execution(
        execution_id=sandbox_result.execution_id,
        script_id=script_id,
        script_name=script_name,
        script_version=script_version,
        requested_by_id=requested_by_id,
        status=status,
        targets=target_metadata,
        command_count=len(commands),
        runtime=sandbox_result.runtime,
        stdout=sandbox_result.stdout,
        stderr=sandbox_result.stderr,
        exit_code=sandbox_result.exit_code,
        duration_seconds=sandbox_result.duration_seconds,
        started_at=started_at,
        completed_at=completed_at,
        output_summary=output_summary,
        existing_run=existing_run,
    )
    record_audit_event(
        actor_id=audit_actor_id,
        event_type=event_type,
        entity_type="script_execution",
        details={
            "execution_id": sandbox_result.execution_id,
            "execution_row_id": existing_run.id if existing_run else None,
            "script_name": script_name,
            "script_id": script_id,
            "script_version": script_version,
            "target_count": len(targets),
            "command_count": len(commands),
            "wrapper_name": wrapper_name,
            "auto_approved_host_keys": auto_approved_host_keys,
            "concurrency_mode": concurrency_mode,
            "max_concurrency": max_concurrency,
            "sandbox_runtime": sandbox_result.runtime,
            "sandbox_started": sandbox_result.started,
            "sandbox_exit_code": sandbox_result.exit_code,
            "duration_seconds": round(sandbox_result.duration_seconds, 4),
        },
        ip_address=get_client_ip(),
    )

    status_code = 202 if sandbox_result.ok else 502
    return (
        {
            "ok": sandbox_result.ok,
            "status": status,
            "execution_id": sandbox_result.execution_id,
            "execution_row_id": existing_run.id if existing_run else None,
            "script_id": script_id,
            "script_name": script_name,
            "script_version": script_version,
            "sandbox_runtime": sandbox_result.runtime,
            "wrapper_name": wrapper_name,
            "execution_started": sandbox_result.started,
            "command_count": len(commands),
            "target_count": len(targets),
            "targets": target_metadata,
            "auto_approved_host_keys": auto_approved_host_keys,
            "concurrency_mode": concurrency_mode,
            "max_concurrency": max_concurrency,
            "duration_seconds": round(sandbox_result.duration_seconds, 4),
            "exit_code": sandbox_result.exit_code,
            "stdout": sandbox_result.stdout,
            "stderr": sandbox_result.stderr,
            "output_summary": output_summary,
            "approval_state": existing_run.approval_state if existing_run else "not_required",
        },
        status_code,
    )


@bp.route("/api/script_launcher/status", methods=["GET"])
@execution_enabled_required(response_mode="json")
def script_launcher_status():
    refresh = (request.args.get("refresh") or "").strip().lower() in {"1", "true", "yes"}
    if refresh:
        runtime_ok, runtime_message, runtime_name, configured_runtime = (
            _check_execution_runtime()
        )
        payload = _set_script_launcher_state(
            runtime_connected=runtime_ok,
            runtime_message=runtime_message,
            runtime_name=runtime_name,
            configured_runtime=configured_runtime,
            execution_mode=_current_sandbox_mode(),
        )
    else:
        payload = _current_script_launcher_state()
        payload["execution_mode"] = _current_sandbox_mode()
    return jsonify({"ok": True, "status": payload})


@bp.route("/api/script_launcher/mode", methods=["POST"])
@execution_enabled_required(response_mode="json")
def script_launcher_mode():
    denial_response = require_admin(response_mode="json")
    if denial_response:
        return denial_response

    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        payload = {}

    requested_mode = str(payload.get("mode") or "").strip().lower()
    if requested_mode in {"dry-run", "dry_run", "dryrun"}:
        dry_run = True
    elif requested_mode in {"production", "prod"}:
        dry_run = False
    elif "dry_run" in payload:
        dry_run = bool(payload.get("dry_run"))
    else:
        return (
            jsonify(
                {
                    "ok": False,
                    "error": "mode must be 'dry-run' or 'production'.",
                }
            ),
            400,
        )

    if not dry_run:
        readiness_errors = _production_execution_guardrail_errors()
        if readiness_errors:
            return (
                jsonify(
                    {
                        "ok": False,
                        "error": "Production mode is blocked until the required safeguards are enabled.",
                        "requirements": readiness_errors,
                    }
                ),
                400,
            )

    current_app.config["SCRIPT_SANDBOX_DRY_RUN"] = dry_run
    mode = _current_sandbox_mode()
    runtime_ok, runtime_message, runtime_name, configured_runtime = (
        _check_execution_runtime()
    )
    payload_out = _set_script_launcher_state(
        runtime_connected=runtime_ok,
        runtime_message=runtime_message,
        runtime_name=runtime_name,
        configured_runtime=configured_runtime,
        execution_mode=mode,
    )
    record_audit_event(
        actor_id=current_user.id if current_user.is_authenticated else None,
        event_type="execution_mode_changed",
        entity_type="script_execution",
        details={
            "mode": mode,
            "dry_run": dry_run,
            "endpoint": request.endpoint,
            "method": request.method,
            "path": request.path,
        },
        ip_address=get_client_ip(),
    )
    return jsonify({"ok": True, "mode": mode, "dry_run": dry_run, "status": payload_out})


@bp.route("/api/script_launcher/device_execution", methods=["POST"])
@execution_enabled_required(response_mode="json")
def script_launcher_device_execution():
    denial_response = require_admin(response_mode="json")
    if denial_response:
        return denial_response

    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        payload = {}

    device_id = payload.get("device_id")
    try:
        numeric_device_id = int(device_id)
    except (TypeError, ValueError):
        return jsonify({"ok": False, "error": "device_id must be an integer."}), 400
    if numeric_device_id <= 0:
        return jsonify({"ok": False, "error": "device_id must be greater than zero."}), 400

    enabled = bool(payload.get("enabled"))
    device = Device.query.get(numeric_device_id)
    if not device:
        return jsonify({"ok": False, "error": "Device not found."}), 404
    if enabled and not _is_cisco_device(device):
        return (
            jsonify(
                {
                    "ok": False,
                    "error": "Only Cisco devices can be enabled for script execution.",
                }
            ),
            400,
        )

    device.script_execution_enabled = enabled
    device.last_updated = datetime.utcnow()
    db.session.commit()

    actor_id = current_user.id if current_user.is_authenticated else None
    record_audit_event(
        actor_id=actor_id,
        event_type="device_script_execution_toggle_updated",
        entity_type="device",
        details={
            "device_id": device.id,
            "hostname": device.hostname,
            "enabled": bool(enabled),
            "endpoint": request.endpoint,
            "method": request.method,
            "path": request.path,
        },
        ip_address=get_client_ip(),
    )
    return jsonify(
        {
            "ok": True,
            "device_id": device.id,
            "enabled": bool(device.script_execution_enabled),
        }
    )


@bp.route("/api/script_launcher/test_credentials", methods=["POST"])
@execution_enabled_required(response_mode="json")
def script_launcher_test_credentials():
    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        payload = {}
    actor_id = current_user.id if current_user.is_authenticated else None
    require_host_key_approval = bool(
        current_app.config.get("SCRIPT_SANDBOX_REQUIRE_HOST_KEY_APPROVAL", True)
    )
    try:
        targets, target_metadata, _updated_credentials = _resolve_execution_targets(
            payload,
            require_host_key_approval=require_host_key_approval,
            actor_id=actor_id,
            allow_persist=False,
        )
    except ExecutionValidationError as exc:
        return jsonify({"ok": False, "error": str(exc)}), 400

    missing_approvals = _find_unapproved_targets(
        targets,
        require_approval=require_host_key_approval,
    )
    if missing_approvals:
        return (
            jsonify(
                {
                    "ok": False,
                    "error": (
                        "Credential test blocked. Approve SSH host keys for all targets "
                        "before validating access."
                    ),
                    "targets": missing_approvals,
                }
            ),
            403,
        )

    sandbox_request = SandboxExecutionRequest(
        execution_id=new_execution_id(),
        script_name="Credential verification",
        commands=[],
        targets=targets,
        requested_by=actor_id,
        wrapper_name="cisco",
        dry_run_override=True,
        max_concurrency_override=max(1, len(targets)),
    )
    try:
        sandbox_result = launch_sandbox_execution(
            sandbox_request,
            current_app.config,
        )
    except SandboxExecutionError as exc:
        return jsonify({"ok": False, "error": str(exc)}), 503

    output_summary = _extract_execution_output_summary(sandbox_result.stdout) or {}
    summary_targets = (
        output_summary.get("targets")
        if isinstance(output_summary.get("targets"), list)
        else []
    )
    auto_approved_host_keys = _persist_container_learned_host_keys(
        summary_targets,
        actor_id=actor_id,
    )
    record_audit_event(
        actor_id=actor_id,
        event_type="execution_credentials_tested",
        entity_type="script_execution",
        details={
            "execution_id": sandbox_request.execution_id,
            "target_count": len(targets),
            "successful_targets": sum(
                1 for item in summary_targets if isinstance(item, dict) and item.get("ok")
            ),
            "failed_targets": sum(
                1 for item in summary_targets if isinstance(item, dict) and not item.get("ok")
            ),
            "auto_approved_host_keys": auto_approved_host_keys,
            "endpoint": request.endpoint,
            "method": request.method,
            "path": request.path,
        },
        ip_address=get_client_ip(),
    )
    return jsonify(
        {
            "ok": sandbox_result.ok,
            "execution_id": sandbox_result.execution_id,
            "target_count": len(targets),
            "targets": target_metadata,
            "stdout": sandbox_result.stdout,
            "stderr": sandbox_result.stderr,
            "output_summary": output_summary,
            "auto_approved_host_keys": auto_approved_host_keys,
            "duration_seconds": round(sandbox_result.duration_seconds, 4),
        }
    )


@bp.route("/api/script_launcher/execute", methods=["POST"])
@execution_enabled_required(response_mode="json")
def script_launcher_execute():
    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        payload = {}
    actor_id = current_user.id if current_user.is_authenticated else None
    if _current_sandbox_mode() == "production":
        readiness_errors = _production_execution_guardrail_errors()
        if readiness_errors:
            return (
                jsonify(
                    {
                        "ok": False,
                        "error": "Production mode is blocked until the required safeguards are enabled.",
                        "requirements": readiness_errors,
                    }
                ),
                400,
            )
    require_host_key_approval = bool(
        current_app.config.get("SCRIPT_SANDBOX_REQUIRE_HOST_KEY_APPROVAL", True)
    )

    requested_execution_id = str(payload.get("execution_id") or "").strip()
    if (
        requested_execution_id
        and len(requested_execution_id) <= 64
        and not ScriptExecution.query.filter_by(
            execution_id=requested_execution_id
        ).first()
    ):
        execution_id = requested_execution_id
    else:
        execution_id = new_execution_id()

    approval_required = _execution_requires_approval()
    if approval_required and actor_id is None:
        return (
            jsonify(
                {
                    "ok": False,
                    "error": "Authentication is required to request production execution approval.",
                }
            ),
            403,
        )
    updated_credentials = 0
    resolved_payload = payload
    try:
        script, commands, wrapper_name = _resolve_execution_commands(payload)
        if approval_required and _payload_uses_transient_execution_credentials(payload):
            raise ExecutionValidationError(
                "Production approval requests must use stored device credentials only. "
                "Clear per-run usernames/passwords before requesting approval."
            )
        if approval_required:
            resolved_payload = {
                "device_ids": payload.get("device_ids"),
                "ssh_port": payload.get("ssh_port", 22),
            }
        targets, target_metadata, updated_credentials = _resolve_execution_targets(
            resolved_payload,
            require_host_key_approval=require_host_key_approval,
            actor_id=actor_id,
            allow_persist=not approval_required,
        )
        concurrency_mode, max_concurrency = _resolve_requested_concurrency(
            payload,
            target_count=len(targets),
        )
    except ExecutionValidationError as exc:
        record_audit_event(
            actor_id=actor_id,
            event_type="execution_attempt_denied",
            entity_type="script_execution",
            details={
                "reason": "validation_failed",
                "message": str(exc),
                "endpoint": request.endpoint,
                "method": request.method,
                "path": request.path,
            },
            ip_address=get_client_ip(),
        )
        return jsonify({"ok": False, "error": str(exc)}), 400

    missing_approvals = _find_unapproved_targets(
        targets,
        require_approval=require_host_key_approval,
    )
    if missing_approvals:
        record_audit_event(
            actor_id=actor_id,
            event_type="execution_attempt_denied",
            entity_type="script_execution",
            details={
                "reason": "host_key_not_approved",
                "targets": missing_approvals,
                "endpoint": request.endpoint,
                "method": request.method,
                "path": request.path,
            },
            ip_address=get_client_ip(),
        )
        return (
            jsonify(
                {
                    "ok": False,
                    "error": (
                        "Execution blocked. Approve SSH host keys for all targets "
                        "before running scripts."
                    ),
                    "targets": missing_approvals,
                }
                ),
            403,
        )

    if approval_required:
        reviewer_id_raw = payload.get("reviewer_id")
        if reviewer_id_raw in (None, ""):
            reviewer_id_raw = payload.get("approval_reviewer_id")
        reviewers, requested_reviewer = _selected_execution_reviewers(
            reviewer_id_raw,
            requester_id=actor_id,
        )
        approval_request_message = str(payload.get("approval_message") or "").strip() or None
        execution_plan = _build_execution_plan(
            device_ids=_to_int_list(payload.get("device_ids")),
            ssh_port=int(payload.get("ssh_port") or 22),
            concurrency_mode=concurrency_mode,
            concurrency_limit=max_concurrency,
            wrapper_name=wrapper_name,
            commands=commands,
        )
        run = _create_pending_execution_request(
            execution_id=execution_id,
            script=script,
            requested_by_id=actor_id,
            requested_reviewer=requested_reviewer,
            approval_request_message=approval_request_message,
            runtime=effective_sandbox_runtime(wrapper_name=wrapper_name),
            target_metadata=target_metadata,
            command_count=len(commands),
            execution_plan=execution_plan,
        )
        _create_execution_notifications(
            recipient_ids=[int(user.id) for user in reviewers if user.id is not None],
            script_id=script.id,
            event_type="execution_approval_request",
            payload={
                "execution_row_id": run.id,
                "execution_id": run.execution_id,
                "script_id": script.id,
                "script_name": script.name,
                "script_version": script.version,
                "requester": current_user.username if current_user.is_authenticated else None,
                "requester_id": actor_id,
                "review_message": approval_request_message,
                "target_count": len(target_metadata),
            },
        )
        db.session.commit()
        record_audit_event(
            actor_id=actor_id,
            event_type="execution_approval_requested",
            entity_type="script_execution",
            entity_id=run.id,
            details={
                "execution_id": run.execution_id,
                "script_id": script.id,
                "script_version": script.version,
                "target_count": len(target_metadata),
                "command_count": len(commands),
                "reviewer_id": requested_reviewer.id if requested_reviewer else None,
            },
            ip_address=get_client_ip(),
        )
        return (
            jsonify(
                {
                    "ok": True,
                    "approval_pending": True,
                    "execution_row_id": run.id,
                    "execution_id": run.execution_id,
                    "script_id": script.id,
                    "script_name": script.name,
                    "script_version": script.version,
                    "status": run.status,
                    "approval_state": run.approval_state,
                    "target_count": len(target_metadata),
                    "command_count": len(commands),
                    "targets": target_metadata,
                }
            ),
            202,
        )

    response_payload, status_code = _run_script_execution(
        execution_id=execution_id,
        script_id=script.id,
        script_name=script.name,
        script_version=script.version,
        requested_by_id=actor_id,
        audit_actor_id=actor_id,
        commands=commands,
        wrapper_name=wrapper_name,
        targets=targets,
        target_metadata=target_metadata,
        concurrency_mode=concurrency_mode,
        max_concurrency=max_concurrency,
    )
    response_payload["updated_credentials"] = updated_credentials
    return jsonify(response_payload), status_code


def _normalize_config_backup_scope(raw_scope: object) -> str:
    scope = str(raw_scope or "").strip().lower() or str(
        current_app.config.get("CONFIG_BACKUP_DEFAULT_SCOPE", "preferred")
    ).strip().lower() or "preferred"
    if scope not in {"preferred", "all_supported"}:
        return "preferred"
    return scope


def _resolve_config_backup_targets(
    device_ids: list[int],
    *,
    require_host_key_approval: bool,
) -> list[dict[str, object]]:
    if not device_ids:
        raise ExecutionValidationError("Select at least one device to back up.")

    devices = Device.query.filter(Device.id.in_(device_ids)).all()
    devices_by_id = {int(device.id): device for device in devices}
    missing_ids = sorted(device_id for device_id in device_ids if device_id not in devices_by_id)
    if missing_ids:
        rendered = ", ".join(str(item) for item in missing_ids)
        raise ExecutionValidationError(f"One or more device_ids were not found: {rendered}.")

    plan_items: list[dict[str, object]] = []
    unsupported: list[str] = []
    missing_credentials: list[str] = []
    missing_addresses: list[str] = []
    offline_devices: list[str] = []
    summary_now = datetime.utcnow()
    for device_id in device_ids:
        device = devices_by_id[device_id]
        host = str(device.ip_address or "").strip()
        if not host:
            missing_addresses.append(device.hostname or str(device.id))
            continue
        status_label = _normalize_status(device.status)
        ping_online = _config_backup_ping_online_state(device, now=summary_now)
        if _config_backup_is_offline(status_label=status_label, ping_online=ping_online):
            offline_devices.append(device.hostname or host)
            continue
        profile = resolve_config_backup_profile(device)
        if profile is None:
            unsupported.append(device.hostname or host)
            continue
        ssh_username = str(device.ssh_username or "").strip()
        ssh_password = device.ssh_password or ""
        if not ssh_username or not ssh_password:
            missing_credentials.append(device.hostname or host)
            continue
        approved_key = find_approved_host_key(host, 22)
        plan_items.append(
            {
                "device": device,
                "profile": profile,
                "target": ExecutionTarget(
                    host=host,
                    port=22,
                    device_id=device.id,
                    hostname=device.hostname,
                    username=ssh_username,
                    password=ssh_password,
                    host_key_type=approved_key.key_type if approved_key else None,
                    host_key_data=approved_key.key_data if approved_key else None,
                ),
                "has_approved_host_key": bool(approved_key),
                "require_host_key_approval": bool(require_host_key_approval),
            }
        )

    errors: list[str] = []
    if unsupported:
        errors.append(
            "No supported multivendor backup profile was found for: "
            + ", ".join(sorted(unsupported))
            + "."
        )
    if missing_credentials:
        errors.append(
            "Missing stored SSH credentials for: " + ", ".join(sorted(missing_credentials)) + "."
        )
    if missing_addresses:
        errors.append(
            "Missing management IP address for: " + ", ".join(sorted(missing_addresses)) + "."
        )
    if offline_devices:
        errors.append(
            "Devices are currently offline and cannot be backed up: "
            + ", ".join(sorted(offline_devices))
            + "."
        )
    if errors:
        raise ExecutionValidationError(" ".join(errors))
    return plan_items


def _group_config_backup_plan(
    plan_items: list[dict[str, object]],
    *,
    scope: str,
) -> list[dict[str, object]]:
    grouped: dict[tuple[str, tuple[str, ...]], dict[str, object]] = {}
    for item in plan_items:
        profile = item.get("profile")
        if not isinstance(profile, ConfigBackupProfile):
            continue
        sources = selected_sources_for_scope(profile, scope)
        commands = [source.command for source in sources]
        key = build_group_key(wrapper_name=profile.wrapper_name, commands=commands)
        group = grouped.get(key)
        if group is None:
            group = {
                "profile": profile,
                "wrapper_name": profile.wrapper_name,
                "sources": sources,
                "commands": commands,
                "items": [],
                "targets": [],
            }
            grouped[key] = group
        group["items"].append({**item, "sources": sources})
        group["targets"].append(item.get("target"))
    return list(grouped.values())


def _latest_completed_config_backup(
    *,
    device_id: int,
    vendor_profile: str,
    source_name: str,
) -> DeviceConfigBackup | None:
    return (
        DeviceConfigBackup.query.filter_by(
            device_id=device_id,
            vendor_profile=vendor_profile,
            source_name=source_name,
            status="completed",
        )
        .order_by(DeviceConfigBackup.collected_at.desc(), DeviceConfigBackup.id.desc())
        .first()
    )


def _persist_config_backup_group_results(
    *,
    batch_id: str,
    execution_id: str,
    group: dict[str, object],
    summary_targets: list[dict[str, object]],
    runtime: str,
    collected_at: datetime,
    actor_id: int | None,
    default_error: str | None = None,
) -> tuple[int, int]:
    profile = group.get("profile")
    if not isinstance(profile, ConfigBackupProfile):
        return 0, 0
    sources = group.get("sources")
    if not isinstance(sources, tuple):
        return 0, 0

    results_by_device: dict[int, dict[str, object]] = {}
    for item in summary_targets:
        if not isinstance(item, dict):
            continue
        try:
            device_id = int(item.get("device_id"))
        except (TypeError, ValueError):
            continue
        results_by_device[device_id] = item

    completed = 0
    failed = 0
    for item in group.get("items", []):
        if not isinstance(item, dict):
            continue
        device = item.get("device")
        target = item.get("target")
        if not isinstance(device, Device) or not isinstance(target, ExecutionTarget):
            continue
        result = results_by_device.get(int(device.id), {})
        command_results = result.get("commands") if isinstance(result.get("commands"), list) else []
        target_ok = bool(result.get("ok"))
        target_error = str(result.get("error") or "").strip()
        target_message = str(result.get("message") or "").strip()

        for index, source in enumerate(sources):
            raw_output = ""
            if index < len(command_results):
                entry = command_results[index]
                if isinstance(entry, dict):
                    raw_output = str(entry.get("output") or "")
            normalized_text = (
                normalize_captured_config(raw_output, command=source.command) if raw_output else ""
            )
            previous = _latest_completed_config_backup(
                device_id=int(device.id),
                vendor_profile=profile.slug,
                source_name=source.name,
            )
            sha256 = config_text_sha256(normalized_text) if normalized_text else None
            row = DeviceConfigBackup(
                batch_id=batch_id,
                execution_id=execution_id,
                device_id=device.id,
                requested_by_id=actor_id,
                status="completed" if normalized_text else "failed",
                vendor_profile=profile.slug,
                wrapper_name=profile.wrapper_name,
                strategy="ssh_cli_pull",
                source_name=source.name,
                source_label=source.label,
                command=source.command,
                runtime=runtime,
                host=target.host,
                port=target.port,
                error=(
                    None
                    if normalized_text
                    else target_error
                    or default_error
                    or f"No output captured for {source.label.lower()}."
                ),
                config_text=normalized_text or None,
                config_sha256=sha256,
                changed_since_last=(
                    None
                    if not normalized_text or previous is None or not previous.config_sha256
                    else previous.config_sha256 != sha256
                ),
                line_count=len(normalized_text.splitlines()) if normalized_text else 0,
                byte_count=len(normalized_text.encode("utf-8")) if normalized_text else 0,
                details={
                    "target_ok": target_ok,
                    "target_message": target_message or None,
                    "stdout": raw_output or None,
                    "stderr": target_error or default_error or None,
                },
                collected_at=collected_at,
            )
            db.session.add(row)
            if normalized_text:
                completed += 1
            else:
                failed += 1

    db.session.commit()
    return completed, failed


def _latest_config_backups_by_device() -> dict[int, DeviceConfigBackup]:
    latest_ids = (
        db.session.query(func.max(DeviceConfigBackup.id).label("backup_id"))
        .group_by(DeviceConfigBackup.device_id)
        .subquery()
    )
    rows = DeviceConfigBackup.query.filter(
        DeviceConfigBackup.id.in_(db.session.query(latest_ids.c.backup_id))
    ).all()
    return {int(row.device_id): row for row in rows}


def _latest_completed_config_backups_by_device() -> dict[int, DeviceConfigBackup]:
    latest_ids = (
        db.session.query(func.max(DeviceConfigBackup.id).label("backup_id"))
        .filter(DeviceConfigBackup.status == "completed")
        .group_by(DeviceConfigBackup.device_id)
        .subquery()
    )
    rows = DeviceConfigBackup.query.filter(
        DeviceConfigBackup.id.in_(db.session.query(latest_ids.c.backup_id))
    ).all()
    return {int(row.device_id): row for row in rows}


def _build_site_backup_snapshot_rings(backup_percentage: float) -> list[dict[str, object]]:
    clamped_percentage = min(max(float(backup_percentage or 0.0), 0.0), 1.0)
    visible_ratio = 0.78
    rings: list[dict[str, object]] = []
    for radius, stroke_width, stroke, opacity in (
        (34.0, 7.5, "#ff4d45", 1.0),
        (25.5, 6.0, "#ff6957", 0.82),
        (17.0, 4.5, "#b51e2c", 0.66),
    ):
        circumference = 2 * math.pi * radius
        visible_length = circumference * visible_ratio
        rings.append(
            {
                "radius": f"{radius:.3f}",
                "stroke_width": f"{stroke_width:.3f}",
                "stroke": stroke,
                "opacity": f"{opacity:.2f}",
                "track_dasharray": f"{visible_length:.3f} {circumference:.3f}",
                "progress_dasharray": f"{visible_length * clamped_percentage:.3f} {circumference:.3f}",
            }
        )
    return rings


def _build_site_backup_snapshot(name: str, rows: list[dict[str, object]]) -> dict[str, object]:
    latest_backups = [
        backup
        for backup in (row.get("last_backup") for row in rows)
        if isinstance(backup, DeviceConfigBackup)
    ]
    device_count = len(rows)
    backed_up_device_count = sum(1 for backup in latest_backups if backup.status == "completed")
    backup_percentage = (
        backed_up_device_count / device_count
        if device_count > 0
        else 0.0
    )
    last_backup_at = max(
        (backup.collected_at for backup in latest_backups if backup.collected_at is not None),
        default=None,
    )
    return {
        "name": str(name or "Unallocated").strip() or "Unallocated",
        "device_count": device_count,
        "backed_up_device_count": backed_up_device_count,
        "backup_percentage": backup_percentage,
        "backup_percentage_label": f"{round(backup_percentage * 100)}%",
        "last_backup_at": last_backup_at,
        "center_label": f"{backed_up_device_count}/{device_count}" if device_count else "0",
        "center_caption": "backed" if device_count else "idle",
        "rings": _build_site_backup_snapshot_rings(backup_percentage),
    }


def _build_site_backup_snapshots(
    *,
    sites: list[Site],
    device_rows: list[dict[str, object]],
) -> list[dict[str, object]]:
    grouped_rows: dict[int, list[dict[str, object]]] = {}
    ordered_sites: list[tuple[int, str]] = []
    for site in sites:
        try:
            site_id = int(getattr(site, "id"))
        except (TypeError, ValueError):
            continue
        site_name = str(getattr(site, "name", "") or "").strip() or f"Site {site_id}"
        grouped_rows[site_id] = []
        ordered_sites.append((site_id, site_name))

    unallocated_rows: list[dict[str, object]] = []
    for row in device_rows:
        device = row.get("device")
        if not isinstance(device, Device):
            continue
        site_id = getattr(device, "site_id", None)
        try:
            normalized_site_id = int(site_id) if site_id is not None else None
        except (TypeError, ValueError):
            normalized_site_id = None
        if normalized_site_id is not None and normalized_site_id in grouped_rows:
            grouped_rows[normalized_site_id].append(row)
        else:
            unallocated_rows.append(row)

    snapshots = [
        _build_site_backup_snapshot(site_name, grouped_rows.get(site_id, []))
        for site_id, site_name in ordered_sites
    ]
    if unallocated_rows:
        snapshots.append(_build_site_backup_snapshot("Unallocated", unallocated_rows))
    return snapshots


def _build_site_backup_overview(
    site_snapshots: list[dict[str, object]],
) -> dict[str, object]:
    snapshot_rows = [dict(snapshot) for snapshot in site_snapshots if isinstance(snapshot, dict)]
    total_devices = sum(int(snapshot.get("device_count") or 0) for snapshot in snapshot_rows)
    backed_up_devices = sum(
        int(snapshot.get("backed_up_device_count") or 0) for snapshot in snapshot_rows
    )
    overall_percentage = (
        backed_up_devices / total_devices
        if total_devices > 0
        else 0.0
    )
    latest_backup_at = max(
        (snapshot.get("last_backup_at") for snapshot in snapshot_rows if snapshot.get("last_backup_at")),
        default=None,
    )
    ring_count = len(snapshot_rows)
    visible_ratio = 0.78
    palette = (
        "#ff5a36",
        "#1f7ae0",
        "#19a974",
        "#ffb100",
        "#8f56ff",
        "#e83e8c",
        "#00a6b8",
        "#f36f21",
        "#5d6d7e",
        "#c0392b",
    )
    rings: list[dict[str, object]] = []
    if ring_count == 1:
        radii = [42.0]
        stroke_width = 7.4
    elif ring_count > 1:
        outer_radius = 44.0
        inner_radius = 14.0
        step = (outer_radius - inner_radius) / max(ring_count - 1, 1)
        stroke_width = min(7.0, max(2.5, step * 0.7))
        radii = [outer_radius - (index * step) for index in range(ring_count)]
    else:
        radii = []
        stroke_width = 0.0

    for index, snapshot in enumerate(snapshot_rows):
        radius = radii[index] if index < len(radii) else 16.0
        circumference = 2 * math.pi * radius
        visible_length = circumference * visible_ratio
        color = palette[index % len(palette)]
        snapshot["swatch"] = color
        rings.append(
            {
                "radius": f"{radius:.3f}",
                "stroke_width": f"{stroke_width:.3f}",
                "stroke": color,
                "track_dasharray": f"{visible_length:.3f} {circumference:.3f}",
                "progress_dasharray": (
                    f"{visible_length * float(snapshot.get('backup_percentage') or 0.0):.3f} "
                    f"{circumference:.3f}"
                ),
            }
        )

    return {
        "rings": rings,
        "site_rows": snapshot_rows,
        "device_count": total_devices,
        "backed_up_device_count": backed_up_devices,
        "backup_percentage": overall_percentage,
        "backup_percentage_label": f"{round(overall_percentage * 100)}%",
        "last_backup_at": latest_backup_at,
        "center_label": f"{round(overall_percentage * 100)}%",
        "center_caption": "coverage" if total_devices else "idle",
    }


def _build_site_backup_overview_context() -> dict[str, object]:
    sites = Site.query.order_by(Site.name.asc()).all()
    latest_by_device = _latest_config_backups_by_device()
    devices = Device.query.order_by(Device.hostname.asc()).all()
    device_rows = [
        {
            "device": device,
            "last_backup": latest_by_device.get(int(device.id)),
        }
        for device in devices
    ]
    site_backup_snapshots = _build_site_backup_snapshots(
        sites=sites,
        device_rows=device_rows,
    )
    return {
        "site_backup_overview": _build_site_backup_overview(site_backup_snapshots),
    }


def _build_config_backup_operational_summary(
    *,
    device_rows: list[dict[str, object]],
    latest_completed_by_device: dict[int, DeviceConfigBackup],
    sla_hours: int,
    require_host_key_approval: bool,
) -> dict[str, object]:
    now_utc = datetime.utcnow()
    cutoff = now_utc - timedelta(hours=max(int(sla_hours or 24), 1))
    ready_rows = [row for row in device_rows if bool(row.get("ready"))]
    supported_rows = [row for row in device_rows if row.get("profile") is not None]

    def _device_id(row: dict[str, object]) -> int | None:
        device = row.get("device")
        if not isinstance(device, Device):
            return None
        try:
            return int(device.id)
        except (TypeError, ValueError):
            return None

    backed_up_in_sla_count = 0
    stale_ready_count = 0
    never_backed_up_count = 0
    failed_last_backup_count = 0
    changed_count = 0
    unchanged_count = 0
    baseline_count = 0
    latest_successful_backup_at = None
    latest_failed_backup_at = None

    gap_device_ids: set[int] = set()
    blocked_device_ids: set[int] = set()
    host_key_blocked_count = 0
    missing_credentials_count = 0
    unsupported_count = 0

    for row in device_rows:
        device_id = _device_id(row)
        if device_id is None:
            continue
        latest_backup = row.get("last_backup")
        latest_completed = latest_completed_by_device.get(device_id)

        if row.get("profile") is None:
            unsupported_count += 1
            blocked_device_ids.add(device_id)
            continue

        if not row.get("has_ssh_credentials"):
            missing_credentials_count += 1
            blocked_device_ids.add(device_id)
        if require_host_key_approval and not row.get("has_approved_host_key"):
            host_key_blocked_count += 1
            blocked_device_ids.add(device_id)
        if not row.get("ready"):
            blocked_device_ids.add(device_id)

        if isinstance(latest_completed, DeviceConfigBackup):
            if latest_successful_backup_at is None or (
                latest_completed.collected_at and latest_completed.collected_at > latest_successful_backup_at
            ):
                latest_successful_backup_at = latest_completed.collected_at
            if latest_completed.changed_since_last is True:
                changed_count += 1
            elif latest_completed.changed_since_last is False:
                unchanged_count += 1
            else:
                baseline_count += 1

        if row.get("ready"):
            if (
                isinstance(latest_completed, DeviceConfigBackup)
                and latest_completed.collected_at is not None
                and latest_completed.collected_at >= cutoff
            ):
                backed_up_in_sla_count += 1
            else:
                stale_ready_count += 1
                gap_device_ids.add(device_id)
            if latest_completed is None:
                never_backed_up_count += 1
                gap_device_ids.add(device_id)
            if isinstance(latest_backup, DeviceConfigBackup) and latest_backup.status != "completed":
                failed_last_backup_count += 1
                gap_device_ids.add(device_id)
                if latest_backup.collected_at and (
                    latest_failed_backup_at is None or latest_backup.collected_at > latest_failed_backup_at
                ):
                    latest_failed_backup_at = latest_backup.collected_at

    return {
        "sla_hours": max(int(sla_hours or 24), 1),
        "ready_device_count": len(ready_rows),
        "supported_device_count": len(supported_rows),
        "backed_up_in_sla_count": backed_up_in_sla_count,
        "stale_ready_count": stale_ready_count,
        "never_backed_up_count": never_backed_up_count,
        "failed_last_backup_count": failed_last_backup_count,
        "changed_count": changed_count,
        "unchanged_count": unchanged_count,
        "baseline_count": baseline_count,
        "gap_device_count": len(gap_device_ids),
        "blocked_device_count": len(blocked_device_ids),
        "host_key_blocked_count": host_key_blocked_count,
        "missing_credentials_count": missing_credentials_count,
        "unsupported_count": unsupported_count,
        "latest_successful_backup_at": latest_successful_backup_at,
        "latest_failed_backup_at": latest_failed_backup_at,
    }


def _config_backup_ping_online_state(
    device: Device,
    *,
    now: datetime | None = None,
) -> bool | None:
    ping_summary_max_age = get_ping_status_max_age_seconds(current_app.config)
    ping_state = build_device_ping_snapshot(
        device,
        max_age_seconds=ping_summary_max_age,
        now=now or datetime.utcnow(),
    )
    return ping_state.success if ping_state.is_recent else None


def _config_backup_is_offline(
    *,
    status_label: str,
    ping_online: bool | None,
) -> bool:
    return status_label == "Offline" or ping_online is False


def _config_backup_readiness_reasons(
    *,
    profile: ConfigBackupProfile | None,
    has_ssh_credentials: bool,
    has_approved_host_key: bool,
    require_host_key_approval: bool,
    host: str,
    is_offline: bool,
) -> list[str]:
    reasons: list[str] = []
    if not profile:
        reasons.append("No profile")
    if not host:
        reasons.append("Missing IP")
    if is_offline:
        reasons.append("Device offline")
    if not has_ssh_credentials:
        reasons.append("Missing SSH creds")
    if require_host_key_approval and not has_approved_host_key:
        reasons.append("Host key not approved")
    return reasons


def _build_config_backup_search_text(
    *,
    device: Device,
    site_label: str,
    profile: ConfigBackupProfile | None,
    supported_sources: list[str],
    status_label: str,
    readiness_label: str,
    readiness_reasons: list[str],
    last_backup: DeviceConfigBackup | None,
) -> str:
    search_parts = [
        device.hostname or "",
        device.ip_address or "",
        device.manufacturer or "",
        device.model or "",
        site_label,
        status_label,
        profile.label if profile else "Unsupported",
        " ".join(supported_sources),
        readiness_label,
        " ".join(readiness_reasons),
    ]
    if isinstance(last_backup, DeviceConfigBackup):
        search_parts.extend(
            [
                last_backup.source_label or "",
                last_backup.vendor_profile or "",
                last_backup.status or "",
                (
                    last_backup.collected_at.strftime("%Y-%m-%d %H:%M:%S")
                    if last_backup.collected_at
                    else ""
                ),
            ]
        )
    else:
        search_parts.append("No backups yet")
    return " ".join(part for part in search_parts if str(part).strip())


def _config_backup_failure_output(backup: DeviceConfigBackup) -> str:
    details = backup.details if isinstance(backup.details, dict) else {}
    stdout_text = str(details.get("stdout") or "").strip()
    stderr_text = str(details.get("stderr") or "").strip()
    if stdout_text and stderr_text:
        return f"{stdout_text}\n\n[stderr]\n{stderr_text}"
    return stdout_text or stderr_text


def _config_backup_history_change_state(
    changed_since_last: bool | None,
) -> dict[str, str]:
    if changed_since_last is None:
        return {"label": "Baseline", "class": "text-muted"}
    if changed_since_last:
        return {"label": "Changed", "class": "text-danger"}
    return {"label": "Unchanged", "class": "text-success"}


def _config_backup_failure_message(backup: DeviceConfigBackup) -> str:
    details = backup.details if isinstance(backup.details, dict) else {}
    return str(backup.error or details.get("target_message") or "").strip()


def _build_config_backup_device_histories() -> list[dict[str, object]]:
    backups = (
        DeviceConfigBackup.query.order_by(
            DeviceConfigBackup.device_id.asc(),
            DeviceConfigBackup.collected_at.desc(),
            DeviceConfigBackup.id.desc(),
        ).all()
    )
    latest_attempt_identity_by_device: dict[int, tuple[str, str, str]] = {}
    latest_attempt_failures_by_device: dict[int, list[dict[str, object]]] = defaultdict(list)
    completed_by_device: dict[int, list[dict[str, object]]] = defaultdict(list)

    for backup in backups:
        try:
            device_id = int(backup.device_id)
        except (TypeError, ValueError):
            continue
        attempt_identity = (
            str(backup.execution_id or ""),
            str(backup.batch_id or ""),
            backup.collected_at.isoformat() if backup.collected_at else "",
        )
        if device_id not in latest_attempt_identity_by_device:
            latest_attempt_identity_by_device[device_id] = attempt_identity
        if latest_attempt_identity_by_device[device_id] == attempt_identity and backup.status != "completed":
            latest_attempt_failures_by_device[device_id].append(
                {
                    "id": int(backup.id),
                    "source_label": backup.source_label,
                    "collected_at": backup.collected_at,
                    "message": _config_backup_failure_message(backup),
                    "output": _config_backup_failure_output(backup),
                }
            )
        if backup.status == "completed":
            completed_by_device[device_id].append(
                {
                    "backup": backup,
                    "change": _config_backup_history_change_state(backup.changed_since_last),
                }
            )

    histories: list[dict[str, object]] = []
    for device_id, completed_items in completed_by_device.items():
        if not completed_items:
            continue
        latest_completed_backup = completed_items[0].get("backup")
        if not isinstance(latest_completed_backup, DeviceConfigBackup):
            continue
        device = latest_completed_backup.device
        site_label = device.site.name if device and device.site else "Unassigned"
        latest_failures = latest_attempt_failures_by_device.get(device_id, [])
        histories.append(
            {
                "device_id": device_id,
                "device": device,
                "hostname": (
                    device.hostname
                    if device and str(device.hostname or "").strip()
                    else latest_completed_backup.host or f"Device {device_id}"
                ),
                "ip_address": (
                    device.ip_address
                    if device and str(device.ip_address or "").strip()
                    else latest_completed_backup.host or "-"
                ),
                "site_label": site_label,
                "history_items": completed_items,
                "history_count": len(completed_items),
                "latest_completed_at": latest_completed_backup.collected_at,
                "latest_completed_source_label": latest_completed_backup.source_label,
                "latest_attempt_failed": bool(latest_failures),
                "latest_attempt_failures": latest_failures,
            }
        )

    histories.sort(
        key=lambda item: item.get("latest_completed_at") or datetime.min,
        reverse=True,
    )
    return histories


def _config_backup_request_wants_json_response() -> bool:
    requested_with = str(request.headers.get("X-Requested-With") or "").strip().lower()
    accepts_json = request.accept_mimetypes.best == "application/json"
    return requested_with == "xmlhttprequest" or accepts_json


def _build_backups_and_configs_context(
    *,
    backup_run_form: ConfigBackupRunForm,
) -> dict[str, object]:
    require_host_key_approval = bool(
        current_app.config.get("SCRIPT_SANDBOX_REQUIRE_HOST_KEY_APPROVAL", True)
    )
    runtime_ok, runtime_message, runtime_name, configured_runtime = describe_sandbox_runtime(
        current_app.config
    )
    latest_by_device = _latest_config_backups_by_device()
    latest_completed_by_device = _latest_completed_config_backups_by_device()
    devices = Device.query.order_by(Device.hostname.asc()).all()
    summary_now = datetime.utcnow()
    device_rows: list[dict[str, object]] = []
    for device in devices:
        profile = resolve_config_backup_profile(device)
        host = str(device.ip_address or "").strip()
        approved_key = find_approved_host_key(host, 22) if host else None
        has_ssh_credentials = bool(str(device.ssh_username or "").strip() and (device.ssh_password or ""))
        site_label = str(device.site.name if device.site else "Unassigned")
        status_label = _normalize_status(device.status)
        last_backup = latest_by_device.get(int(device.id))
        ping_online = _config_backup_ping_online_state(device, now=summary_now)
        is_offline = _config_backup_is_offline(
            status_label=status_label,
            ping_online=ping_online,
        )
        ready = bool(
            profile
            and has_ssh_credentials
            and (not require_host_key_approval or approved_key is not None)
            and host
            and not is_offline
        )
        readiness_reasons = _config_backup_readiness_reasons(
            profile=profile,
            has_ssh_credentials=has_ssh_credentials,
            has_approved_host_key=bool(approved_key),
            require_host_key_approval=require_host_key_approval,
            host=host,
            is_offline=is_offline,
        )
        readiness_label = "Ready" if ready else "Blocked"
        supported_sources = source_labels(profile) if profile else []
        device_rows.append(
            {
                "device": device,
                "profile": profile,
                "supported_sources": supported_sources,
                "has_ssh_credentials": has_ssh_credentials,
                "has_approved_host_key": bool(approved_key),
                "ready": ready,
                "last_backup": last_backup,
                "site_label": site_label,
                "status_label": status_label,
                "readiness_label": readiness_label,
                "readiness_reasons": readiness_reasons,
                "ping_online": ping_online,
                "profile_label": profile.label if profile else "Unsupported",
                "search_text": _build_config_backup_search_text(
                    device=device,
                    site_label=site_label,
                    profile=profile,
                    supported_sources=supported_sources,
                    status_label=status_label,
                    readiness_label=readiness_label,
                    readiness_reasons=readiness_reasons,
                    last_backup=last_backup,
                ),
            }
        )

    backup_sla_hours = max(int(current_app.config.get("CONFIG_BACKUP_SLA_HOURS", 24) or 24), 1)
    backup_operational_summary = _build_config_backup_operational_summary(
        device_rows=device_rows,
        latest_completed_by_device=latest_completed_by_device,
        sla_hours=backup_sla_hours,
        require_host_key_approval=require_host_key_approval,
    )
    backup_runtime_state = _current_config_backup_state()
    backup_runtime_state.update(
        {
            "runtime_connected": runtime_ok,
            "runtime_message": runtime_message,
            "runtime_name": runtime_name,
            "configured_runtime": configured_runtime,
        }
    )
    return {
        "backup_run_form": backup_run_form,
        "device_rows": device_rows,
        "device_backup_histories": _build_config_backup_device_histories(),
        "backup_operational_summary": backup_operational_summary,
        "backup_runtime_state": backup_runtime_state,
        "require_host_key_approval": require_host_key_approval,
        "runtime_ok": runtime_ok,
        "runtime_message": runtime_message,
        "runtime_name": runtime_name,
        "configured_runtime": configured_runtime,
        "ready_device_count": sum(1 for row in device_rows if row.get("ready")),
        "blocked_device_count": sum(1 for row in device_rows if not row.get("ready")),
        "supported_device_count": sum(1 for row in device_rows if row.get("profile") is not None),
    }


@bp.route("/api/backups_and_configs/status", methods=["GET"])
def backups_and_configs_status():
    refresh = (request.args.get("refresh") or "").strip().lower() in {"1", "true", "yes"}
    if refresh:
        runtime_ok, runtime_message, runtime_name, configured_runtime = describe_sandbox_runtime(
            current_app.config
        )
        payload = _set_config_backup_state(
            runtime_connected=runtime_ok,
            runtime_message=runtime_message,
            runtime_name=runtime_name,
            configured_runtime=configured_runtime,
        )
    else:
        payload = _current_config_backup_state()
    return jsonify({"ok": True, "status": payload})


@bp.route("/backups_and_configs")
def backups_and_configs():
    backup_run_form = ConfigBackupRunForm()
    backup_run_form.scope.data = _normalize_config_backup_scope(backup_run_form.scope.data)
    return render_template(
        "backups_and_configs.html",
        **_build_backups_and_configs_context(backup_run_form=backup_run_form),
    )


@bp.route("/backups_and_configs/run", methods=["POST"])
def run_backups_and_configs():
    wants_json = _config_backup_request_wants_json_response()
    denial_response = require_execution_enabled(
        response_mode="json" if wants_json else "html"
    )
    if denial_response is not None:
        return denial_response

    backup_run_form = ConfigBackupRunForm()
    if not backup_run_form.validate_on_submit():
        error_message = "Choose a valid collection scope before starting backups."
        if wants_json:
            return jsonify({"ok": False, "error": error_message}), 400
        flash(error_message, "warning")
        return redirect(url_for("main.backups_and_configs"))

    actor_id = current_user.id if current_user.is_authenticated else None
    require_host_key_approval = bool(
        current_app.config.get("SCRIPT_SANDBOX_REQUIRE_HOST_KEY_APPROVAL", True)
    )
    scope = _normalize_config_backup_scope(backup_run_form.scope.data)
    device_ids = _to_int_list(request.form.getlist("device_ids"))
    try:
        plan_items = _resolve_config_backup_targets(
            device_ids,
            require_host_key_approval=require_host_key_approval,
        )
    except ExecutionValidationError as exc:
        if wants_json:
            return jsonify({"ok": False, "error": str(exc)}), 400
        flash(str(exc), "danger")
        return redirect(url_for("main.backups_and_configs"))

    targets = [
        target
        for target in (item.get("target") for item in plan_items)
        if isinstance(target, ExecutionTarget)
    ]
    missing_approvals = _find_unapproved_targets(
        targets,
        require_approval=require_host_key_approval,
    )
    if missing_approvals:
        error_message = (
            "Config backup blocked. Approve SSH host keys for all selected devices first: "
            + ", ".join(missing_approvals)
        )
        if wants_json:
            return jsonify({"ok": False, "error": error_message}), 409
        flash(error_message, "danger")
        return redirect(url_for("main.backups_and_configs"))

    batch_id = new_execution_id()
    runtime_ok, runtime_message, runtime_name, configured_runtime = describe_sandbox_runtime(
        current_app.config
    )
    _set_config_backup_state(
        runtime_connected=runtime_ok,
        runtime_message=runtime_message,
        runtime_name=runtime_name,
        configured_runtime=configured_runtime,
        execution_state="running",
        execution_id=batch_id,
        execution_scope=scope,
        target_count=len(targets),
    )
    for target in targets:
        _emit_config_backup_target_status(
            execution_id=batch_id,
            target=target,
            status="queued",
            message="Queued for backup.",
        )

    grouped_plan = _group_config_backup_plan(plan_items, scope=scope)
    successful_rows = 0
    failed_rows = 0
    auto_approved_host_keys = 0

    def _backup_output_handler(
        stream: str,
        line: str,
        target: ExecutionTarget | None,
    ) -> None:
        _emit_config_backup_output(
            execution_id=batch_id,
            stream=stream,
            line=line,
            target=target,
        )

    def _backup_status_handler(
        target: ExecutionTarget,
        status: str,
        message: str | None,
    ) -> None:
        _emit_config_backup_target_status(
            execution_id=batch_id,
            target=target,
            status=status,
            message=message,
        )

    for group in grouped_plan:
        profile = group.get("profile")
        if not isinstance(profile, ConfigBackupProfile):
            continue
        group_targets = [
            target
            for target in group.get("targets", [])
            if isinstance(target, ExecutionTarget)
        ]
        execution_id = new_execution_id()
        sandbox_request = SandboxExecutionRequest(
            execution_id=execution_id,
            script_name=f"Config backup [{profile.label}]",
            commands=list(group.get("commands") or []),
            targets=group_targets,
            requested_by=actor_id,
            wrapper_name=profile.wrapper_name,
            dry_run_override=False,
            max_concurrency_override=max(1, len(group.get("targets", []))),
        )
        collected_at = datetime.utcnow()
        try:
            sandbox_result = launch_sandbox_execution(
                sandbox_request,
                current_app.config,
                output_handler=_backup_output_handler,
                status_handler=_backup_status_handler,
            )
            output_summary = _extract_execution_output_summary(sandbox_result.stdout) or {}
            summary_targets = (
                output_summary.get("targets")
                if isinstance(output_summary.get("targets"), list)
                else []
            )
            auto_approved_host_keys += _persist_container_learned_host_keys(
                summary_targets,
                actor_id=actor_id,
            )
            group_completed, group_failed = _persist_config_backup_group_results(
                batch_id=batch_id,
                execution_id=execution_id,
                group=group,
                summary_targets=summary_targets,
                runtime=sandbox_result.runtime,
                collected_at=collected_at,
                actor_id=actor_id,
                default_error=sandbox_result.stderr or None,
            )
        except SandboxExecutionError as exc:
            for target in group_targets:
                _emit_config_backup_output(
                    execution_id=batch_id,
                    stream="stderr",
                    line=str(exc),
                    target=target,
                )
                _emit_config_backup_target_status(
                    execution_id=batch_id,
                    target=target,
                    status="failed",
                    message=str(exc),
                )
            group_completed, group_failed = _persist_config_backup_group_results(
                batch_id=batch_id,
                execution_id=execution_id,
                group=group,
                summary_targets=[],
                runtime=effective_sandbox_runtime(wrapper_name=profile.wrapper_name),
                collected_at=collected_at,
                actor_id=actor_id,
                default_error=str(exc),
            )
        successful_rows += group_completed
        failed_rows += group_failed

    status_payload = _set_config_backup_state(
        runtime_connected=runtime_ok,
        runtime_message=runtime_message,
        runtime_name=runtime_name,
        configured_runtime=configured_runtime,
        execution_state="completed" if failed_rows == 0 else "failed",
        execution_id=batch_id,
        execution_scope=scope,
        target_count=len(targets),
    )
    record_audit_event(
        actor_id=actor_id,
        event_type="config_backup_batch_completed",
        entity_type="config_backup",
        details={
            "batch_id": batch_id,
            "device_count": len(plan_items),
            "scope": scope,
            "successful_backups": successful_rows,
            "failed_backups": failed_rows,
            "auto_approved_host_keys": auto_approved_host_keys,
            "endpoint": request.endpoint,
            "method": request.method,
            "path": request.path,
        },
        ip_address=get_client_ip(),
    )
    if successful_rows and not failed_rows:
        message = f"Config backups completed successfully: {successful_rows} artifact(s) stored."
        category = "success"
        ok = True
    elif successful_rows and failed_rows:
        message = (
            "Config backups completed with partial failures: "
            f"{successful_rows} succeeded, {failed_rows} failed."
        )
        category = "warning"
        ok = True
    else:
        message = "Config backups failed for all requested sources."
        category = "danger"
        ok = False
    if wants_json:
        return jsonify(
            {
                "ok": ok,
                "message": message,
                "category": category,
                "execution_id": batch_id,
                "successful_backups": successful_rows,
                "failed_backups": failed_rows,
                "status": status_payload,
            }
        )
    flash(message, category)
    return redirect(url_for("main.backups_and_configs"))


@bp.route("/backups_and_configs/<int:backup_id>")
def backup_and_config_detail(backup_id: int):
    backup = DeviceConfigBackup.query.get_or_404(backup_id)
    previous_backup = (
        DeviceConfigBackup.query.filter(
            DeviceConfigBackup.device_id == backup.device_id,
            DeviceConfigBackup.vendor_profile == backup.vendor_profile,
            DeviceConfigBackup.source_name == backup.source_name,
            DeviceConfigBackup.status == "completed",
            DeviceConfigBackup.id < backup.id,
        )
        .order_by(DeviceConfigBackup.id.desc())
        .first()
    )
    diff_text = ""
    if previous_backup and previous_backup.config_text and backup.config_text:
        diff_text = "\n".join(
            difflib.unified_diff(
                previous_backup.config_text.splitlines(),
                backup.config_text.splitlines(),
                fromfile=f"backup-{previous_backup.id}",
                tofile=f"backup-{backup.id}",
                lineterm="",
            )
        )
    return render_template(
        "backup_detail.html",
        backup=backup,
        previous_backup=previous_backup,
        diff_text=diff_text,
    )


@bp.route("/backups_and_configs/<int:backup_id>/download")
def download_backup_and_config(backup_id: int):
    backup = DeviceConfigBackup.query.get_or_404(backup_id)
    if not backup.config_text:
        abort(404)
    filename = render_backup_filename(
        hostname=backup.device.hostname if backup.device else "device",
        source_name=backup.source_name,
        collected_at=backup.collected_at.isoformat() if backup.collected_at else "",
    )
    response = Response(backup.config_text, mimetype="text/plain")
    response.headers["Content-Disposition"] = f'attachment; filename="{filename}"'
    return response


def _script_execution_matches_device(run: ScriptExecution, device_id: int) -> bool:
    if device_id <= 0:
        return False
    targets = run.device_targets if isinstance(run.device_targets, list) else []
    for target in targets:
        if not isinstance(target, dict):
            continue
        try:
            target_device_id = int(target.get("device_id"))
        except (TypeError, ValueError):
            continue
        if target_device_id == device_id:
            return True
    summary = run.output_summary if isinstance(run.output_summary, dict) else None
    summary_targets = summary.get("targets") if isinstance(summary, dict) else None
    if not isinstance(summary_targets, list):
        return False
    for target in summary_targets:
        if not isinstance(target, dict):
            continue
        try:
            target_device_id = int(target.get("device_id"))
        except (TypeError, ValueError):
            continue
        if target_device_id == device_id:
            return True
    return False


@bp.route("/history")
def history():
    raw_device_id = request.args.get("device_id")
    filter_device_id: int | None = None
    history_device = None
    if raw_device_id not in (None, ""):
        try:
            filter_device_id = int(raw_device_id)
        except (TypeError, ValueError):
            return render_template("history.html", execution_runs=[], history_device=None)
        if filter_device_id > 0:
            history_device = Device.query.get(filter_device_id)
        else:
            filter_device_id = None
    runs = (
        ScriptExecution.query.order_by(ScriptExecution.created_at.desc())
        .limit(500)
        .all()
    )
    execution_runs: list[dict[str, object]] = []
    for run in runs:
        if filter_device_id and not _script_execution_matches_device(run, filter_device_id):
            continue
        executor = run.requested_by.username if run.requested_by else "Unknown"
        normalized_status = str(run.status or "").strip().lower()
        is_archived = normalized_status in {"archive", "archived"}
        output_summary = run.output_summary if isinstance(run.output_summary, dict) else None
        if not output_summary and not is_archived:
            output_summary = _extract_execution_output_summary(run.stdout or "")
        if not isinstance(output_summary, dict):
            output_summary = {}
        execution_runs.append(
            {
                "id": run.id,
                "execution_id": run.execution_id,
                "script_id": run.script_id,
                "script_name": run.script_name,
                "script_version": run.script_version,
                "filter_device_id": filter_device_id,
                "status": run.status,
                "runtime": run.runtime,
                "executor": executor,
                "target_count": run.target_count,
                "command_count": run.command_count,
                "created_at": run.created_at,
                "started_at": run.started_at,
                "completed_at": run.completed_at,
                "duration_seconds": run.duration_seconds,
                "exit_code": run.exit_code,
                "stdout": run.stdout or "",
                "stderr": run.stderr or "",
                "device_targets": run.device_targets or [],
                "output_summary": output_summary,
                "is_archived": is_archived,
                "approval_state": run.approval_state,
                "approval_requested_at": run.approval_requested_at,
                "approval_requested_reviewer": (
                    run.approval_requested_reviewer.username
                    if run.approval_requested_reviewer
                    else None
                ),
                "approval_request_message": run.approval_request_message,
                "approval_decided_at": run.approval_decided_at,
                "approval_decided_by": (
                    run.approval_decided_by.username if run.approval_decided_by else None
                ),
                "approval_decision_message": run.approval_decision_message,
            }
        )
    return render_template(
        "history.html",
        execution_runs=execution_runs,
        history_device=history_device,
    )


@bp.route("/api/history/<int:execution_row_id>/archive", methods=["POST"])
def archive_history_execution(execution_row_id: int):
    denial_response = require_admin(response_mode="json")
    if denial_response:
        return denial_response

    run = ScriptExecution.query.get(execution_row_id)
    if not run:
        return jsonify({"ok": False, "error": "Execution record not found."}), 404

    already_archived = str(run.status or "").strip().lower() in {"archive", "archived"}
    if not already_archived:
        run.status = "archived"
    run.stdout = None
    run.stderr = None
    run.output_summary = None
    db.session.commit()

    record_audit_event(
        actor_id=current_user.id if current_user.is_authenticated else None,
        event_type="execution_output_archived",
        entity_type="script_execution",
        entity_id=run.id,
        details={
            "execution_row_id": run.id,
            "execution_id": run.execution_id,
            "script_id": run.script_id,
            "script_name": run.script_name,
            "status": run.status,
            "endpoint": request.endpoint,
            "method": request.method,
            "path": request.path,
        },
        ip_address=get_client_ip(),
    )
    return jsonify(
        {
            "ok": True,
            "execution_row_id": run.id,
            "execution_id": run.execution_id,
            "status": run.status,
            "archived": True,
        }
    )


@bp.route("/api/history/<int:execution_row_id>/approval_decision", methods=["POST"])
def history_execution_approval_decision(execution_row_id: int):
    denial_response = require_admin(response_mode="json")
    if denial_response:
        return denial_response

    run = ScriptExecution.query.get(execution_row_id)
    if not run:
        return jsonify({"ok": False, "error": "Execution record not found."}), 404
    if str(run.approval_state or "").strip().lower() != "pending":
        return (
            jsonify(
                {
                    "ok": False,
                    "error": "Only pending execution requests can be approved or rejected.",
                }
            ),
            400,
        )

    payload = request.get_json(silent=True) or {}
    action = str(payload.get("action") or "").strip().lower()
    if action not in {"approve", "reject"}:
        return (
            jsonify(
                {"ok": False, "error": "action must be 'approve' or 'reject'."}
            ),
            400,
        )
    decision_message = str(payload.get("message") or "").strip() or None
    actor_id = current_user.id if current_user.is_authenticated else None
    now = datetime.utcnow()

    if action == "reject":
        run.approval_state = "rejected"
        run.status = "rejected"
        run.approval_decided_at = now
        run.approval_decided_by_id = actor_id
        run.approval_decision_message = decision_message
        db.session.add(run)
        if run.requested_by_id and run.requested_by_id != actor_id:
            _create_execution_notifications(
                recipient_ids=[int(run.requested_by_id)],
                script_id=run.script_id,
                event_type="execution_approval_decision",
                payload={
                    "execution_row_id": run.id,
                    "execution_id": run.execution_id,
                    "script_id": run.script_id,
                    "script_name": run.script_name,
                    "decision": "rejected",
                    "reviewer": current_user.username if current_user.is_authenticated else None,
                    "message": decision_message,
                },
            )
        db.session.commit()
        record_audit_event(
            actor_id=actor_id,
            event_type="execution_approval_decision",
            entity_type="script_execution",
            entity_id=run.id,
            details={
                "execution_id": run.execution_id,
                "decision": "rejected",
            },
            ip_address=get_client_ip(),
        )
        return jsonify(
            {
                "ok": True,
                "execution_row_id": run.id,
                "execution_id": run.execution_id,
                "status": run.status,
                "approval_state": run.approval_state,
            }
        )

    plan = _load_execution_plan(run)
    commands = normalize_commands(plan.get("commands") or "")
    if not commands:
        return (
            jsonify(
                {
                    "ok": False,
                    "error": "Execution request does not contain a command snapshot.",
                }
            ),
            400,
        )
    wrapper_name = str(plan.get("wrapper_name") or "cisco").strip().lower() or "cisco"
    require_host_key_approval = bool(
        current_app.config.get("SCRIPT_SANDBOX_REQUIRE_HOST_KEY_APPROVAL", True)
    )
    try:
        targets, target_metadata, concurrency_mode, max_concurrency = (
            _resolve_execution_targets_from_plan(
                run,
                require_host_key_approval=require_host_key_approval,
            )
        )
    except ExecutionValidationError as exc:
        return jsonify({"ok": False, "error": str(exc)}), 400

    missing_approvals = _find_unapproved_targets(
        targets,
        require_approval=require_host_key_approval,
    )
    if missing_approvals:
        return (
            jsonify(
                {
                    "ok": False,
                    "error": (
                        "Execution blocked. Approve SSH host keys for all targets "
                        "before approving this request."
                    ),
                    "targets": missing_approvals,
                }
            ),
            403,
        )

    run.approval_state = "approved"
    run.status = "approved"
    run.approval_decided_at = now
    run.approval_decided_by_id = actor_id
    run.approval_decision_message = decision_message
    db.session.add(run)
    if run.requested_by_id and run.requested_by_id != actor_id:
        _create_execution_notifications(
            recipient_ids=[int(run.requested_by_id)],
            script_id=run.script_id,
            event_type="execution_approval_decision",
            payload={
                "execution_row_id": run.id,
                "execution_id": run.execution_id,
                "script_id": run.script_id,
                "script_name": run.script_name,
                "decision": "approved",
                "reviewer": current_user.username if current_user.is_authenticated else None,
                "message": decision_message,
            },
        )
    db.session.commit()
    record_audit_event(
        actor_id=actor_id,
        event_type="execution_approval_decision",
        entity_type="script_execution",
        entity_id=run.id,
        details={
            "execution_id": run.execution_id,
            "decision": "approved",
        },
        ip_address=get_client_ip(),
    )
    response_payload, status_code = _run_script_execution(
        execution_id=run.execution_id,
        script_id=run.script_id,
        script_name=run.script_name,
        script_version=run.script_version,
        requested_by_id=run.requested_by_id,
        audit_actor_id=actor_id,
        commands=commands,
        wrapper_name=wrapper_name,
        targets=targets,
        target_metadata=target_metadata,
        concurrency_mode=concurrency_mode,
        max_concurrency=max_concurrency,
        existing_run=run,
    )
    return jsonify(response_payload), status_code
