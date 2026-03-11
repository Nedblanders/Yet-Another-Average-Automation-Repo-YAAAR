import secrets
import ipaddress
import logging

from flask import Flask, g, render_template
from flask_bootstrap import Bootstrap
from sqlalchemy import text

from yaar.app_config import apply_app_config, configure_logging, load_config
from yaar.extensions import csrf, db, login_manager, socketio
from yaar.socketio_broker import (
    is_redis_broker_unreachable,
    validate_socketio_broker_or_raise,
)

app = Flask(__name__)
_SQLITE_CONFIGURED = False
logger = logging.getLogger(__name__)


@login_manager.user_loader
def load_user(user_id: str):
    from yaar.models import User

    return db.session.get(User, int(user_id))


# Function creates web application instance, initializes extensions, sets up database, registers blueprints, and configures security headers.
def create_app(*, allow_degraded_socketio_startup: bool = False):
    config = load_config() #Get the config
    configure_logging(config) #Configure the logger
    apply_app_config(app, config) #Configure the Flask Application based on the Config.ini file
    try:
        validate_socketio_broker_or_raise(app)
    except RuntimeError as exc:
        error_message = str(exc)
        if not allow_degraded_socketio_startup:
            raise
        if not is_redis_broker_unreachable(error_message):
            raise
        logger.warning(
            "Socket.IO broker is unreachable at startup. "
            "Starting in degraded mode without message queue. %s",
            error_message,
        )
        app.config["SOCKETIO_MESSAGE_QUEUE"] = None
        app.config["SOCKETIO_REQUIRE_MESSAGE_QUEUE"] = False

    db.init_app(app) # Init the databse extension with the Flask app

    with app.app_context(): 
        from yaar import models

        _configure_sqlite()
        db.create_all()
        _ensure_sqlite_schema()
        _seed_default_snmp_profiles()
        _seed_default_scripts()
        _backfill_ipam_from_devices()

    login_manager.login_view = "main.login"
    login_manager.login_message_category = "warning"
    login_manager.session_protection = "strong"
    login_manager.init_app(app)

    csrf.init_app(app) #Cross Site Request Forgery Protection

    Bootstrap(app) # Initialize Flask-Bootstrap

    from yaar.routes import bp as main_bp

    app.register_blueprint(main_bp) # Register the main blueprint for handling routes
    socketio_queue = app.config.get("SOCKETIO_MESSAGE_QUEUE")
    socketio.init_app(app, message_queue=socketio_queue)

    from yaar import socketio_events  # noqa: F401

    @app.before_request # Generate a unique nonce for each request to be used in Content Security Policy (CSP) headers and templates
    def set_csp_nonce(): 
        g.csp_nonce = secrets.token_urlsafe(16)

    @app.context_processor 
    def inject_csp_nonce():
        return {"csp_nonce": getattr(g, "csp_nonce", "")}

    @app.context_processor # Inject the count of unread notifications for the current user into the template context
    def inject_notification_count():
        from flask_login import current_user
        from yaar.models import UserNotification

        if not current_user.is_authenticated:
            return {}
        count = UserNotification.query.filter_by(
            user_id=current_user.id,
            read_at=None,
        ).count()
        return {"notification_count": count}

    @app.context_processor
    def inject_profile_image_helper():
        from yaar.utils import profile_image_url

        return {"profile_image_url": profile_image_url}

    @app.context_processor
    def inject_script_execution_flag():
        return {
            "script_execution_enabled": app.config.get(
                "SCRIPT_EXECUTION_ENABLED",
                False,
            )
        }

    def add_security_headers(response):
        nonce = getattr(g, "csp_nonce", "")
        response.headers.setdefault("X-Content-Type-Options", "nosniff")
        response.headers.setdefault("X-Frame-Options", "DENY")
        response.headers.setdefault("Referrer-Policy", "strict-origin-when-cross-origin")
        response.headers.setdefault(
            "Permissions-Policy", "geolocation=(), microphone=(), camera=()"
        )
        response.headers.setdefault(
            "Content-Security-Policy",
            "default-src 'self'; "
            "base-uri 'self'; "
            "form-action 'self'; "
            "frame-ancestors 'none'; "
            "img-src 'self' data:; "
            "style-src 'self' 'unsafe-inline' https://cdn.jsdelivr.net https://fonts.googleapis.com; "
            "font-src 'self' https://fonts.gstatic.com https://cdn.jsdelivr.net; "
            "script-src 'self' https://cdn.jsdelivr.net"
            + (" 'nonce-" + nonce + "'" if nonce else "")
            + "; "
            "object-src 'none'"
        )
        return response

    app.after_request(add_security_headers)

    return app


def _seed_default_snmp_profiles() -> None: 
    """Seeds the database with default SNMP OID profiles if they do not already exist. This includes a default profile for Cisco devices based on their sysObjectID prefix."""
    from yaar.models import SnmpOidProfile

    defaults = [
        {
            "name": "Cisco Default",
            "vendor": "Cisco",
            "sysobjectid_prefix": "1.3.6.1.4.1.9",
        }
    ]
    created = False
    for entry in defaults:
        prefix = entry["sysobjectid_prefix"]
        exists = SnmpOidProfile.query.filter_by(sysobjectid_prefix=prefix).first()
        if exists:
            continue
        profile = SnmpOidProfile(
            name=entry["name"],
            vendor=entry["vendor"],
            sysobjectid_prefix=prefix,
            temperature_oid=None,
            default_oids=[],
        )
        db.session.add(profile)
        created = True
    if created:
        db.session.commit()


def _seed_default_scripts() -> None:
    """ Seeds the database with default scripts if they do not already exist. This includes common scripts for capturing running configuration and collecting device inventory information."""
    from yaar.models import Script, User

    if Script.query.count():
        return
    creator = (
        User.query.filter_by(is_admin=True).order_by(User.id.asc()).first()
        or User.query.order_by(User.id.asc()).first()
    )
    if not creator:
        return

    defaults = [
        {
            "name": "Show running config",
            "description": "Capture the running configuration.",
            "commands": "show running-config",
            "category": "Config",
        },
        {
            "name": "Show version",
            "description": "Collect OS version and hardware inventory.",
            "commands": "show version",
            "category": "Inventory",
        },
    ]
    for entry in defaults:
        script = Script(
            name=entry["name"],
            description=entry["description"],
            commands=entry["commands"],
            category=entry.get("category"),
            status="enabled",
            review_status="approved",
            creator_id=creator.id,
            last_modified_by_id=creator.id,
        )
        db.session.add(script)
    db.session.commit()


def _configure_sqlite() -> None:
    """ Configures SQLite database connections with appropriate pragmas for better concurrency and performance. This is only applied if the database in use is SQLite and ensures that the configuration is only applied once per application lifecycle."""
    global _SQLITE_CONFIGURED
    if _SQLITE_CONFIGURED:
        return
    if db.engine.dialect.name != "sqlite":
        return

    import sqlite3
    from sqlalchemy import event

    @event.listens_for(db.engine, "connect")
    def set_sqlite_pragma(dbapi_connection, _connection_record):
        if not isinstance(dbapi_connection, sqlite3.Connection):
            return
        cursor = dbapi_connection.cursor()
        cursor.execute("PRAGMA journal_mode=WAL")
        cursor.execute("PRAGMA synchronous=NORMAL")
        cursor.execute("PRAGMA busy_timeout=30000")
        cursor.close()

    _SQLITE_CONFIGURED = True


def _ensure_sqlite_schema() -> None:
    if db.engine.dialect.name != "sqlite":
        return

    def ensure_column(table: str, column: str, ddl: str) -> None:
        rows = db.session.execute(text(f"PRAGMA table_info({table})")).mappings().all()
        if not rows:
            return
        if any(row.get("name") == column for row in rows):
            return
        db.session.execute(text(f"ALTER TABLE {table} ADD COLUMN {column} {ddl}"))

    ensure_column("device_snmp_walks", "mib_data", "JSON")
    ensure_column("devices", "created_at", "DATETIME")
    ensure_column("devices", "snmp_walk_mode", "VARCHAR(16)")
    ensure_column("devices", "snmp_secret_id", "INTEGER")
    ensure_column("devices", "snmp_v3_user", "VARCHAR(64)")
    ensure_column("devices", "snmp_v3_auth_protocol", "VARCHAR(16)")
    ensure_column("devices", "snmp_v3_priv_protocol", "VARCHAR(16)")
    ensure_column("devices", "snmp_v3_auth_secret_id", "INTEGER")
    ensure_column("devices", "snmp_v3_priv_secret_id", "INTEGER")
    ensure_column("devices", "site_element_id", "INTEGER")
    ensure_column("devices", "system_description", "VARCHAR(255)")
    ensure_column("devices", "system_location", "VARCHAR(128)")
    ensure_column("devices", "system_uptime_ticks", "BIGINT")
    ensure_column("devices", "system_uptime_display", "VARCHAR(64)")
    ensure_column("devices", "device_type", "VARCHAR(32)")
    ensure_column("devices", "script_execution_enabled", "BOOLEAN")
    ensure_column("devices", "ssh_username", "VARCHAR(64)")
    ensure_column("devices", "ssh_password_secret_id", "INTEGER")
    ensure_column("devices", "enrollment_source", "VARCHAR(16)")
    ensure_column("devices", "enrollment_completed", "BOOLEAN")
    ensure_column("devices", "criticality", "INTEGER")
    ensure_column("device_interfaces", "is_monitored", "BOOLEAN")
    ensure_column("device_interfaces", "criticality", "INTEGER")
    ensure_column("scripts", "category", "VARCHAR(64)")
    ensure_column("scripts", "comments", "JSON")
    ensure_column("scripts", "created_at", "DATETIME")
    ensure_column("scripts", "updated_at", "DATETIME")
    ensure_column("scripts", "last_modified_by_id", "INTEGER")
    ensure_column("sites", "address", "VARCHAR(256)")
    ensure_column("sites", "contact_name", "VARCHAR(64)")
    ensure_column("sites", "contact_email", "VARCHAR(128)")
    ensure_column("sites", "contact_phone", "VARCHAR(32)")
    ensure_column("poller_state", "last_ipam_scan_at", "DATETIME")
    ensure_column("ipam_networks", "site_id", "INTEGER")
    ensure_column("ipam_addresses", "auto_enroll_ping", "BOOLEAN")
    ensure_column("ipam_addresses", "warning_muted_at", "DATETIME")
    ensure_column("ipam_addresses", "warning_muted_by_id", "INTEGER")
    db.session.execute(
        text("UPDATE devices SET created_at = last_updated WHERE created_at IS NULL")
    )
    db.session.execute(
        text(
            "UPDATE devices SET device_type = 'Other' "
            "WHERE device_type IS NULL OR trim(device_type) = ''"
        )
    )
    db.session.execute(
        text(
            "UPDATE devices SET enrollment_source = 'manual' "
            "WHERE enrollment_source IS NULL OR trim(enrollment_source) = ''"
        )
    )
    db.session.execute(
        text(
            "UPDATE devices SET enrollment_completed = 1 "
            "WHERE enrollment_completed IS NULL"
        )
    )
    db.session.execute(
        text(
            "UPDATE devices SET script_execution_enabled = 0 "
            "WHERE script_execution_enabled IS NULL"
        )
    )
    db.session.execute(
        text(
            "UPDATE devices SET criticality = 3 "
            "WHERE criticality IS NULL OR criticality < 1 OR criticality > 5"
        )
    )
    db.session.execute(
        text(
            "UPDATE device_interfaces SET is_monitored = 1 "
            "WHERE is_monitored IS NULL"
        )
    )
    db.session.execute(
        text(
            "UPDATE device_interfaces SET criticality = 3 "
            "WHERE criticality IS NULL OR criticality < 1 OR criticality > 5"
        )
    )
    db.session.execute(
        text(
            "UPDATE ipam_addresses SET auto_enroll_ping = 0 "
            "WHERE auto_enroll_ping IS NULL"
        )
    )
    db.session.execute(
        text(
            "UPDATE scripts SET created_at = datetime('now') "
            "WHERE created_at IS NULL"
        )
    )
    db.session.execute(
        text(
            "UPDATE scripts SET updated_at = datetime('now') "
            "WHERE updated_at IS NULL"
        )
    )
    db.session.commit()


def _backfill_ipam_from_devices() -> None:
    from yaar.ipam_service import (
        IpamValidationError,
        create_network,
        sync_device_ip_assignment,
    )
    from yaar.models import Device, IpamNetwork

    created_networks = 0
    synced_devices = 0
    devices = Device.query.order_by(Device.id.asc()).all()
    for device in devices:
        ip_address = (device.ip_address or "").strip()
        if not ip_address:
            continue
        subnet_mask = (device.managagement_subnet or "").strip()
        if subnet_mask:
            try:
                device_interface = ipaddress.ip_interface(f"{ip_address}/{subnet_mask}")
            except ValueError:
                device_interface = None
            if (
                device_interface
                and device_interface.version == 4
                and device_interface.network.prefixlen >= 20
            ):
                network = device_interface.network
                existing_network = IpamNetwork.query.filter_by(
                    cidr=network.with_prefixlen,
                    vrf_key="__default__",
                ).first()
                if not existing_network:
                    try:
                        network_row = create_network(
                            network_address=str(network.network_address),
                            subnet_mask=str(network.netmask),
                            description="Imported from device inventory",
                            vrf=None,
                        )
                        db.session.add(network_row)
                        created_networks += 1
                    except IpamValidationError:
                        pass
        sync_device_ip_assignment(ip_address, device.hostname)
        synced_devices += 1
    if db.session.new or db.session.dirty:
        db.session.commit()
    if created_networks or synced_devices:
        logger.info(
            "IPAM startup backfill complete. networks_created=%s devices_synced=%s",
            created_networks,
            synced_devices,
        )


@app.errorhandler(404)
def not_found(e):
    return render_template("404.html")


@app.errorhandler(500)
def internal_error(e):
    return render_template("500.html")
