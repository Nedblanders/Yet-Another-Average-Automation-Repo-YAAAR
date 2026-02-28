from __future__ import annotations

from collections.abc import Callable
from functools import wraps
from typing import Any, Literal, TypeVar, cast

from flask import (
    current_app,
    flash,
    has_request_context,
    jsonify,
    redirect,
    request,
    url_for,
)
from flask.typing import ResponseReturnValue
from flask_login import current_user

from yaar.audit import record_audit_event

ResponseMode = Literal["json", "html"]
_ViewFunc = TypeVar("_ViewFunc", bound=Callable[..., Any])


def get_client_ip() -> str | None:
    """Return the best-effort client IP address for the current request."""
    if not has_request_context():
        return None
    forwarded_for = (request.headers.get("X-Forwarded-For") or "").strip()
    if forwarded_for:
        return forwarded_for.split(",")[0].strip() or None
    return request.remote_addr


def _current_actor_id() -> int | None:
    """Return the authenticated user ID for audit events when available."""
    if not bool(getattr(current_user, "is_authenticated", False)):
        return None
    user_id = getattr(current_user, "id", None)
    if user_id is None:
        return None
    try:
        return int(user_id)
    except (TypeError, ValueError):
        return None


def _request_details() -> dict[str, object]:
    """Build request metadata payload for security audit events."""
    if not has_request_context():
        return {}
    return {
        "endpoint": request.endpoint,
        "method": request.method,
        "path": request.path,
    }


def log_failed_login(identifier: str, reason: str = "invalid_credentials") -> None:
    """Record a failed login attempt."""
    normalized_identifier = (identifier or "").strip().lower()
    details = _request_details()
    details.update(
        {
            "identifier": normalized_identifier[:255],
            "reason": reason,
        }
    )
    record_audit_event(
        actor_id=None,
        event_type="auth_login_failed",
        entity_type="auth",
        details=details,
        ip_address=get_client_ip(),
    )


def log_unauthorized_access(
    *,
    reason: str,
    required_role: str,
    event_type: str | None = None,
) -> None:
    """Record an unauthorized or forbidden access attempt."""
    actor_id = _current_actor_id()
    resolved_event_type = event_type
    if not resolved_event_type:
        resolved_event_type = "auth_forbidden" if actor_id is not None else "auth_unauthorized"
    details = _request_details()
    details.update(
        {
            "required_role": required_role,
            "reason": reason,
        }
    )
    record_audit_event(
        actor_id=actor_id,
        event_type=resolved_event_type,
        entity_type="auth",
        details=details,
        ip_address=get_client_ip(),
    )


def require_admin(response_mode: ResponseMode = "json") -> ResponseReturnValue | None:
    """Require an authenticated admin user and return a denial response if missing."""
    if bool(getattr(current_user, "is_authenticated", False)) and bool(
        getattr(current_user, "is_admin", False)
    ):
        return None
    reason = (
        "admin_required"
        if bool(getattr(current_user, "is_authenticated", False))
        else "authentication_required"
    )
    log_unauthorized_access(reason=reason, required_role="admin")
    if response_mode == "json":
        return jsonify({"ok": False, "error": "Admin access required."}), 403
    flash("Admin access required.", "warning")
    return redirect(url_for("main.index"))


def require_execution_enabled(
    response_mode: ResponseMode = "json",
) -> ResponseReturnValue | None:
    """Enforce SCRIPT_EXECUTION_ENABLED and audit denied execution attempts."""
    if bool(current_app.config.get("SCRIPT_EXECUTION_ENABLED", False)):
        return None
    details = _request_details()
    details.update(
        {
            "feature_flag": "SCRIPT_EXECUTION_ENABLED",
            "reason": "feature_disabled",
        }
    )
    record_audit_event(
        actor_id=_current_actor_id(),
        event_type="execution_blocked",
        entity_type="script_execution",
        details=details,
        ip_address=get_client_ip(),
    )
    if response_mode == "json":
        return jsonify({"ok": False, "error": "Script execution is disabled."}), 403
    flash("Script execution is disabled.", "warning")
    return redirect(url_for("main.index"))


def execution_enabled_required(
    response_mode: ResponseMode = "json",
) -> Callable[[_ViewFunc], _ViewFunc]:
    """Decorator that enforces SCRIPT_EXECUTION_ENABLED before invoking a view."""

    def decorator(view_func: _ViewFunc) -> _ViewFunc:
        @wraps(view_func)
        def wrapped(*args: Any, **kwargs: Any) -> ResponseReturnValue:
            denial_response = require_execution_enabled(response_mode=response_mode)
            if denial_response is not None:
                return denial_response
            return view_func(*args, **kwargs)

        return cast(_ViewFunc, wrapped)

    return decorator

