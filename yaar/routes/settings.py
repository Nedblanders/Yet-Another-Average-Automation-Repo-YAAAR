from __future__ import annotations

from datetime import datetime, timedelta
import logging
from pathlib import Path
import sqlite3
import tempfile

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
from sqlalchemy import func
from werkzeug.utils import secure_filename

from yaar.access_control import get_client_ip, require_admin
from yaar.app_config import configure_logging, get_config_path, load_config
from yaar.audit import record_audit_event
from yaar.extensions import db
from yaar.forms import (
    DatabaseBackupForm,
    DatabaseCleanupForm,
    LoggingSettingsForm,
    MibUploadForm,
    PASSWORD_POLICY_MESSAGE,
    PasswordManagementForm,
    ServiceControlForm,
    SiteHealthMonitoringForm,
    SnmpDefaultsForm,
    SnmpProfileForm,
    SnmpSettingsForm,
    UserCreateForm,
)
from yaar.mib_compiler import compile_mibs_subprocess
from yaar.models import (
    AuditEvent,
    Device,
    PollerCommand,
    PollerLease,
    PollerNode,
    SecretStore,
    SnmpOidProfile,
    SshHostKey,
    User,
)
from yaar.routes import bp
from yaar.secret_rotation import (
    normalize_secret_type,
    rotate_device_secret,
    stale_secret_summary,
    supported_secret_types,
)
from yaar.socketio_broker import get_socketio_broker_health
from yaar.ssh_host_keys import (
    compute_sha256_fingerprint,
    enroll_host_key,
    find_approved_host_key,
    normalize_host_key_input,
    set_host_key_status,
)

logger = logging.getLogger(__name__)


def _require_admin() -> ResponseReturnValue | None:
    """Return an admin-required denial response for page requests."""
    return require_admin(response_mode="html")


def _parse_csv(raw: str) -> list[str]:
    if not raw:
        return []
    return [item.strip() for item in raw.split(",") if item.strip()]


def _parse_profile_oids(raw: str) -> list[dict[str, str]]:
    if not raw:
        return []
    if "\n" not in raw and "," in raw:
        items = [item.strip() for item in raw.split(",") if item.strip()]
    else:
        items = [line.strip() for line in raw.splitlines() if line.strip()]
    entries: list[dict[str, str]] = []
    for item in items:
        parts = [part.strip() for part in item.split("|")]
        oid = parts[0] if parts else ""
        if not oid:
            continue
        entry: dict[str, str] = {"oid": oid}
        if len(parts) > 1 and parts[1]:
            entry["label"] = parts[1]
        if len(parts) > 2 and parts[2]:
            entry["metric"] = parts[2]
        if len(parts) > 3 and parts[3]:
            entry["data_type"] = parts[3]
        if len(parts) > 4 and parts[4]:
            entry["unit"] = parts[4]
        entries.append(entry)
    return entries


def _format_profile_oids(entries: list[dict[str, str]]) -> str:
    lines = []
    for entry in entries or []:
        oid = entry.get("oid", "")
        if not oid:
            continue
        parts = [oid]
        for key in ("label", "metric", "data_type", "unit"):
            value = entry.get(key)
            if value:
                parts.append(str(value))
            else:
                parts.append("")
        while parts and parts[-1] == "":
            parts.pop()
        lines.append("|".join(parts))
    return "\n".join(lines)


def _is_mib_compiler_available() -> bool:
    try:
        import importlib.util

        return importlib.util.find_spec("pysmi") is not None
    except Exception:
        return False


def _summarize_compiler_output(output: str) -> str:
    if not output:
        return "MIB compilation failed."
    lines = [line.strip() for line in output.splitlines() if line.strip()]
    summary = lines[0] if lines else output.strip()
    if len(summary) > 300:
        summary = summary[:297] + "..."
    return summary


def _enqueue_poller_command(
    action: str,
    *,
    source: str = "settings",
) -> tuple[bool, str]:
    action = (action or "").strip().lower()
    if not action:
        return False, "Poller command action is required."
    try:
        if action == "reload_config":
            existing = (
                PollerCommand.query.filter(
                    PollerCommand.action == "reload_config",
                    PollerCommand.status.in_(["queued", "running"]),
                )
                .order_by(PollerCommand.created_at.desc(), PollerCommand.id.desc())
                .first()
            )
            if existing:
                logger.debug(
                    "Poller command coalesced: existing reload command id=%s status=%s source=%s",
                    existing.id,
                    existing.status,
                    source,
                )
                return (
                    True,
                    f"Poller config apply already pending (id={existing.id}, status={existing.status}).",
                )
        command = PollerCommand(
            action=action,
            status="queued",
            source=source,
            requested_by_user_id=current_user.id if current_user.is_authenticated else None,
            requested_by_username=(
                current_user.username if current_user.is_authenticated else None
            ),
        )
        db.session.add(command)
        db.session.commit()
        logger.info(
            "Queued poller command id=%s action=%s source=%s requested_by=%s",
            command.id,
            action,
            source,
            command.requested_by_username or "system",
        )
    except Exception as exc:
        db.session.rollback()
        logger.exception("Failed to queue poller command action=%s source=%s", action, source)
        return False, f"Failed to queue poller command: {exc}"
    return True, f"Poller command queued (id={command.id}, action={action})."


def _resolve_log_file_path(raw_path: str) -> Path | None:
    candidate = (raw_path or "").strip()
    if not candidate:
        return None
    log_path = Path(candidate)
    if not log_path.is_absolute():
        log_path = get_config_path().parent / log_path
    return log_path


def _resolve_sqlite_database_path() -> Path | None:
    database_uri = str(current_app.config.get("SQLALCHEMY_DATABASE_URI", "")).strip()
    if not database_uri.startswith("sqlite:///"):
        return None
    raw_path = database_uri.removeprefix("sqlite:///").strip()
    if not raw_path or raw_path == ":memory:":
        return None
    db_path = Path(raw_path)
    if db_path.is_absolute():
        return db_path
    instance_path = Path(current_app.instance_path)
    instance_candidate = instance_path / db_path
    if instance_candidate.exists():
        return instance_candidate
    config_candidate = get_config_path().parent / db_path
    if config_candidate.exists():
        return config_candidate
    return instance_candidate


def _format_bytes(num_bytes: int | None) -> str:
    if num_bytes is None:
        return "-"
    value = float(max(0, num_bytes))
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if value < 1024.0 or unit == "TB":
            return f"{value:.1f} {unit}"
        value /= 1024.0
    return f"{num_bytes} B"


def _format_age(seconds: int | None) -> str:
    if seconds is None:
        return "unknown"
    if seconds < 60:
        return f"{seconds}s ago"
    minutes, rem_seconds = divmod(seconds, 60)
    if minutes < 60:
        return f"{minutes}m {rem_seconds}s ago"
    hours, rem_minutes = divmod(minutes, 60)
    if hours < 24:
        return f"{hours}h {rem_minutes}m ago"
    days, rem_hours = divmod(hours, 24)
    return f"{days}d {rem_hours}h ago"


def _safe_int(value: object, default: int, *, minimum: int = 0) -> int:
    try:
        parsed = int(value)
    except (TypeError, ValueError):
        parsed = default
    return max(minimum, parsed)


def _build_security_policy_summary() -> dict[str, object]:
    rotation_days = _safe_int(
        current_app.config.get("SECRET_ROTATION_MAX_AGE_DAYS", 90),
        90,
        minimum=1,
    )
    audit_retention_days = _safe_int(
        current_app.config.get("AUDIT_EVENT_RETENTION_DAYS", 3650),
        3650,
        minimum=1,
    )
    audit_archive_path = str(
        current_app.config.get("AUDIT_EVENT_ARCHIVE_PATH", "instance/audit_archive")
    ).strip() or "instance/audit_archive"

    rotation_summary = stale_secret_summary(rotation_days)
    cutoff = datetime.utcnow() - timedelta(days=audit_retention_days)
    archive_due_count = AuditEvent.query.filter(
        AuditEvent.created_at < cutoff
    ).count()

    return {
        "rotation_days": rotation_days,
        "rotation_summary": rotation_summary,
        "audit_retention_days": audit_retention_days,
        "audit_archive_path": audit_archive_path,
        "audit_archive_due_count": int(archive_due_count),
    }


def _poller_runtime_thresholds() -> tuple[int, int]:
    heartbeat_interval = max(
        5,
        int(current_app.config.get("POLLER_HEARTBEAT_SECONDS", 15) or 15),
    )
    healthy_threshold = max(15, heartbeat_interval * 2)
    stale_threshold = healthy_threshold * 4
    return healthy_threshold, stale_threshold


def _build_poller_status() -> dict[str, object]:
    now = datetime.utcnow()
    latest_node = None
    scheduler_lease = None
    active_node_count = 0
    latest_poller_command = None
    latest_reload_command = None
    pending_reload_count = 0
    db_query_error = None
    try:
        latest_node = (
            PollerNode.query.order_by(
                PollerNode.last_heartbeat_at.desc(),
                PollerNode.updated_at.desc(),
            ).first()
        )
        scheduler_lease = PollerLease.query.get("scheduler")
        healthy_threshold, _stale_threshold = _poller_runtime_thresholds()
        active_cutoff = now - timedelta(seconds=healthy_threshold)
        active_node_count = PollerNode.query.filter(
            PollerNode.last_heartbeat_at.is_not(None),
            PollerNode.last_heartbeat_at >= active_cutoff,
        ).count()
        latest_poller_command = (
            PollerCommand.query.order_by(
                PollerCommand.created_at.desc(),
                PollerCommand.id.desc(),
            ).first()
        )
        latest_reload_command = (
            PollerCommand.query.filter_by(action="reload_config")
            .order_by(PollerCommand.created_at.desc(), PollerCommand.id.desc())
            .first()
        )
        pending_reload_count = PollerCommand.query.filter(
            PollerCommand.action == "reload_config",
            PollerCommand.status.in_(["queued", "running"]),
        ).count()
    except Exception as exc:
        db_query_error = str(exc)

    heartbeat_at = latest_node.last_heartbeat_at if latest_node else None
    heartbeat_age_seconds: int | None = None
    runtime_status = "Unknown"
    runtime_status_class = "secondary"
    runtime_status_detail = "No poller heartbeat has been recorded yet."

    if heartbeat_at:
        heartbeat_age_seconds = max(0, int((now - heartbeat_at).total_seconds()))
        healthy_threshold, stale_threshold = _poller_runtime_thresholds()
        if heartbeat_age_seconds <= healthy_threshold:
            runtime_status = "Online"
            runtime_status_class = "success"
        elif heartbeat_age_seconds <= stale_threshold:
            runtime_status = "Stale"
            runtime_status_class = "warning"
        else:
            runtime_status = "Offline"
            runtime_status_class = "danger"
        leader_detail = ""
        if (
            scheduler_lease
            and scheduler_lease.holder_node_id
            and scheduler_lease.lease_expires_at
            and scheduler_lease.lease_expires_at >= now
        ):
            leader_detail = f" Scheduler leader: {scheduler_lease.holder_node_id}."
        node_label = "unknown"
        if latest_node is not None:
            node_label = latest_node.node_name or latest_node.node_id or "unknown"
        runtime_status_detail = (
            f"Latest node {node_label} heartbeat {_format_age(heartbeat_age_seconds)} "
            f"({heartbeat_at.strftime('%Y-%m-%d %H:%M:%S')} UTC). "
            f"Active nodes: {int(active_node_count)}."
            f"{leader_detail}"
        )

    poller_config_synced = True
    poller_config_status = "Synced"
    poller_config_status_class = "success"
    poller_config_detail = "No pending configuration apply commands."
    poller_config_progress = 100
    poller_config_progress_class = "success"
    poller_config_progress_animated = False
    poller_config_progress_visible = False
    poller_update_required = False
    poller_update_required_message = ""

    if db_query_error:
        runtime_status_detail = f"Poller status unavailable: {db_query_error}"
        poller_config_synced = False
        poller_config_status = "Not Synced"
        poller_config_status_class = "secondary"
        poller_config_detail = f"Poller command status unavailable: {db_query_error}"
        poller_config_progress = 0
        poller_config_progress_class = "secondary"
        poller_update_required = True
        poller_update_required_message = (
            "Poller update required: unable to determine command state."
        )

    if latest_reload_command:
        status = (latest_reload_command.status or "").strip().lower()
        if status == "completed":
            poller_config_synced = True
            poller_config_status = "Synced"
            poller_config_status_class = "success"
            poller_config_progress = 100
            poller_config_progress_class = "success"
            poller_config_progress_animated = False
            completed_at = latest_reload_command.completed_at
            if completed_at:
                poller_config_detail = (
                    "Last apply completed "
                    f"{_format_age(max(0, int((now - completed_at).total_seconds())))} "
                    f"({completed_at.strftime('%Y-%m-%d %H:%M:%S')} UTC)."
                )
            else:
                poller_config_detail = "Last apply completed successfully."
        elif status == "queued":
            poller_config_synced = False
            poller_config_status = "Not Synced"
            poller_config_status_class = "warning"
            poller_config_progress = 20
            poller_config_progress_class = "warning"
            poller_config_progress_animated = True
            poller_config_detail = (
                f"{pending_reload_count} configuration apply command(s) pending."
            )
            poller_update_required = True
            poller_update_required_message = (
                "Poller update required: configuration changes are pending apply."
            )
        elif status == "running":
            poller_config_synced = False
            poller_config_status = "Not Synced"
            poller_config_status_class = "info"
            poller_config_progress = 65
            poller_config_progress_class = "info"
            poller_config_progress_animated = True
            poller_config_detail = "Poller is processing a configuration apply command."
            poller_update_required = True
            poller_update_required_message = (
                "Poller update required: configuration apply is in progress."
            )
        elif status == "failed":
            poller_config_synced = False
            poller_config_status = "Not Synced"
            poller_config_status_class = "danger"
            poller_config_progress = 100
            poller_config_progress_class = "danger"
            poller_config_progress_animated = False
            poller_config_detail = (
                latest_reload_command.error_message
                or "Last configuration apply command failed."
            )
            poller_update_required = True
            poller_update_required_message = (
                "Poller update required: the last configuration apply failed."
            )

    if pending_reload_count > 0:
        poller_config_synced = False
        if poller_config_status == "Synced":
            poller_config_status = "Not Synced"
            poller_config_status_class = "warning"
            poller_config_progress = 20
            poller_config_progress_class = "warning"
            poller_config_progress_animated = True
            poller_config_detail = (
                f"{pending_reload_count} configuration apply command(s) pending."
            )
            poller_update_required = True
            poller_update_required_message = (
                "Poller update required: configuration changes are pending apply."
            )

    poller_config_progress_visible = poller_update_required

    return {
        "poller_state": latest_node,
        "poller_node": latest_node,
        "poller_active_node_count": int(active_node_count),
        "poller_scheduler_lease": scheduler_lease,
        "latest_poller_command": latest_poller_command,
        "poller_runtime_status": runtime_status,
        "poller_runtime_status_class": runtime_status_class,
        "poller_runtime_status_detail": runtime_status_detail,
        "poller_runtime_heartbeat_at": heartbeat_at,
        "poller_runtime_heartbeat_age_seconds": heartbeat_age_seconds,
        "poller_config_synced": poller_config_synced,
        "poller_config_status": poller_config_status,
        "poller_config_status_class": poller_config_status_class,
        "poller_config_detail": poller_config_detail,
        "poller_config_progress": poller_config_progress,
        "poller_config_progress_class": poller_config_progress_class,
        "poller_config_progress_animated": poller_config_progress_animated,
        "poller_config_progress_visible": poller_config_progress_visible,
        "poller_update_required": poller_update_required,
        "poller_update_required_message": poller_update_required_message,
        # Backward-compatible keys used by current template wiring.
        "poller_apply_status": poller_config_status,
        "poller_apply_status_class": poller_config_status_class,
        "poller_apply_status_detail": poller_config_detail,
        "poller_restart_required": poller_update_required,
        "poller_restart_required_message": poller_update_required_message,
    }


def _build_poller_status_payload(poller_status: dict[str, object]) -> dict[str, object]:
    heartbeat_at = poller_status.get("poller_runtime_heartbeat_at")
    latest_command = poller_status.get("latest_poller_command")
    payload = {
        "ok": True,
        "poller_runtime_status": poller_status.get("poller_runtime_status"),
        "poller_runtime_status_class": poller_status.get("poller_runtime_status_class"),
        "poller_runtime_status_detail": poller_status.get("poller_runtime_status_detail"),
        "poller_runtime_heartbeat_age_seconds": poller_status.get(
            "poller_runtime_heartbeat_age_seconds"
        ),
        "poller_config_synced": bool(poller_status.get("poller_config_synced")),
        "poller_config_status": poller_status.get("poller_config_status"),
        "poller_config_status_class": poller_status.get("poller_config_status_class"),
        "poller_config_detail": poller_status.get("poller_config_detail"),
        "poller_config_progress": int(poller_status.get("poller_config_progress") or 0),
        "poller_config_progress_class": poller_status.get(
            "poller_config_progress_class"
        ),
        "poller_config_progress_animated": bool(
            poller_status.get("poller_config_progress_animated")
        ),
        "poller_config_progress_visible": bool(
            poller_status.get("poller_config_progress_visible")
        ),
        "poller_update_required": bool(poller_status.get("poller_update_required")),
        "poller_update_required_message": poller_status.get(
            "poller_update_required_message"
        ),
        "server_time_utc": datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S"),
    }
    if isinstance(heartbeat_at, datetime):
        payload["poller_runtime_heartbeat_at"] = heartbeat_at.strftime(
            "%Y-%m-%d %H:%M:%S"
        )
    else:
        payload["poller_runtime_heartbeat_at"] = None
    if latest_command is not None:
        payload["latest_poller_command"] = {
            "id": latest_command.id,
            "action": latest_command.action,
            "status": latest_command.status,
            "source": latest_command.source,
            "created_at": latest_command.created_at.strftime("%Y-%m-%d %H:%M:%S")
            if latest_command.created_at
            else None,
            "completed_at": latest_command.completed_at.strftime("%Y-%m-%d %H:%M:%S")
            if latest_command.completed_at
            else None,
            "result_message": latest_command.result_message,
            "error_message": latest_command.error_message,
        }
    else:
        payload["latest_poller_command"] = None
    return payload


def _write_logging_config(form: LoggingSettingsForm) -> None:
    config = load_config(include_local_overrides=False)
    if not config.has_section("logging"):
        config.add_section("logging")
    level = (form.level.data or "INFO").strip().upper()
    if level not in {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}:
        level = "INFO"
    config.set("logging", "level", level)
    config.set("logging", "file", (form.file.data or "").strip())
    config.set(
        "logging",
        "format",
        (form.format.data or "%(asctime)s [%(levelname)s] %(name)s: %(message)s").strip(),
    )
    config.set(
        "logging",
        "date_format",
        (form.date_format.data or "%Y-%m-%d %H:%M:%S").strip(),
    )
    with open(get_config_path(), "w", encoding="utf-8") as handle:
        config.write(handle)
    configure_logging(config)


def _database_backup_directory() -> Path:
    return Path(current_app.instance_path) / "backups" / "database"


def _create_database_backup() -> tuple[bool, str]:
    db_path = _resolve_sqlite_database_path()
    if db_path is None:
        return False, "Database backup is only available for SQLite."
    if not db_path.exists():
        return False, f"SQLite database not found: {db_path}"
    backup_dir = _database_backup_directory()
    backup_dir.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
    destination = backup_dir / f"database_{timestamp}.sqlite"
    source = None
    target = None
    try:
        source = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
        target = sqlite3.connect(str(destination))
        source.backup(target)
    except Exception as exc:
        if destination.exists():
            destination.unlink(missing_ok=True)
        return False, f"Database backup failed: {exc}"
    finally:
        if target is not None:
            target.close()
        if source is not None:
            source.close()
    return True, f"Database backup created: {destination.name}"


def _run_database_cleanup() -> tuple[bool, str]:
    db_path = _resolve_sqlite_database_path()
    if db_path is None:
        return False, "Database cleanup is only available for SQLite."
    if not db_path.exists():
        return False, f"SQLite database not found: {db_path}"
    try:
        db.session.remove()
        connection = sqlite3.connect(str(db_path))
        try:
            connection.execute("PRAGMA wal_checkpoint(TRUNCATE)")
            connection.execute("VACUUM")
        finally:
            connection.close()
    except Exception as exc:
        return False, f"Database cleanup failed: {exc}"
    return True, "Database cleanup finished (WAL checkpoint + VACUUM)."


def _list_database_backups(limit: int = 10) -> list[dict[str, str | int]]:
    backup_dir = _database_backup_directory()
    if not backup_dir.exists():
        return []
    files = [entry for entry in backup_dir.iterdir() if entry.is_file()]
    files.sort(key=lambda item: item.stat().st_mtime, reverse=True)
    backups = []
    for entry in files[:limit]:
        stats = entry.stat()
        backups.append(
            {
                "name": entry.name,
                "size": stats.st_size,
                "size_display": _format_bytes(stats.st_size),
                "updated": datetime.fromtimestamp(stats.st_mtime).strftime(
                    "%Y-%m-%d %H:%M:%S"
                ),
            }
        )
    return backups


def _write_snmp_config(form: SnmpSettingsForm) -> None:
    config = load_config(include_local_overrides=False)
    if not config.has_section("snmp"):
        config.add_section("snmp")
    config.set("snmp", "walk_enabled", "true" if form.walk_enabled.data else "false")
    config.set("snmp", "walk_default_mode", form.walk_default_mode.data)
    if form.walk_interval_hours.data is not None:
        config.set("snmp", "walk_interval_hours", str(form.walk_interval_hours.data))
    if form.walk_retention_days.data is not None:
        config.set("snmp", "walk_retention_days", str(form.walk_retention_days.data))
    config.set("snmp", "walk_root_oids", form.walk_root_oids.data or "")
    if form.walk_max_oids.data is not None:
        config.set("snmp", "walk_max_oids", str(form.walk_max_oids.data))
    config.set(
        "snmp",
        "mib_resolution_enabled",
        "true" if form.mib_resolution_enabled.data else "false",
    )
    config.set("snmp", "mib_modules", (form.mib_modules.data or "").strip())
    with open(get_config_path(), "w", encoding="utf-8") as handle:
        config.write(handle)

    current_app.config["SNMP_WALK_ENABLED"] = bool(form.walk_enabled.data)
    current_app.config["SNMP_WALK_DEFAULT_MODE"] = (
        form.walk_default_mode.data or "on_demand"
    ).strip().lower()
    current_app.config["SNMP_WALK_INTERVAL_HOURS"] = (
        form.walk_interval_hours.data or 24
    )
    current_app.config["SNMP_WALK_RETENTION_DAYS"] = (
        form.walk_retention_days.data or 7
    )
    current_app.config["SNMP_WALK_ROOT_OIDS"] = _parse_csv(form.walk_root_oids.data or "")
    current_app.config["SNMP_WALK_MAX_OIDS"] = form.walk_max_oids.data or 0
    current_app.config["SNMP_MIB_RESOLUTION_ENABLED"] = bool(
        form.mib_resolution_enabled.data
    )
    mib_modules = _parse_csv(form.mib_modules.data or "")
    current_app.config["SNMP_MIB_MODULES"] = mib_modules or None


def _write_snmp_defaults(form: SnmpDefaultsForm) -> None:
    config = load_config(include_local_overrides=False)
    if not config.has_section("snmp"):
        config.add_section("snmp")
    if form.ping_interval_seconds.data is not None:
        config.set(
            "snmp",
            "ping_interval_seconds",
            str(form.ping_interval_seconds.data),
        )
    if form.ping_timeout_seconds.data is not None:
        config.set(
            "snmp",
            "ping_timeout_seconds",
            str(form.ping_timeout_seconds.data),
        )
    if form.ping_failures_offline_threshold.data is not None:
        config.set(
            "snmp",
            "ping_failures_offline_threshold",
            str(form.ping_failures_offline_threshold.data),
        )
    if form.scrape_interval_seconds.data is not None:
        config.set(
            "snmp",
            "scrape_interval_seconds",
            str(form.scrape_interval_seconds.data),
        )
    if form.walk_scheduler_interval_seconds.data is not None:
        config.set(
            "snmp",
            "walk_scheduler_interval_seconds",
            str(form.walk_scheduler_interval_seconds.data),
        )
    if form.latency_high_threshold_ms.data is not None:
        config.set(
            "snmp",
            "latency_high_threshold_ms",
            str(form.latency_high_threshold_ms.data),
        )
    if form.data_retention_days.data is not None:
        config.set(
            "snmp",
            "data_retention_days",
            str(form.data_retention_days.data),
        )
    if form.data_max_gb.data is not None:
        config.set("snmp", "data_max_gb", str(form.data_max_gb.data))
    if form.max_records.data is not None:
        config.set("snmp", "max_records", str(form.max_records.data))
    if form.poll_max_workers.data is not None:
        config.set("snmp", "poll_max_workers", str(form.poll_max_workers.data))
    if form.poll_global_max_concurrency.data is not None:
        config.set(
            "snmp",
            "poll_global_max_concurrency",
            str(form.poll_global_max_concurrency.data),
        )
    if form.poll_per_device_max_concurrency.data is not None:
        config.set(
            "snmp",
            "poll_per_device_max_concurrency",
            str(form.poll_per_device_max_concurrency.data),
        )
    if form.db_write_retry_attempts.data is not None:
        config.set(
            "snmp",
            "db_write_retry_attempts",
            str(form.db_write_retry_attempts.data),
        )
    if form.db_write_retry_delay_seconds.data is not None:
        config.set(
            "snmp",
            "db_write_retry_delay_seconds",
            str(form.db_write_retry_delay_seconds.data),
        )
    if form.maintenance_window_start.data is not None:
        config.set(
            "snmp",
            "maintenance_window_start",
            str(form.maintenance_window_start.data).strip(),
        )
    if form.maintenance_window_end.data is not None:
        config.set(
            "snmp",
            "maintenance_window_end",
            str(form.maintenance_window_end.data).strip(),
        )
    if form.maintenance_timezone.data is not None:
        config.set(
            "snmp",
            "maintenance_timezone",
            str(form.maintenance_timezone.data).strip(),
        )
    if form.timeout_seconds.data is not None:
        config.set(
            "snmp",
            "timeout_seconds",
            str(form.timeout_seconds.data),
        )
    if form.retries.data is not None:
        config.set("snmp", "retries", str(form.retries.data))
    config.set(
        "snmp",
        "scheduler_enabled",
        "true" if form.scheduler_enabled.data else "false",
    )
    config.set(
        "snmp",
        "poll_stagger_enabled",
        "true" if form.poll_stagger_enabled.data else "false",
    )
    with open(get_config_path(), "w", encoding="utf-8") as handle:
        config.write(handle)

    current_app.config["PING_POLL_INTERVAL_SECONDS"] = max(
        2,
        form.ping_interval_seconds.data
        if form.ping_interval_seconds.data is not None
        else 3,
    )
    current_app.config["PING_TIMEOUT_SECONDS"] = (
        form.ping_timeout_seconds.data
        if form.ping_timeout_seconds.data is not None
        else 1
    )
    current_app.config["PING_FAILURES_OFFLINE_THRESHOLD"] = max(
        1,
        form.ping_failures_offline_threshold.data
        if form.ping_failures_offline_threshold.data is not None
        else 3,
    )
    current_app.config["SNMP_SCRAPE_INTERVAL"] = (
        form.scrape_interval_seconds.data
        if form.scrape_interval_seconds.data is not None
        else 30
    )
    current_app.config["SNMP_WALK_SCHEDULER_INTERVAL_SECONDS"] = (
        form.walk_scheduler_interval_seconds.data
        if form.walk_scheduler_interval_seconds.data is not None
        else 300
    )
    current_app.config["LATENCY_HIGH_THRESHOLD_MS"] = (
        form.latency_high_threshold_ms.data
        if form.latency_high_threshold_ms.data is not None
        else 50
    )
    current_app.config["SNMP_DATA_RETENTION_DAYS"] = (
        form.data_retention_days.data
        if form.data_retention_days.data is not None
        else 14
    )
    current_app.config["SNMP_DATA_MAX_GB"] = (
        form.data_max_gb.data
        if form.data_max_gb.data is not None
        else 5
    )
    current_app.config["SNMP_MAX_RECORDS"] = (
        form.max_records.data
        if form.max_records.data is not None
        else 0
    )
    current_app.config["SNMP_TIMEOUT_SECONDS"] = (
        form.timeout_seconds.data
        if form.timeout_seconds.data is not None
        else 1
    )
    current_app.config["SNMP_RETRIES"] = (
        form.retries.data
        if form.retries.data is not None
        else 1
    )
    current_app.config["POLL_MAX_WORKERS"] = (
        form.poll_max_workers.data
        if form.poll_max_workers.data is not None
        else 0
    )
    current_app.config["POLL_GLOBAL_MAX_CONCURRENCY"] = (
        form.poll_global_max_concurrency.data
        if form.poll_global_max_concurrency.data is not None
        else 0
    )
    current_app.config["POLL_PER_DEVICE_MAX_CONCURRENCY"] = (
        form.poll_per_device_max_concurrency.data
        if form.poll_per_device_max_concurrency.data is not None
        else 2
    )
    current_app.config["DB_WRITE_RETRY_ATTEMPTS"] = (
        form.db_write_retry_attempts.data
        if form.db_write_retry_attempts.data is not None
        else 3
    )
    current_app.config["DB_WRITE_RETRY_DELAY_SECONDS"] = (
        form.db_write_retry_delay_seconds.data
        if form.db_write_retry_delay_seconds.data is not None
        else 1
    )
    current_app.config["MAINTENANCE_WINDOW_START"] = (
        form.maintenance_window_start.data
        if form.maintenance_window_start.data is not None
        else "22:00"
    )
    current_app.config["MAINTENANCE_WINDOW_END"] = (
        form.maintenance_window_end.data
        if form.maintenance_window_end.data is not None
        else "02:00"
    )
    current_app.config["MAINTENANCE_TIMEZONE"] = (
        form.maintenance_timezone.data
        if form.maintenance_timezone.data is not None
        else "Australia/Brisbane"
    )
    current_app.config["SNMP_SCHEDULER_ENABLED"] = bool(
        form.scheduler_enabled.data
    )
    current_app.config["POLL_STAGGER_ENABLED"] = bool(
        form.poll_stagger_enabled.data
    )


def _write_site_health_settings(form: SiteHealthMonitoringForm) -> None:
    config = load_config(include_local_overrides=False)
    if not config.has_section("site_health"):
        config.add_section("site_health")
    config.set("site_health", "status_offline_weight", str(form.status_offline_weight.data))
    config.set("site_health", "status_warning_weight", str(form.status_warning_weight.data))
    config.set("site_health", "status_unknown_weight", str(form.status_unknown_weight.data))
    config.set(
        "site_health",
        "status_maintenance_weight",
        str(form.status_maintenance_weight.data),
    )
    config.set("site_health", "interface_issue_weight", str(form.interface_issue_weight.data))
    config.set("site_health", "latency_issue_weight", str(form.latency_issue_weight.data))
    config.set("site_health", "poller_issue_weight", str(form.poller_issue_weight.data))
    config.set("site_health", "interface_component_cap", str(form.interface_component_cap.data))
    config.set("site_health", "latency_component_cap", str(form.latency_component_cap.data))
    config.set("site_health", "poller_component_cap", str(form.poller_component_cap.data))
    config.set(
        "site_health",
        "ipam_unmuted_warning_weight",
        str(form.ipam_unmuted_warning_weight.data),
    )
    config.set("site_health", "ipam_component_cap", str(form.ipam_component_cap.data))
    config.set("site_health", "warning_threshold", str(form.warning_threshold.data))
    config.set("site_health", "elevated_threshold", str(form.elevated_threshold.data))
    config.set("site_health", "critical_threshold", str(form.critical_threshold.data))
    with open(get_config_path(), "w", encoding="utf-8") as handle:
        config.write(handle)

    current_app.config["SITE_HEALTH_STATUS_OFFLINE_WEIGHT"] = (
        int(form.status_offline_weight.data)
        if form.status_offline_weight.data is not None
        else 35
    )
    current_app.config["SITE_HEALTH_STATUS_WARNING_WEIGHT"] = (
        int(form.status_warning_weight.data)
        if form.status_warning_weight.data is not None
        else 22
    )
    current_app.config["SITE_HEALTH_STATUS_UNKNOWN_WEIGHT"] = (
        int(form.status_unknown_weight.data)
        if form.status_unknown_weight.data is not None
        else 18
    )
    current_app.config["SITE_HEALTH_STATUS_MAINTENANCE_WEIGHT"] = (
        int(form.status_maintenance_weight.data)
        if form.status_maintenance_weight.data is not None
        else 10
    )
    current_app.config["SITE_HEALTH_INTERFACE_ISSUE_WEIGHT"] = (
        int(form.interface_issue_weight.data)
        if form.interface_issue_weight.data is not None
        else 6
    )
    current_app.config["SITE_HEALTH_LATENCY_ISSUE_WEIGHT"] = (
        int(form.latency_issue_weight.data)
        if form.latency_issue_weight.data is not None
        else 8
    )
    current_app.config["SITE_HEALTH_POLLER_ISSUE_WEIGHT"] = (
        int(form.poller_issue_weight.data)
        if form.poller_issue_weight.data is not None
        else 30
    )
    current_app.config["SITE_HEALTH_INTERFACE_COMPONENT_CAP"] = (
        int(form.interface_component_cap.data)
        if form.interface_component_cap.data is not None
        else 20
    )
    current_app.config["SITE_HEALTH_LATENCY_COMPONENT_CAP"] = (
        int(form.latency_component_cap.data)
        if form.latency_component_cap.data is not None
        else 20
    )
    current_app.config["SITE_HEALTH_POLLER_COMPONENT_CAP"] = (
        int(form.poller_component_cap.data)
        if form.poller_component_cap.data is not None
        else 20
    )
    current_app.config["SITE_HEALTH_IPAM_UNMUTED_WARNING_WEIGHT"] = (
        int(form.ipam_unmuted_warning_weight.data)
        if form.ipam_unmuted_warning_weight.data is not None
        else 8
    )
    current_app.config["SITE_HEALTH_IPAM_COMPONENT_CAP"] = (
        int(form.ipam_component_cap.data)
        if form.ipam_component_cap.data is not None
        else 25
    )
    current_app.config["SITE_HEALTH_WARNING_THRESHOLD"] = (
        int(form.warning_threshold.data)
        if form.warning_threshold.data is not None
        else 30
    )
    current_app.config["SITE_HEALTH_ELEVATED_THRESHOLD"] = (
        int(form.elevated_threshold.data)
        if form.elevated_threshold.data is not None
        else 55
    )
    current_app.config["SITE_HEALTH_CRITICAL_THRESHOLD"] = (
        int(form.critical_threshold.data)
        if form.critical_threshold.data is not None
        else 80
    )


@bp.route("/settings", methods=["GET", "POST"])
def settings():
    redirect_response = _require_admin()
    if redirect_response:
        return redirect_response

    snmp_form = SnmpSettingsForm(prefix="snmp")
    defaults_form = SnmpDefaultsForm(prefix="defaults")
    site_health_form = SiteHealthMonitoringForm(prefix="site_health")
    profile_form = SnmpProfileForm(prefix="profile")
    user_form = UserCreateForm(prefix="user")
    password_form = PasswordManagementForm(prefix="password")
    logging_form = LoggingSettingsForm(prefix="logging")
    db_backup_form = DatabaseBackupForm(prefix="db_backup")
    db_cleanup_form = DatabaseCleanupForm(prefix="db_cleanup")
    service_form = ServiceControlForm(prefix="service")
    mib_form = MibUploadForm(prefix="mib")

    users = User.query.order_by(User.username).all()
    devices_for_rotation = Device.query.order_by(Device.hostname.asc()).all()
    password_form.user_id.choices = [
        (user.id, f"{user.username} ({'Admin' if user.is_admin else 'User'})")
        for user in users
    ]

    if snmp_form.submit.data and snmp_form.validate_on_submit():
        _write_snmp_config(snmp_form)
        flash("SNMP settings updated.", "success")
        ok, message = _enqueue_poller_command("reload_config", source="snmp_settings")
        flash(message, "success" if ok else "warning")
        return redirect(url_for("main.settings"))

    if defaults_form.submit.data and defaults_form.validate_on_submit():
        ping_interval = defaults_form.ping_interval_seconds.data
        if ping_interval is None:
            ping_interval = current_app.config.get("PING_POLL_INTERVAL_SECONDS", 3)
        ping_timeout = defaults_form.ping_timeout_seconds.data
        if ping_timeout is None:
            ping_timeout = current_app.config.get("PING_TIMEOUT_SECONDS", 1)
        try:
            ping_interval = int(ping_interval)
        except (TypeError, ValueError):
            ping_interval = None
        try:
            ping_timeout = int(ping_timeout)
        except (TypeError, ValueError):
            ping_timeout = None
        if (
            ping_interval is not None
            and ping_timeout is not None
            and ping_timeout >= ping_interval
        ):
            defaults_form.ping_timeout_seconds.errors.append(
                "Ping timeout must be less than the ping polling interval."
            )
        else:
            _write_snmp_defaults(defaults_form)
            flash("Default polling settings updated.", "success")
            ok, message = _enqueue_poller_command(
                "reload_config",
                source="polling_defaults",
            )
            flash(message, "success" if ok else "warning")
            return redirect(url_for("main.settings"))
    if defaults_form.submit.data and defaults_form.errors:
        errors = []
        for field_errors in defaults_form.errors.values():
            errors.extend(field_errors)
        message = "Default polling settings validation failed."
        if errors:
            message = f"{message} {' '.join(errors)}"
        flash(message, "warning")

    if site_health_form.submit.data and site_health_form.validate_on_submit():
        _write_site_health_settings(site_health_form)
        flash("Site health monitoring settings updated.", "success")
        return redirect(url_for("main.settings"))
    elif site_health_form.submit.data and site_health_form.errors:
        flash(
            "Site health monitoring settings validation failed. Please review the highlighted fields.",
            "warning",
        )

    if profile_form.submit.data and profile_form.validate_on_submit():
        profile_id_raw = profile_form.profile_id.data or ""
        profile_id = int(profile_id_raw) if profile_id_raw.isdigit() else None
        if profile_id:
            profile = SnmpOidProfile.query.get(profile_id)
            if not profile:
                flash("SNMP profile not found.", "warning")
                return redirect(url_for("main.settings"))
        else:
            profile = SnmpOidProfile()
            db.session.add(profile)

        profile.name = profile_form.name.data.strip()
        profile.vendor = profile_form.vendor.data.strip()
        profile.sysobjectid_prefix = (
            profile_form.sysobjectid_prefix.data.strip() or None
        )
        profile.temperature_oid = (
            profile_form.temperature_oid.data.strip() or None
        )
        profile.default_oids = _parse_profile_oids(profile_form.default_oids.data or "")
        db.session.commit()
        flash("SNMP profile saved.", "success")
        return redirect(url_for("main.settings"))

    if user_form.submit.data and user_form.validate_on_submit():
        username = user_form.username.data.strip()
        username_lower = username.lower()
        email = user_form.email.data.strip().lower()
        if User.query.filter(func.lower(User.username) == username_lower).first():
            flash("Username already exists.", "warning")
        elif User.query.filter(func.lower(User.email) == email).first():
            flash("Email already exists.", "warning")
        else:
            user = User(
                username=username,
                email=email,
                is_admin=bool(user_form.is_admin.data),
            )
            user.set_password(user_form.password.data)
            db.session.add(user)
            db.session.commit()
            flash("User added.", "success")
            return redirect(url_for("main.settings"))
    elif user_form.submit.data and user_form.errors:
        flash("User form validation failed. Please review the highlighted fields.", "warning")

    if password_form.submit.data:
        if not password_form.user_id.choices:
            flash("No users available for password reset.", "warning")
        elif password_form.validate_on_submit():
            target_user = db.session.get(User, password_form.user_id.data)
            if not target_user:
                flash("User not found.", "warning")
            else:
                target_user.set_password(password_form.password.data)
                db.session.commit()
                flash(f"Password reset for {target_user.username}.", "success")
                return redirect(url_for("main.settings"))
        elif password_form.errors:
            flash(
                "Password management validation failed. Please review the highlighted fields.",
                "warning",
            )

    if logging_form.submit.data and logging_form.validate_on_submit():
        _write_logging_config(logging_form)
        flash("Logging settings updated.", "success")
        ok, message = _enqueue_poller_command("reload_config", source="logging_settings")
        flash(message, "success" if ok else "warning")
        return redirect(url_for("main.settings"))
    elif logging_form.submit.data and logging_form.errors:
        flash(
            "Logging settings validation failed. Please review the highlighted fields.",
            "warning",
        )

    if db_backup_form.submit.data and db_backup_form.validate_on_submit():
        ok, message = _create_database_backup()
        flash(message, "success" if ok else "warning")
        return redirect(url_for("main.settings"))

    if db_cleanup_form.submit.data and db_cleanup_form.validate_on_submit():
        ok, message = _run_database_cleanup()
        flash(message, "success" if ok else "warning")
        return redirect(url_for("main.settings"))

    if service_form.submit.data and service_form.validate_on_submit():
        action = (service_form.action.data or "").strip().lower()
        if action in {"reload_config", "restart_poller"}:
            ok, message = _enqueue_poller_command(
                "reload_config",
                source="service_control",
            )
            flash(message, "success" if ok else "warning")
            return redirect(url_for("main.settings"))
        flash("Unsupported service action.", "warning")
        return redirect(url_for("main.settings"))
    elif service_form.submit.data and service_form.errors:
        flash("Service action validation failed.", "warning")

    if mib_form.submit.data and mib_form.validate_on_submit():
        mib_dir = Path(current_app.config.get("SNMP_MIB_DIR", "yaar/mibs"))
        mib_dir.mkdir(parents=True, exist_ok=True)
        uploaded = mib_form.mib_file.data
        if not uploaded or not uploaded.filename:
            flash("Select a MIB file to upload.", "warning")
            return redirect(url_for("main.settings"))
        if not _is_mib_compiler_available():
            flash(
                "MIB compilation is unavailable. Install pysmi to upload MIBs.",
                "warning",
            )
            return redirect(url_for("main.settings"))
        filename = secure_filename(uploaded.filename)
        if not filename:
            flash("Invalid MIB filename.", "warning")
            return redirect(url_for("main.settings"))
        with tempfile.TemporaryDirectory(prefix="yaar-mib-") as temp_dir:
            source_path = Path(temp_dir) / filename
            uploaded.save(source_path)
            success, output = compile_mibs_subprocess(
                source_path.parent,
                mib_dir,
                [source_path.stem],
            )
        if success:
            flash(f"MIB compiled: {source_path.stem}", "success")
        else:
            flash(_summarize_compiler_output(output), "warning")
        return redirect(url_for("main.settings"))

    settings_config = load_config()
    poller_status = _build_poller_status()
    if request.method == "GET":
        defaults_form.ping_interval_seconds.data = current_app.config.get(
            "PING_POLL_INTERVAL_SECONDS", 3
        )
        defaults_form.ping_timeout_seconds.data = current_app.config.get(
            "PING_TIMEOUT_SECONDS", 1
        )
        defaults_form.ping_failures_offline_threshold.data = current_app.config.get(
            "PING_FAILURES_OFFLINE_THRESHOLD", 3
        )
        defaults_form.scrape_interval_seconds.data = current_app.config.get(
            "SNMP_SCRAPE_INTERVAL", 30
        )
        defaults_form.walk_scheduler_interval_seconds.data = current_app.config.get(
            "SNMP_WALK_SCHEDULER_INTERVAL_SECONDS", 300
        )
        defaults_form.latency_high_threshold_ms.data = current_app.config.get(
            "LATENCY_HIGH_THRESHOLD_MS", 50
        )
        defaults_form.data_retention_days.data = current_app.config.get(
            "SNMP_DATA_RETENTION_DAYS", 14
        )
        defaults_form.data_max_gb.data = current_app.config.get(
            "SNMP_DATA_MAX_GB", 5
        )
        defaults_form.max_records.data = current_app.config.get(
            "SNMP_MAX_RECORDS", 0
        )
        defaults_form.timeout_seconds.data = current_app.config.get(
            "SNMP_TIMEOUT_SECONDS", 1
        )
        defaults_form.retries.data = current_app.config.get(
            "SNMP_RETRIES", 1
        )
        defaults_form.poll_max_workers.data = current_app.config.get(
            "POLL_MAX_WORKERS", 0
        )
        defaults_form.poll_global_max_concurrency.data = current_app.config.get(
            "POLL_GLOBAL_MAX_CONCURRENCY", 0
        )
        defaults_form.poll_per_device_max_concurrency.data = current_app.config.get(
            "POLL_PER_DEVICE_MAX_CONCURRENCY", 2
        )
        defaults_form.db_write_retry_attempts.data = current_app.config.get(
            "DB_WRITE_RETRY_ATTEMPTS", 3
        )
        defaults_form.db_write_retry_delay_seconds.data = current_app.config.get(
            "DB_WRITE_RETRY_DELAY_SECONDS", 1
        )
        defaults_form.maintenance_window_start.data = current_app.config.get(
            "MAINTENANCE_WINDOW_START", "22:00"
        )
        defaults_form.maintenance_window_end.data = current_app.config.get(
            "MAINTENANCE_WINDOW_END", "02:00"
        )
        defaults_form.maintenance_timezone.data = current_app.config.get(
            "MAINTENANCE_TIMEZONE", "Australia/Brisbane"
        )
        defaults_form.scheduler_enabled.data = current_app.config.get(
            "SNMP_SCHEDULER_ENABLED", True
        )
        defaults_form.poll_stagger_enabled.data = current_app.config.get(
            "POLL_STAGGER_ENABLED", True
        )
        site_health_form.status_offline_weight.data = current_app.config.get(
            "SITE_HEALTH_STATUS_OFFLINE_WEIGHT", 35
        )
        site_health_form.status_warning_weight.data = current_app.config.get(
            "SITE_HEALTH_STATUS_WARNING_WEIGHT", 22
        )
        site_health_form.status_unknown_weight.data = current_app.config.get(
            "SITE_HEALTH_STATUS_UNKNOWN_WEIGHT", 18
        )
        site_health_form.status_maintenance_weight.data = current_app.config.get(
            "SITE_HEALTH_STATUS_MAINTENANCE_WEIGHT", 10
        )
        site_health_form.interface_issue_weight.data = current_app.config.get(
            "SITE_HEALTH_INTERFACE_ISSUE_WEIGHT", 6
        )
        site_health_form.latency_issue_weight.data = current_app.config.get(
            "SITE_HEALTH_LATENCY_ISSUE_WEIGHT", 8
        )
        site_health_form.poller_issue_weight.data = current_app.config.get(
            "SITE_HEALTH_POLLER_ISSUE_WEIGHT", 30
        )
        site_health_form.interface_component_cap.data = current_app.config.get(
            "SITE_HEALTH_INTERFACE_COMPONENT_CAP", 20
        )
        site_health_form.latency_component_cap.data = current_app.config.get(
            "SITE_HEALTH_LATENCY_COMPONENT_CAP", 20
        )
        site_health_form.poller_component_cap.data = current_app.config.get(
            "SITE_HEALTH_POLLER_COMPONENT_CAP", 20
        )
        site_health_form.ipam_unmuted_warning_weight.data = current_app.config.get(
            "SITE_HEALTH_IPAM_UNMUTED_WARNING_WEIGHT", 8
        )
        site_health_form.ipam_component_cap.data = current_app.config.get(
            "SITE_HEALTH_IPAM_COMPONENT_CAP", 25
        )
        site_health_form.warning_threshold.data = current_app.config.get(
            "SITE_HEALTH_WARNING_THRESHOLD", 30
        )
        site_health_form.elevated_threshold.data = current_app.config.get(
            "SITE_HEALTH_ELEVATED_THRESHOLD", 55
        )
        site_health_form.critical_threshold.data = current_app.config.get(
            "SITE_HEALTH_CRITICAL_THRESHOLD", 80
        )
        snmp_form.walk_enabled.data = current_app.config.get("SNMP_WALK_ENABLED", True)
        snmp_form.mib_resolution_enabled.data = current_app.config.get(
            "SNMP_MIB_RESOLUTION_ENABLED", True
        )
        mib_modules = current_app.config.get("SNMP_MIB_MODULES") or []
        snmp_form.mib_modules.data = ",".join(mib_modules)
        walk_mode = current_app.config.get("SNMP_WALK_DEFAULT_MODE", "on_demand")
        if walk_mode not in {"on_demand"}:
            walk_mode = "on_demand"
        snmp_form.walk_default_mode.data = walk_mode
        snmp_form.walk_interval_hours.data = current_app.config.get(
            "SNMP_WALK_INTERVAL_HOURS", 24
        )
        snmp_form.walk_retention_days.data = current_app.config.get(
            "SNMP_WALK_RETENTION_DAYS", 7
        )
        snmp_form.walk_root_oids.data = ",".join(
            current_app.config.get("SNMP_WALK_ROOT_OIDS", [])
        )
        snmp_form.walk_max_oids.data = current_app.config.get(
            "SNMP_WALK_MAX_OIDS", 0
        )
        level = settings_config.get("logging", "level", fallback="INFO").strip().upper()
        if level not in {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}:
            level = "INFO"
        logging_form.level.data = level
        logging_form.file.data = settings_config.get("logging", "file", fallback="")
        logging_form.format.data = settings_config.get(
            "logging",
            "format",
            fallback="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        )
        logging_form.date_format.data = settings_config.get(
            "logging", "date_format", fallback="%Y-%m-%d %H:%M:%S"
        )
        if password_form.user_id.choices:
            password_form.user_id.data = password_form.user_id.choices[0][0]

    profiles = SnmpOidProfile.query.order_by(SnmpOidProfile.vendor).all()
    host_keys = (
        SshHostKey.query.order_by(
            SshHostKey.last_seen_at.desc(),
            SshHostKey.id.desc(),
        )
        .limit(200)
        .all()
    )
    security_policy = _build_security_policy_summary()
    mib_dir = Path(current_app.config.get("SNMP_MIB_DIR", "yaar/mibs"))
    mib_files = []
    if mib_dir.exists():
        for entry in sorted(mib_dir.iterdir()):
            if entry.is_file():
                if entry.suffix.lower() not in {".py"}:
                    continue
                mib_files.append(
                    {
                        "name": entry.name,
                        "size": entry.stat().st_size,
                        "size_display": _format_bytes(entry.stat().st_size),
                    }
                )

    mib_compiler_available = _is_mib_compiler_available()
    admin_user_count = sum(1 for user in users if user.is_admin)
    standard_user_count = len(users) - admin_user_count
    broker_health = get_socketio_broker_health(current_app)

    log_file_setting = settings_config.get("logging", "file", fallback="")
    log_file_path = _resolve_log_file_path(log_file_setting)
    log_file_exists = bool(log_file_path and log_file_path.exists())
    log_file_size = log_file_path.stat().st_size if log_file_exists else None

    database_path = _resolve_sqlite_database_path()
    database_exists = bool(database_path and database_path.exists())
    database_size = database_path.stat().st_size if database_exists else None
    database_backups = _list_database_backups(limit=10)
    from yaar.routes.main import _build_dashboard_data

    dashboard = _build_dashboard_data()

    return render_template(
        "settings.html",
        snmp_form=snmp_form,
        defaults_form=defaults_form,
        site_health_form=site_health_form,
        profile_form=profile_form,
        user_form=user_form,
        password_form=password_form,
        logging_form=logging_form,
        db_backup_form=db_backup_form,
        db_cleanup_form=db_cleanup_form,
        service_form=service_form,
        mib_form=mib_form,
        profiles=profiles,
        profile_oids=_format_profile_oids,
        users=users,
        password_policy_message=PASSWORD_POLICY_MESSAGE,
        admin_user_count=admin_user_count,
        standard_user_count=standard_user_count,
        broker_health=broker_health,
        script_execution_enabled=bool(
            current_app.config.get("SCRIPT_EXECUTION_ENABLED", False)
        ),
        server_host=current_app.config.get("SERVER_HOST", "127.0.0.1"),
        server_port=current_app.config.get("SERVER_PORT", 5000),
        timezone_name=current_app.config.get("MAINTENANCE_TIMEZONE", "Australia/Brisbane"),
        log_file_path=str(log_file_path) if log_file_path else "",
        log_file_exists=log_file_exists,
        log_file_size_display=_format_bytes(log_file_size),
        database_path=str(database_path) if database_path else "",
        database_exists=database_exists,
        database_size_display=_format_bytes(database_size),
        database_backups=database_backups,
        dashboard=dashboard,
        latest_poller_command=poller_status.get("latest_poller_command"),
        poller_state=poller_status.get("poller_state"),
        poller_runtime_status=poller_status.get("poller_runtime_status"),
        poller_runtime_status_class=poller_status.get("poller_runtime_status_class"),
        poller_runtime_status_detail=poller_status.get("poller_runtime_status_detail"),
        poller_runtime_heartbeat_at=poller_status.get("poller_runtime_heartbeat_at"),
        poller_runtime_heartbeat_age_seconds=poller_status.get(
            "poller_runtime_heartbeat_age_seconds"
        ),
        poller_config_synced=poller_status.get("poller_config_synced"),
        poller_config_status=poller_status.get("poller_config_status"),
        poller_config_status_class=poller_status.get("poller_config_status_class"),
        poller_config_detail=poller_status.get("poller_config_detail"),
        poller_config_progress=poller_status.get("poller_config_progress"),
        poller_config_progress_class=poller_status.get("poller_config_progress_class"),
        poller_config_progress_animated=poller_status.get(
            "poller_config_progress_animated"
        ),
        poller_config_progress_visible=poller_status.get(
            "poller_config_progress_visible"
        ),
        poller_update_required=poller_status.get("poller_update_required"),
        poller_update_required_message=poller_status.get(
            "poller_update_required_message"
        ),
        poller_apply_status=poller_status.get("poller_apply_status"),
        poller_apply_status_class=poller_status.get("poller_apply_status_class"),
        poller_apply_status_detail=poller_status.get("poller_apply_status_detail"),
        poller_restart_required=poller_status.get("poller_restart_required"),
        poller_restart_required_message=poller_status.get(
            "poller_restart_required_message"
        ),
        mib_dir=str(mib_dir),
        mib_files=mib_files,
        mib_compiler_available=mib_compiler_available,
        ssh_host_keys=host_keys,
        secret_rotation_devices=devices_for_rotation,
        secret_rotation_types=supported_secret_types(),
        secret_rotation_summary=security_policy.get("rotation_summary"),
        secret_rotation_days=security_policy.get("rotation_days"),
        audit_retention_days=security_policy.get("audit_retention_days"),
        audit_archive_path=security_policy.get("audit_archive_path"),
        audit_archive_due_count=security_policy.get("audit_archive_due_count"),
    )


@bp.route("/api/settings/poller_status")
def settings_poller_status():
    redirect_response = require_admin(response_mode="json")
    if redirect_response:
        return redirect_response
    poller_status = _build_poller_status()
    return jsonify(_build_poller_status_payload(poller_status))


@bp.route("/settings/snmp_profiles/<int:profile_id>/delete", methods=["POST"])
def delete_snmp_profile(profile_id: int):
    redirect_response = _require_admin()
    if redirect_response:
        return redirect_response
    profile = SnmpOidProfile.query.get_or_404(profile_id)
    db.session.delete(profile)
    db.session.commit()
    flash("SNMP profile deleted.", "success")
    return redirect(url_for("main.settings"))


@bp.route("/settings/users/<int:user_id>/delete", methods=["POST"])
def delete_user(user_id: int):
    redirect_response = _require_admin()
    if redirect_response:
        return redirect_response
    if current_user.id == user_id:
        flash("You cannot delete your own account.", "warning")
        return redirect(url_for("main.settings"))
    user = User.query.get_or_404(user_id)
    if user.is_admin:
        admin_count = User.query.filter_by(is_admin=True).count()
        if admin_count <= 1:
            flash("You cannot delete the last administrator account.", "warning")
            return redirect(url_for("main.settings"))
    db.session.delete(user)
    db.session.commit()
    flash("User deleted.", "success")
    return redirect(url_for("main.settings"))


@bp.route("/settings/ssh_host_keys/enroll", methods=["POST"])
def enroll_ssh_host_key():
    redirect_response = _require_admin()
    if redirect_response:
        return redirect_response

    hostname = (request.form.get("hostname") or "").strip()
    if not hostname:
        flash("SSH host key hostname is required.", "warning")
        return redirect(url_for("main.settings"))

    port = _safe_int(request.form.get("port"), 22, minimum=1)
    if port > 65535:
        flash("SSH host key port must be between 1 and 65535.", "warning")
        return redirect(url_for("main.settings"))

    parsed_key = normalize_host_key_input(request.form.get("public_key") or "")
    if not parsed_key:
        flash(
            "SSH public key must include key type and key data (for example: ssh-ed25519 AAAA...).",
            "warning",
        )
        return redirect(url_for("main.settings"))
    key_type, key_data = parsed_key
    comment = (request.form.get("comment") or "").strip() or None

    try:
        fingerprint = compute_sha256_fingerprint(key_data)
    except ValueError as exc:
        flash(str(exc), "warning")
        return redirect(url_for("main.settings"))

    host_key, created = enroll_host_key(
        hostname=hostname,
        port=port,
        key_type=key_type,
        key_data=key_data,
        source="manual",
        comment=comment,
    )
    if created:
        db.session.add(host_key)

    approved_key = find_approved_host_key(hostname, port)
    conflict = bool(
        approved_key
        and approved_key.id != host_key.id
        and approved_key.fingerprint_sha256 != fingerprint
    )
    if conflict and host_key.status == "approved":
        host_key.status = "pending"

    db.session.commit()
    record_audit_event(
        actor_id=current_user.id if current_user.is_authenticated else None,
        event_type="ssh_host_key_enrolled",
        entity_type="ssh_host_key",
        entity_id=host_key.id,
        details={
            "hostname": host_key.hostname,
            "port": host_key.port,
            "fingerprint_sha256": host_key.fingerprint_sha256,
            "created": created,
            "status": host_key.status,
            "conflict_with_approved_key": conflict,
        },
        ip_address=get_client_ip(),
    )
    if conflict:
        flash(
            "SSH host key enrolled as pending. An approved key already exists for this host:port.",
            "warning",
        )
    else:
        flash(
            "SSH host key enrolled." if created else "SSH host key record updated.",
            "success",
        )
    return redirect(url_for("main.settings"))


@bp.route("/settings/ssh_host_keys/<int:host_key_id>/approve", methods=["POST"])
def approve_ssh_host_key(host_key_id: int):
    redirect_response = _require_admin()
    if redirect_response:
        return redirect_response
    host_key = SshHostKey.query.get_or_404(host_key_id)
    superseded = (
        SshHostKey.query.filter(
            SshHostKey.hostname == host_key.hostname,
            SshHostKey.port == host_key.port,
            SshHostKey.status == "approved",
            SshHostKey.id != host_key.id,
        )
        .all()
    )
    for existing in superseded:
        set_host_key_status(
            host_key=existing,
            status="rejected",
            actor_id=current_user.id if current_user.is_authenticated else None,
            comment=f"Superseded by key {host_key.id}.",
        )
    set_host_key_status(
        host_key=host_key,
        status="approved",
        actor_id=current_user.id if current_user.is_authenticated else None,
    )
    db.session.commit()
    record_audit_event(
        actor_id=current_user.id if current_user.is_authenticated else None,
        event_type="ssh_host_key_approved",
        entity_type="ssh_host_key",
        entity_id=host_key.id,
        details={
            "hostname": host_key.hostname,
            "port": host_key.port,
            "fingerprint_sha256": host_key.fingerprint_sha256,
            "superseded_count": len(superseded),
        },
        ip_address=get_client_ip(),
    )
    flash("SSH host key approved.", "success")
    return redirect(url_for("main.settings"))


@bp.route("/settings/ssh_host_keys/<int:host_key_id>/reject", methods=["POST"])
def reject_ssh_host_key(host_key_id: int):
    redirect_response = _require_admin()
    if redirect_response:
        return redirect_response
    host_key = SshHostKey.query.get_or_404(host_key_id)
    comment = (request.form.get("comment") or "").strip() or None
    set_host_key_status(
        host_key=host_key,
        status="rejected",
        actor_id=current_user.id if current_user.is_authenticated else None,
        comment=comment,
    )
    db.session.commit()
    record_audit_event(
        actor_id=current_user.id if current_user.is_authenticated else None,
        event_type="ssh_host_key_rejected",
        entity_type="ssh_host_key",
        entity_id=host_key.id,
        details={
            "hostname": host_key.hostname,
            "port": host_key.port,
            "fingerprint_sha256": host_key.fingerprint_sha256,
            "comment": comment,
        },
        ip_address=get_client_ip(),
    )
    flash("SSH host key rejected.", "success")
    return redirect(url_for("main.settings"))


@bp.route("/settings/ssh_host_keys/<int:host_key_id>/delete", methods=["POST"])
def delete_ssh_host_key(host_key_id: int):
    redirect_response = _require_admin()
    if redirect_response:
        return redirect_response
    host_key = SshHostKey.query.get_or_404(host_key_id)
    details = {
        "hostname": host_key.hostname,
        "port": host_key.port,
        "fingerprint_sha256": host_key.fingerprint_sha256,
        "status": host_key.status,
    }
    db.session.delete(host_key)
    db.session.commit()
    record_audit_event(
        actor_id=current_user.id if current_user.is_authenticated else None,
        event_type="ssh_host_key_deleted",
        entity_type="ssh_host_key",
        entity_id=host_key_id,
        details=details,
        ip_address=get_client_ip(),
    )
    flash("SSH host key deleted.", "success")
    return redirect(url_for("main.settings"))


@bp.route("/settings/secrets/rotate", methods=["POST"])
def rotate_device_secret_route():
    redirect_response = _require_admin()
    if redirect_response:
        return redirect_response

    device_id = _safe_int(request.form.get("device_id"), 0, minimum=0)
    if device_id <= 0:
        flash("Select a device to rotate its secret.", "warning")
        return redirect(url_for("main.settings"))

    secret_type = normalize_secret_type(request.form.get("secret_type") or "")
    if secret_type not in supported_secret_types():
        flash("Unsupported secret type selected for rotation.", "warning")
        return redirect(url_for("main.settings"))

    new_secret = (request.form.get("new_secret") or "").strip()
    if not new_secret:
        flash("New secret value is required.", "warning")
        return redirect(url_for("main.settings"))

    reason = (request.form.get("reason") or "").strip() or None
    device = Device.query.get_or_404(device_id)
    try:
        rotated_secret = rotate_device_secret(
            device=device,
            secret_type=secret_type,
            new_secret=new_secret,
        )
    except ValueError as exc:
        flash(str(exc), "warning")
        return redirect(url_for("main.settings"))

    db.session.add(device)
    db.session.commit()
    record_audit_event(
        actor_id=current_user.id if current_user.is_authenticated else None,
        event_type="secret_rotated",
        entity_type="device_secret",
        entity_id=device.id,
        details={
            "device_id": device.id,
            "device_hostname": device.hostname,
            "secret_type": secret_type,
            "secret_id": rotated_secret.id if rotated_secret else None,
            "reason": reason,
        },
        ip_address=get_client_ip(),
    )
    flash("Device secret rotated.", "success")
    return redirect(url_for("main.settings"))
