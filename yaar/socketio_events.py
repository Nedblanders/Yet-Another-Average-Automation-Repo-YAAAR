from datetime import datetime
import logging
from pathlib import Path
import threading
import time

from flask_login import current_user
from flask_socketio import emit, join_room

from yaar.app_config import get_config_path, load_config
from yaar.extensions import socketio

logger = logging.getLogger(__name__)

_dashboard_emit_lock = threading.Lock()
_last_dashboard_emit: float = 0.0
_LOG_TAIL_MAX_LINES = 400
_LOG_TAIL_MAX_BYTES = 256 * 1024


def emit_dashboard_update(
    source: str | None = None,
    min_interval: float = 5.0,
    *,
    device_id: int | None = None,
) -> None:
    global _last_dashboard_emit
    now = time.time()
    with _dashboard_emit_lock:
        if now - _last_dashboard_emit < min_interval:
            return
        _last_dashboard_emit = now
    payload = {
        "source": source or "poll",
        "timestamp": datetime.utcnow().isoformat() + "Z",
    }
    if device_id is not None:
        payload["device_id"] = int(device_id)
    socketio.emit("dashboard_update", payload)
    logger.debug("Emitted dashboard_update (%s).", payload["source"])


@socketio.on("join_device")
def join_device(payload):
    device_id = payload.get("device_id") if isinstance(payload, dict) else None
    try:
        device_id = int(device_id)
    except (TypeError, ValueError):
        return
    join_room(_device_room(device_id))


@socketio.on("request_logs")
def request_logs(payload):
    if not current_user.is_authenticated or not current_user.is_admin:
        emit("log_chunk", {"ok": False, "error": "Admin access required."})
        return

    lines_requested = _LOG_TAIL_MAX_LINES
    if isinstance(payload, dict):
        raw_lines = payload.get("lines")
        if isinstance(raw_lines, int):
            lines_requested = max(20, min(raw_lines, _LOG_TAIL_MAX_LINES))

    config = load_config()
    raw_path = config.get("logging", "file", fallback="").strip()
    log_path = _resolve_log_path(raw_path)
    if log_path is None:
        emit(
            "log_chunk",
            {
                "ok": False,
                "error": "Log file is not configured. Set [logging] file first.",
            },
        )
        return

    if not log_path.exists() or not log_path.is_file():
        emit(
            "log_chunk",
            {"ok": False, "error": f"Log file not found: {log_path}"},
        )
        return

    lines = _read_log_tail(
        log_path,
        max_lines=lines_requested,
        max_bytes=_LOG_TAIL_MAX_BYTES,
    )
    emit(
        "log_chunk",
        {
            "ok": True,
            "path": str(log_path),
            "lines": lines,
            "line_count": len(lines),
        },
    )


def emit_device_update(device_id: int, source: str | None = None) -> None:
    payload = {
        "device_id": device_id,
        "source": source or "poll",
        "timestamp": datetime.utcnow().isoformat() + "Z",
    }
    socketio.emit("device_update", payload, room=_device_room(device_id))
    logger.debug("Emitted device_update for device %s (%s).", device_id, payload["source"])
    emit_dashboard_update(source=payload["source"], device_id=device_id)


def _device_room(device_id: int) -> str:
    return f"device:{device_id}"


def _resolve_log_path(raw_path: str) -> Path | None:
    candidate = (raw_path or "").strip()
    if not candidate:
        return None
    path = Path(candidate)
    if not path.is_absolute():
        path = get_config_path().parent / path
    return path


def _read_log_tail(path: Path, max_lines: int, max_bytes: int) -> list[str]:
    with path.open("rb") as handle:
        handle.seek(0, 2)
        size = handle.tell()
        if size <= 0:
            return []
        read_size = min(size, max_bytes)
        if read_size == size:
            handle.seek(0)
        else:
            handle.seek(-read_size, 2)
        data = handle.read(read_size)
    text = data.decode("utf-8", errors="replace")
    lines = text.splitlines()
    return lines[-max_lines:]
