from flask import flash, redirect, render_template, request, url_for
from flask_login import current_user, login_user, logout_user
from sqlalchemy import func, or_

from yaar.access_control import get_client_ip, log_failed_login
from yaar.extensions import db
from yaar.audit import record_audit_event
from yaar.forms import LoginForm, SetupAdminForm
from yaar.models import User
from yaar.routes import bp
from yaar.utils import _is_safe_url, _needs_admin_setup


@bp.route("/setup", methods=["GET", "POST"])
def setup_admin():
    """Admin setup used during initial application setup."""
    if not _needs_admin_setup():
        return redirect(url_for("main.login"))

    form = SetupAdminForm()

    if form.validate_on_submit():
        username = form.username.data.strip()
        username_lower = username.lower()
        email = form.email.data.strip().lower()

        existing = User.query.filter(
            or_(
                func.lower(User.username) == username_lower,
                func.lower(User.email) == email,
            )
        ).first()
        if existing:
            flash("A user with that username or email already exists.", "danger")
            return render_template("setup_admin.html", form=form)

        user = User(username=username, email=email, is_admin=True)
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()

        flash("Admin account created. Please sign in.", "success")
        return redirect(url_for("main.login"))

    return render_template("setup_admin.html", form=form)


@bp.route("/login", methods=["GET", "POST"])
def login():
    """Login portal for users accessing the application."""
    if _needs_admin_setup():
        return redirect(url_for("main.setup_admin"))

    if current_user.is_authenticated:
        return redirect(url_for("main.index"))

    form = LoginForm()
    if request.method == "GET":
        form.next.data = request.args.get("next", "")

    if form.validate_on_submit():
        identifier = form.identifier.data.strip()
        identifier_lower = identifier.lower()
        password = form.password.data
        remember = form.remember.data

        user = User.query.filter(
            or_(
                func.lower(User.username) == identifier_lower,
                func.lower(User.email) == identifier_lower,
            )
        ).first()

        if user and user.check_password(password):
            login_user(user, remember=remember)
            record_audit_event(
                actor_id=user.id,
                event_type="login",
                ip_address=get_client_ip(),
            )
            next_url = form.next.data
            if next_url and _is_safe_url(next_url):
                return redirect(next_url)
            return redirect(url_for("main.index"))

        log_failed_login(identifier_lower)
        flash("Invalid username/email or password.", "danger")
    elif request.method == "POST":
        identifier = (form.identifier.data or "").strip().lower()
        log_failed_login(identifier, reason="validation_failed")

    return render_template("login.html", form=form, next_url=form.next.data or "")


@bp.route("/logout")
def logout():
    """Logs out the current user and redirects to the login page."""
    if current_user.is_authenticated:
        record_audit_event(
            actor_id=current_user.id,
            event_type="logout",
            ip_address=get_client_ip(),
        )
        logout_user()
    return redirect(url_for("main.login"))
