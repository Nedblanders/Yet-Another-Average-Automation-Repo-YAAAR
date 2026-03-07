from datetime import datetime
import json
import os
import platform
import socket
import subprocess
import sys
import threading
import time
from typing import Any

from flask import current_app, jsonify, render_template, request, url_for
from flask_login import current_user

from yaar.access_control import execution_enabled_required, get_client_ip, require_admin
from yaar.audit import record_audit_event
from yaar.execution_sandbox import (
    ExecutionValidationError,
    ExecutionTarget,
    SandboxExecutionRequest,
    SandboxExecutionError,
    launch_sandbox_execution,
    new_execution_id,
    normalize_commands,
)
from yaar.extensions import db, socketio
from yaar.models import (
    Device,
    DevicePingSample,
    Script,
    ScriptExecution,
    SshHostKey,
    DeviceSnmpSample,
    DeviceSnmpWalk,
    Site,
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
    "docker_connected": None,
    "docker_message": "Not checked.",
    "execution_mode": "dry-run",
    "execution_state": "idle",
    "execution_id": None,
    "execution_script_name": None,
    "updated_at": datetime.utcnow().isoformat() + "Z",
}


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


@bp.route("/site_overview")
def site_overview():
    return render_template("site_overview.html", **_build_dashboard_data())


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
    docker_ok, docker_message = _check_docker_runtime()
    runtime_state = _set_script_launcher_state(
        docker_connected=docker_ok,
        docker_message=docker_message,
        execution_mode=_current_sandbox_mode(),
    )
    scripts: list[dict[str, object]] = []
    all_scripts = Script.query.order_by(Script.updated_at.desc(), Script.name.asc()).all()
    for script in all_scripts:
        comments = script.comments if isinstance(script.comments, dict) else {}
        doc_type = str(comments.get("doc_type") or "").strip().lower()
        if doc_type == "config":
            continue
        wrapper_name = _script_wrapper_name(script)
        if wrapper_name != "cisco":
            continue
        scripts.append(
            {
                "id": script.id,
                "name": script.name,
                "version": script.version,
                "status": script.status,
                "review_status": script.review_status,
                "approved_for_execution": _is_script_approved_for_execution(script),
                "updated_at": script.updated_at.isoformat() if script.updated_at else None,
                "wrapper_name": wrapper_name,
                "commands_preview": script.commands or "",
            }
        )
    enabled_devices = (
        Device.query.filter_by(script_execution_enabled=True)
        .order_by(Device.hostname.asc())
        .all()
    )
    devices = [
        {
            "id": device.id,
            "hostname": device.hostname,
            "ip_address": device.ip_address,
            "site": device.site.name if device.site else None,
            "status": device.status or "Unknown",
            "manufacturer": device.manufacturer or "",
            "script_execution_enabled": bool(device.script_execution_enabled),
            "ssh_username": device.ssh_username or "",
            "has_ssh_password": bool(device.ssh_password_secret_id),
        }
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
    allowed, blocked_commands = _validate_script_commands_allow_list(commands)
    if not allowed:
        blocked = ", ".join(blocked_commands[:10])
        raise ExecutionValidationError(
            f"Script contains blocked commands: {blocked}"
        )
    wrapper_name = _script_wrapper_name(script)
    if wrapper_name != "cisco":
        raise ExecutionValidationError(
            "Only Cisco-destined scripts are currently supported in the launcher."
        )
    return script, commands, wrapper_name


def _resolve_execution_targets(
    payload: dict[str, Any],
    *,
    require_host_key_approval: bool,
    actor_id: int | None,
) -> tuple[list[ExecutionTarget], list[dict[str, object]], int]:
    """Resolve execution targets from either explicit targets or device_ids."""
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
    persist_credentials = bool(payload.get("save_ssh_credentials"))
    should_persist = persist_credentials and bool(provided_username or provided_password)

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

        ssh_username = provided_username or (device.ssh_username or "").strip() or None
        ssh_password = provided_password or (device.ssh_password or "")
        if not ssh_username or not ssh_password:
            credential_errors.append(device.hostname or host)
            continue

        approved_key = find_approved_host_key(host, target_port)
        if not approved_key and not require_host_key_approval:
            approved_key = _auto_learn_approved_host_key(
                host=host,
                port=target_port,
                actor_id=actor_id,
            )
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
                "manufacturer": device.manufacturer,
                "is_cisco": True,
                "script_execution_enabled": bool(device.script_execution_enabled),
                "has_approved_host_key": bool(approved_key),
            }
        )
        if should_persist:
            if provided_username:
                device.ssh_username = provided_username
            if provided_password:
                device.ssh_password = provided_password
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


def _fetch_remote_host_key(host: str, port: int, timeout_seconds: int = 8) -> tuple[str, str]:
    """Return remote SSH host key as (key_type, base64_key_data)."""
    try:
        import paramiko  # type: ignore
    except Exception as exc:  # pragma: no cover - optional dependency guard
        raise RuntimeError(f"Paramiko is unavailable: {exc}") from exc

    sock = None
    transport = None
    try:
        sock = socket.create_connection((host, int(port)), timeout=max(timeout_seconds, 1))
        transport = paramiko.Transport(sock)
        transport.start_client(timeout=max(timeout_seconds, 1))
        remote_key = transport.get_remote_server_key()
        if not remote_key:
            raise RuntimeError("Remote server did not present an SSH host key.")
        key_type = str(remote_key.get_name() or "").strip()
        key_data = str(remote_key.get_base64() or "").strip()
        if not key_type or not key_data:
            raise RuntimeError("Remote server key was empty.")
        return key_type, key_data
    except Exception as exc:
        raise RuntimeError(f"Unable to fetch SSH host key: {exc}") from exc
    finally:
        if transport is not None:
            try:
                transport.close()
            except Exception:
                pass
        if sock is not None:
            try:
                sock.close()
            except Exception:
                pass


def _auto_learn_approved_host_key(
    *,
    host: str,
    port: int,
    actor_id: int | None,
) -> SshHostKey | None:
    """Best-effort TOFU host-key learning when approval enforcement is disabled."""
    try:
        key_type, key_data = _fetch_remote_host_key(host, port)
        host_key, created = enroll_host_key(
            hostname=host,
            port=port,
            key_type=key_type,
            key_data=key_data,
            source="auto-tofu",
            comment="Auto-learned by script launcher (host key approval disabled).",
        )
        if created:
            db.session.add(host_key)
        set_host_key_status(
            host_key=host_key,
            status="approved",
            actor_id=actor_id,
            comment="Auto-approved by script launcher (host key approval disabled).",
        )
        db.session.commit()
        record_audit_event(
            actor_id=actor_id,
            event_type="ssh_host_key_auto_approved",
            entity_type="ssh_host_key",
            entity_id=host_key.id,
            details={
                "hostname": host_key.hostname,
                "port": host_key.port,
                "fingerprint_sha256": host_key.fingerprint_sha256,
                "source": "script_launcher",
            },
            ip_address=get_client_ip(),
        )
        return host_key
    except Exception:
        db.session.rollback()
        return None


def _set_script_launcher_state(
    *,
    docker_connected: bool | None = None,
    docker_message: str | None = None,
    execution_mode: str | None = None,
    execution_state: str | None = None,
    execution_id: str | None = None,
    execution_script_name: str | None = None,
) -> dict[str, object]:
    """Update launcher runtime state and emit websocket update."""
    with _SCRIPT_LAUNCHER_STATE_LOCK:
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
) -> None:
    """Emit line-by-line script execution output to launcher clients."""
    socketio.emit(
        "script_execution_output",
        {
            "execution_id": execution_id,
            "stream": stream,
            "line": line,
            "timestamp": datetime.utcnow().isoformat() + "Z",
        },
    )


def _current_script_launcher_state() -> dict[str, object]:
    """Return current script launcher runtime state."""
    with _SCRIPT_LAUNCHER_STATE_LOCK:
        return dict(_SCRIPT_LAUNCHER_STATE)


def _check_docker_runtime(timeout_seconds: int = 2) -> tuple[bool, str]:
    """Check launcher runtime readiness for wrapper-based execution."""
    runtime = str(current_app.config.get("SCRIPT_SANDBOX_RUNTIME", "wrapper")).strip().lower()
    if runtime in {"wrapper", "docker"}:
        try:
            import paramiko  # noqa: F401
        except Exception as exc:
            return False, f"SSH wrapper unavailable: {exc}"
        return True, "Cisco SSH wrapper runtime ready."

    try:
        result = subprocess.run(
            ["docker", "version", "--format", "{{.Server.Version}}"],
            capture_output=True,
            text=True,
            check=False,
            timeout=max(timeout_seconds, 1),
        )
    except FileNotFoundError:
        return False, "Docker CLI is not available."
    except subprocess.TimeoutExpired:
        return False, "Docker check timed out."

    if result.returncode != 0:
        stderr = (result.stderr or "").strip()
        if not stderr:
            stderr = "Docker daemon not reachable."
        return False, stderr
    version = (result.stdout or "").strip() or "unknown"
    return True, f"Docker server version {version}."


def _persist_script_execution(
    *,
    execution_id: str,
    script: Script,
    actor_id: int | None,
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
) -> ScriptExecution:
    """Persist an execution record for history views."""
    run = ScriptExecution(
        execution_id=execution_id,
        script_id=script.id,
        script_version=script.version,
        script_name=script.name,
        requested_by_id=actor_id,
        status=status,
        target_count=len(targets),
        command_count=command_count,
        runtime=runtime,
        device_targets=targets,
        output_summary=output_summary,
        stdout=stdout,
        stderr=stderr,
        exit_code=exit_code,
        duration_seconds=duration_seconds,
        started_at=started_at,
        completed_at=completed_at,
    )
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


@bp.route("/api/script_launcher/status", methods=["GET"])
@execution_enabled_required(response_mode="json")
def script_launcher_status():
    refresh = (request.args.get("refresh") or "").strip().lower() in {"1", "true", "yes"}
    if refresh:
        docker_ok, docker_message = _check_docker_runtime()
        payload = _set_script_launcher_state(
            docker_connected=docker_ok,
            docker_message=docker_message,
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

    current_app.config["SCRIPT_SANDBOX_DRY_RUN"] = dry_run
    mode = _current_sandbox_mode()
    docker_ok, docker_message = _check_docker_runtime()
    payload_out = _set_script_launcher_state(
        docker_connected=docker_ok,
        docker_message=docker_message,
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


@bp.route("/api/script_launcher/execute", methods=["POST"])
@execution_enabled_required(response_mode="json")
def script_launcher_execute():
    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        payload = {}
    actor_id = current_user.id if current_user.is_authenticated else None
    require_host_key_approval = bool(
        current_app.config.get("SCRIPT_SANDBOX_REQUIRE_HOST_KEY_APPROVAL", True)
    )
    updated_credentials = 0
    try:
        script, commands, wrapper_name = _resolve_execution_commands(payload)
        targets, target_metadata, updated_credentials = _resolve_execution_targets(
            payload,
            require_host_key_approval=require_host_key_approval,
            actor_id=actor_id,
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

    execution_id = new_execution_id()
    _set_script_launcher_state(
        execution_state="running",
        execution_id=execution_id,
        execution_script_name=script.name,
    )
    started_at = datetime.utcnow()
    sandbox_request = SandboxExecutionRequest(
        execution_id=execution_id,
        script_name=script.name,
        commands=commands,
        targets=targets,
        requested_by=actor_id,
        wrapper_name=wrapper_name,
    )
    def _stream_handler(stream: str, line: str) -> None:
        _emit_script_execution_output(
            execution_id=execution_id,
            stream=stream,
            line=line,
        )

    try:
        sandbox_result = launch_sandbox_execution(
            sandbox_request,
            current_app.config,
            output_handler=_stream_handler,
        )
    except SandboxExecutionError as exc:
        completed_at = datetime.utcnow()
        _set_script_launcher_state(
            execution_state="failed",
            execution_id=execution_id,
            execution_script_name=script.name,
        )
        _persist_script_execution(
            execution_id=execution_id,
            script=script,
            actor_id=actor_id,
            status="failed",
            targets=target_metadata,
            command_count=len(commands),
            runtime=str(current_app.config.get("SCRIPT_SANDBOX_RUNTIME", "wrapper")),
            stdout="",
            stderr=str(exc),
            exit_code=None,
            duration_seconds=0.0,
            started_at=started_at,
            completed_at=completed_at,
            output_summary=None,
        )
        record_audit_event(
            actor_id=actor_id,
            event_type="execution_attempt_denied",
            entity_type="script_execution",
            details={
                "reason": "sandbox_unavailable",
                "message": str(exc),
                "execution_id": execution_id,
                "target_count": len(targets),
                "command_count": len(commands),
                "wrapper_name": wrapper_name,
                "endpoint": request.endpoint,
                "method": request.method,
                "path": request.path,
            },
            ip_address=get_client_ip(),
        )
        return jsonify({"ok": False, "error": str(exc)}), 503

    event_type = "execution_sandbox_started"
    if sandbox_result.ok and not sandbox_result.started:
        event_type = "execution_sandbox_prepared"
    elif not sandbox_result.ok:
        event_type = "execution_sandbox_failed"

    completed_at = datetime.utcnow()
    status = "completed" if sandbox_result.ok else "failed"
    _set_script_launcher_state(
        execution_state="completed" if sandbox_result.ok else "failed",
        execution_id=sandbox_result.execution_id,
        execution_script_name=script.name,
    )
    _persist_script_execution(
        execution_id=sandbox_result.execution_id,
        script=script,
        actor_id=actor_id,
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
        output_summary=_extract_execution_output_summary(sandbox_result.stdout),
    )
    record_audit_event(
        actor_id=actor_id,
        event_type=event_type,
        entity_type="script_execution",
        details={
            "execution_id": sandbox_result.execution_id,
            "script_name": script.name,
            "script_id": script.id,
            "script_version": script.version,
            "target_count": len(targets),
            "command_count": len(commands),
            "wrapper_name": wrapper_name,
            "updated_credentials": updated_credentials,
            "sandbox_runtime": sandbox_result.runtime,
            "sandbox_started": sandbox_result.started,
            "sandbox_exit_code": sandbox_result.exit_code,
            "duration_seconds": round(sandbox_result.duration_seconds, 4),
        },
        ip_address=get_client_ip(),
    )

    status_code = 202 if sandbox_result.ok else 502
    return (
        jsonify(
            {
                "ok": sandbox_result.ok,
                "execution_id": sandbox_result.execution_id,
                "script_id": script.id,
                "script_name": script.name,
                "script_version": script.version,
                "sandbox_runtime": sandbox_result.runtime,
                "wrapper_name": wrapper_name,
                "execution_started": sandbox_result.started,
                "command_count": len(commands),
                "target_count": len(targets),
                "updated_credentials": updated_credentials,
                "duration_seconds": round(sandbox_result.duration_seconds, 4),
                "exit_code": sandbox_result.exit_code,
                "stdout": sandbox_result.stdout,
                "stderr": sandbox_result.stderr,
            }
        ),
        status_code,
    )


@bp.route("/backups_and_configs")
def backups_and_configs():
    return render_template("backups_and_configs.html")


@bp.route("/history")
def history():
    runs = (
        ScriptExecution.query.order_by(ScriptExecution.created_at.desc())
        .limit(500)
        .all()
    )
    execution_runs: list[dict[str, object]] = []
    for run in runs:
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
            }
        )
    return render_template("history.html", execution_runs=execution_runs)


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


