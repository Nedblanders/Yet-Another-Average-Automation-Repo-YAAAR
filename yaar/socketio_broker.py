import logging
from urllib.parse import urlsplit, urlunsplit

from flask import Flask

try:
    import redis
except ImportError:  # pragma: no cover - dependency check at runtime
    redis = None

logger = logging.getLogger(__name__)


def is_redis_broker_unreachable(error_message: str) -> bool:
    message = (error_message or "").lower()
    if "redis broker health check failed" not in message:
        return False
    return any(
        marker in message
        for marker in (
            "timeout",
            "timed out",
            "connection refused",
            "no route to host",
            "name or service not known",
            "temporary failure in name resolution",
            "cannot assign requested address",
            "network is unreachable",
        )
    )


def _redact_queue_url(url: str | None) -> str | None:
    if not url:
        return None
    parsed = urlsplit(url)
    netloc = parsed.hostname or ""
    if parsed.port:
        netloc = f"{netloc}:{parsed.port}"
    if parsed.username:
        credential = parsed.username
        if parsed.password is not None:
            credential = f"{credential}:***"
        netloc = f"{credential}@{netloc}"
    elif parsed.password is not None:
        netloc = f":***@{netloc}"
    return urlunsplit((parsed.scheme, netloc, parsed.path, parsed.query, parsed.fragment))


def check_socketio_broker(app: Flask) -> tuple[bool, str]:
    queue_url = (app.config.get("SOCKETIO_MESSAGE_QUEUE") or "").strip()
    queue_required = bool(app.config.get("SOCKETIO_REQUIRE_MESSAGE_QUEUE", True))
    if not queue_url:
        if queue_required:
            return False, "Socket.IO message queue is required but not configured."
        return True, "Socket.IO message queue is not configured (optional mode)."

    parsed = urlsplit(queue_url)
    scheme = parsed.scheme.lower()
    if scheme not in {"redis", "rediss"}:
        return False, (
            "Unsupported Socket.IO message queue scheme. "
            "Use redis:// or rediss://."
        )

    if redis is None:
        return False, "redis package is not installed."

    timeout = app.config.get("SOCKETIO_HEALTHCHECK_TIMEOUT_SECONDS", 2)
    try:
        timeout_seconds = float(timeout)
    except (TypeError, ValueError):
        timeout_seconds = 2.0
    timeout_seconds = max(0.5, timeout_seconds)

    try:
        client = redis.Redis.from_url(
            queue_url,
            socket_connect_timeout=timeout_seconds,
            socket_timeout=timeout_seconds,
            health_check_interval=0,
        )
        client.ping()
    except Exception as exc:
        return False, f"Redis broker health check failed: {exc}"

    host = parsed.hostname or "localhost"
    port = parsed.port or 6379
    db_index = parsed.path.lstrip("/") or "0"
    return True, f"Redis broker reachable at {host}:{port} (db={db_index})."


def get_socketio_broker_health(app: Flask) -> dict[str, object]:
    queue_url = (app.config.get("SOCKETIO_MESSAGE_QUEUE") or "").strip() or None
    queue_required = bool(app.config.get("SOCKETIO_REQUIRE_MESSAGE_QUEUE", True))
    ok, message = check_socketio_broker(app)
    return {
        "ok": ok,
        "required": queue_required,
        "message": message,
        "queue_url": _redact_queue_url(queue_url),
    }


def validate_socketio_broker_or_raise(app: Flask) -> None:
    health = get_socketio_broker_health(app)
    queue_required = bool(health.get("required"))
    if not health["ok"] and queue_required:
        raise RuntimeError(str(health["message"]))
    if health["ok"]:
        logger.info("Socket.IO broker health check passed: %s", health["message"])
        return
    logger.warning("Socket.IO broker health check warning: %s", health["message"])
