import secrets
import ipaddress
import logging

from flask import Flask, g, render_template
from flask_bootstrap import Bootstrap
from sqlalchemy import MetaData, inspect, text
from sqlalchemy.schema import CreateIndex, CreateTable

from yaar.app_config import apply_app_config, configure_logging, load_config
from yaar.extensions import csrf, db, login_manager, socketio
from yaar.socketio_broker import (
    is_redis_broker_unreachable,
    validate_socketio_broker_or_raise,
)

app = Flask(__name__)
_SQLITE_CONFIGURED = False
logger = logging.getLogger(__name__)
_SQLITE_LAYOUT_REBUILD_TABLES = (
    "device_interface_samples",
    "devices",
    "device_interfaces",
    "ipam_addresses",
    "ipam_networks",
    "poll_job_runs",
    "script_executions",
    "scripts",
)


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
    ensure_column("devices", "poller_group", "VARCHAR(64)")
    ensure_column("devices", "enrollment_source", "VARCHAR(16)")
    ensure_column("devices", "enrollment_completed", "BOOLEAN")
    ensure_column("devices", "last_ping_poll_at", "DATETIME")
    ensure_column("devices", "last_ping_result_at", "DATETIME")
    ensure_column("devices", "last_ping_success", "BOOLEAN")
    ensure_column("devices", "last_ping_latency_ms", "FLOAT")
    ensure_column("devices", "consecutive_ping_failures", "INTEGER")
    ensure_column("devices", "last_snmp_poll_at", "DATETIME")
    ensure_column("devices", "last_inventory_poll_at", "DATETIME")
    ensure_column("devices", "last_inventory_success_at", "DATETIME")
    ensure_column("devices", "criticality", "INTEGER")
    ensure_column("device_interfaces", "is_monitored", "BOOLEAN")
    ensure_column("device_interfaces", "criticality", "INTEGER")
    ensure_column("poll_jobs", "poller_group", "VARCHAR(64)")
    ensure_column("poll_jobs", "claimed_by_node_id", "VARCHAR(128)")
    ensure_column("poll_jobs", "lease_expires_at", "DATETIME")
    ensure_column("poll_jobs", "claim_token", "VARCHAR(64)")
    ensure_column("poll_job_runs", "runner_node_id", "VARCHAR(128)")
    ensure_column("scripts", "category", "VARCHAR(64)")
    ensure_column("scripts", "comments", "JSON")
    ensure_column("scripts", "created_at", "DATETIME")
    ensure_column("scripts", "updated_at", "DATETIME")
    ensure_column("scripts", "last_modified_by_id", "INTEGER")
    ensure_column("script_executions", "execution_plan", "JSON")
    ensure_column("script_executions", "approval_state", "VARCHAR(32)")
    ensure_column("script_executions", "approval_requested_at", "DATETIME")
    ensure_column("script_executions", "approval_requested_reviewer_id", "INTEGER")
    ensure_column("script_executions", "approval_request_message", "TEXT")
    ensure_column("script_executions", "approval_decided_at", "DATETIME")
    ensure_column("script_executions", "approval_decided_by_id", "INTEGER")
    ensure_column("script_executions", "approval_decision_message", "TEXT")
    ensure_column("sites", "address", "VARCHAR(256)")
    ensure_column("sites", "contact_name", "VARCHAR(64)")
    ensure_column("sites", "contact_email", "VARCHAR(128)")
    ensure_column("sites", "contact_phone", "VARCHAR(32)")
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
            "UPDATE devices SET consecutive_ping_failures = 0 "
            "WHERE consecutive_ping_failures IS NULL"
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
            "UPDATE devices SET poller_group = 'default' "
            "WHERE poller_group IS NULL OR trim(poller_group) = ''"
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
            "UPDATE scripts SET comments = '{}' "
            "WHERE comments IS NULL"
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
    db.session.execute(
        text(
            "UPDATE script_executions SET approval_state = 'not_required' "
            "WHERE approval_state IS NULL OR trim(approval_state) = ''"
        )
    )
    db.session.commit()
    db.session.remove()
    _drop_deprecated_sqlite_tables()
    db.session.remove()
    _repair_sqlite_table_layout()
    db.session.remove()


def _quote_sqlite_identifier(identifier: str) -> str:
    escaped = identifier.replace('"', '""')
    return f'"{escaped}"'


def _sqlite_model_fk_signature(table_name: str) -> set[tuple[tuple[str, ...], str | None, tuple[str, ...]]]:
    table = db.metadata.tables.get(table_name)
    if table is None:
        return set()
    signatures: set[tuple[tuple[str, ...], str | None, tuple[str, ...]]] = set()
    for constraint in table.foreign_key_constraints:
        elements = tuple(constraint.elements)
        referred_table = elements[0].column.table.name if elements else None
        signatures.add(
            (
                tuple(column.name for column in constraint.columns),
                referred_table,
                tuple(element.column.name for element in elements),
            )
        )
    return signatures


def _sqlite_current_fk_signature(table_name: str) -> set[tuple[tuple[str, ...], str | None, tuple[str, ...]]]:
    inspector = inspect(db.engine)
    signatures: set[tuple[tuple[str, ...], str | None, tuple[str, ...]]] = set()
    for fk in inspector.get_foreign_keys(table_name):
        signatures.add(
            (
                tuple(fk.get("constrained_columns") or ()),
                fk.get("referred_table"),
                tuple(fk.get("referred_columns") or ()),
            )
        )
    return signatures


def _sqlite_table_needs_rebuild(table_name: str) -> bool:
    model_table = db.metadata.tables.get(table_name)
    if model_table is None:
        return False
    inspector = inspect(db.engine)
    current_columns = {
        column["name"]: column for column in inspector.get_columns(table_name)
    }
    model_columns = {column.name: column for column in model_table.columns}
    if set(current_columns) != set(model_columns):
        return True
    for name, column in model_columns.items():
        current_nullable = bool(current_columns[name].get("nullable", True))
        if current_nullable != bool(column.nullable):
            return True
    return _sqlite_current_fk_signature(table_name) != _sqlite_model_fk_signature(
        table_name
    )


def _rebuild_sqlite_table(table_name: str) -> None:
    table = db.metadata.tables.get(table_name)
    if table is None:
        return

    inspector = inspect(db.engine)
    current_column_names = [
        column["name"] for column in inspector.get_columns(table_name)
    ]
    copy_columns = [
        column.name for column in table.columns if column.name in current_column_names
    ]
    if not copy_columns:
        return

    temp_name = f"__yaar_{table_name}_new"
    temp_metadata = MetaData()
    copied_reference_tables: set[str] = set()
    for constraint in table.foreign_key_constraints:
        for element in constraint.elements:
            reference_table = element.column.table
            if reference_table.name in copied_reference_tables:
                continue
            reference_table.to_metadata(temp_metadata)
            copied_reference_tables.add(reference_table.name)
    temp_table = table.to_metadata(temp_metadata, name=temp_name)
    create_table_sql = str(CreateTable(temp_table).compile(dialect=db.engine.dialect))
    create_index_sql = [
        str(CreateIndex(index).compile(dialect=db.engine.dialect))
        for index in sorted(table.indexes, key=lambda item: item.name or "")
    ]
    quoted_columns = ", ".join(
        _quote_sqlite_identifier(column_name) for column_name in copy_columns
    )
    raw_connection = db.engine.raw_connection()
    cursor = raw_connection.cursor()
    try:
        cursor.execute("PRAGMA foreign_keys=OFF")
        cursor.execute(
            f"DROP TABLE IF EXISTS {_quote_sqlite_identifier(temp_name)}"
        )
        cursor.execute(create_table_sql)
        cursor.execute(
            f"INSERT INTO {_quote_sqlite_identifier(temp_name)} ({quoted_columns}) "
            f"SELECT {quoted_columns} FROM {_quote_sqlite_identifier(table_name)}"
        )
        cursor.execute(f"DROP TABLE {_quote_sqlite_identifier(table_name)}")
        cursor.execute(
            f"ALTER TABLE {_quote_sqlite_identifier(temp_name)} "
            f"RENAME TO {_quote_sqlite_identifier(table_name)}"
        )
        for statement in create_index_sql:
            cursor.execute(statement)
        raw_connection.commit()
        logger.info("Rebuilt SQLite table %s to match current metadata.", table_name)
    except Exception:
        raw_connection.rollback()
        raise
    finally:
        try:
            cursor.execute("PRAGMA foreign_keys=ON")
        except Exception:
            pass
        cursor.close()
        raw_connection.close()


def _repair_sqlite_table_layout() -> None:
    rebuilt_tables: list[str] = []
    for table_name in _SQLITE_LAYOUT_REBUILD_TABLES:
        if not _sqlite_table_needs_rebuild(table_name):
            continue
        _rebuild_sqlite_table(table_name)
        rebuilt_tables.append(table_name)
    if not rebuilt_tables:
        return

    with db.engine.connect() as connection:
        issues = connection.execute(text("PRAGMA foreign_key_check")).fetchall()
    if issues:
        logger.warning("SQLite foreign key check reported %s issue(s).", len(issues))


def _drop_deprecated_sqlite_tables() -> None:
    if db.engine.dialect.name != "sqlite":
        return
    inspector = inspect(db.engine)
    existing_tables = set(inspector.get_table_names())
    deprecated_tables = {"poller_state"}
    for table_name in sorted(existing_tables.intersection(deprecated_tables)):
        with db.engine.begin() as connection:
            connection.execute(text(f'DROP TABLE IF EXISTS "{table_name}"'))
        logger.info("Dropped deprecated SQLite table %s.", table_name)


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
