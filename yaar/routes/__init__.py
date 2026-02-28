from flask import Blueprint, flash, redirect, request, url_for
from flask.typing import ResponseReturnValue
from flask_login import current_user
from flask_wtf.csrf import CSRFError

from yaar.access_control import log_unauthorized_access
from yaar.utils import _needs_admin_setup

bp = Blueprint("main", __name__)


@bp.before_request
def require_login() -> ResponseReturnValue | None:
    if request.endpoint is None:
        return
    if request.endpoint.startswith("static"):
        return
    public_endpoints = {"main.login", "main.logout", "main.broker_health"}
    if _needs_admin_setup():
        if request.endpoint not in {"main.setup_admin", "main.broker_health"}:
            return redirect(url_for("main.setup_admin"))
        return
    if request.endpoint in public_endpoints:
        return
    if current_user.is_authenticated:
        return
    log_unauthorized_access(
        reason="login_required",
        required_role="authenticated",
        event_type="auth_unauthorized",
    )
    return redirect(url_for("main.login", next=request.url))


@bp.app_errorhandler(CSRFError)
def handle_csrf_error(error: CSRFError) -> ResponseReturnValue:
    log_unauthorized_access(
        reason="csrf_validation_failed",
        required_role="authenticated",
        event_type="csrf_failed",
    )
    flash("Session expired. Please sign in again.", "warning")
    return redirect(url_for("main.login"))


from yaar.routes import auth, main, profile, devices, settings, sites, scripts, ipam
