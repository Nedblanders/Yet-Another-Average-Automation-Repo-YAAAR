from datetime import datetime
import os
import platform
import socket
import sys
import time

from flask import current_app, jsonify, render_template, request, url_for
from flask_login import current_user

from yaar.access_control import execution_enabled_required, get_client_ip
from yaar.audit import record_audit_event
from yaar.models import (
    Device,
    DevicePingSample,
    DeviceSnmpSample,
    DeviceSnmpWalk,
    Site,
)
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


def _normalize_status(status: str | None) -> str:
    normalized = (status or "Unknown").strip() or "Unknown"
    if normalized not in STATUS_ORDER:
        return "Unknown"
    return normalized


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


def _build_dashboard_data() -> dict[str, object]:
    device_rows = (
        Device.query.with_entities(
            Device.id,
            Device.hostname,
            Device.ip_address,
            Device.status,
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
            "status_counts": {status: 0 for status in STATUS_ORDER},
            "status_devices": {status: [] for status in STATUS_ORDER},
            "devices": [],
        }
        site_lookup[site.id] = entry
        site_overview.append(entry)

    status_counts = {status: 0 for status in STATUS_ORDER}
    status_devices = {status: [] for status in STATUS_ORDER}

    for device in device_rows:
        status = _normalize_status(device.status)
        device_info = {
            "id": device.id,
            "name": device.hostname,
            "ip_address": device.ip_address,
            "status": status,
            "detail_url": url_for("main.device_detail", device_id=device.id),
        }
        status_counts[status] += 1
        status_devices[status].append(device_info)
        site_entry = site_lookup.get(device.site_id)
        if site_entry:
            site_entry["device_count"] += 1
            site_entry["status_counts"][status] += 1
            site_entry["status_devices"][status].append(device_info)
            site_entry["devices"].append(device_info)

    for devices in status_devices.values():
        devices.sort(key=lambda item: (item["name"] or "").lower())
    for entry in site_overview:
        devices = entry["devices"]
        devices.sort(key=lambda item: (item["name"] or "").lower())
        for devices in entry["status_devices"].values():
            devices.sort(key=lambda item: (item["name"] or "").lower())

    avg_ping_ms, ping_samples = _average_ping_latency()
    scraper_status = get_polling_status()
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


@bp.route("/api/dashboard")
def dashboard_data():
    return jsonify(_build_dashboard_data())


@bp.route("/api/health/broker")
def broker_health():
    health = get_socketio_broker_health(current_app)
    return jsonify(health), 200 if health.get("ok") else 503


@bp.route("/script_launcher")
def script_launcher():
    execution_enabled = bool(
        current_app.config.get("SCRIPT_EXECUTION_ENABLED", False)
    )
    return render_template(
        "script_launcher.html",
        script_execution_enabled=execution_enabled,
    )


@bp.route("/api/script_launcher/execute", methods=["POST"])
@execution_enabled_required(response_mode="json")
def script_launcher_execute():
    actor_id = current_user.id if current_user.is_authenticated else None
    record_audit_event(
        actor_id=actor_id,
        event_type="execution_attempt_denied",
        entity_type="script_execution",
        details={
            "reason": "workflow_unimplemented",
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
                "error": "Script execution workflow is not implemented yet.",
            }
        ),
        501,
    )


@bp.route("/backups_and_configs")
def backups_and_configs():
    return render_template("backups_and_configs.html")


@bp.route("/history")
def history():
    return render_template("history.html")


