from configparser import ConfigParser
from datetime import timedelta
import logging
import os
from pathlib import Path


_CONFIG_FILENAME = "Config.ini"
_LOCAL_CONFIG_FILENAME = "Config.local.ini"
_DEFAULT_PROFILE_FORMATS = {"JPEG": "jpg", "PNG": "png", "GIF": "gif"}
_ENV_TRUE_VALUES = {"1", "true", "yes", "on"}
_ENV_FALSE_VALUES = {"0", "false", "no", "off"}


def get_config_path() -> Path:
    return Path(__file__).resolve().parents[1] / _CONFIG_FILENAME


def get_local_config_path(base_config_path: Path | None = None) -> Path:
    config_path = base_config_path or get_config_path()
    return config_path.with_name(_LOCAL_CONFIG_FILENAME)


def load_config(
    config_path: Path | None = None,
    *,
    include_local_overrides: bool = True,
) -> ConfigParser:
    config = ConfigParser(interpolation=None) # Disable interpolation so logging format strings remain intact.
    base_config_path = Path(config_path) if config_path else get_config_path()
    config_paths = [base_config_path]
    if include_local_overrides:
        local_config_path = get_local_config_path(base_config_path)
        if local_config_path != base_config_path:
            config_paths.append(local_config_path)
    config.read([str(path) for path in config_paths], encoding="utf-8-sig")
    return config


def _get_str(config: ConfigParser, section: str, option: str, default: str) -> str:
    return config.get(section, option, fallback=default)


def _get_int(config: ConfigParser, section: str, option: str, default: int) -> int:
    try:
        return config.getint(section, option, fallback=default)
    except ValueError:
        return default


def _get_float(config: ConfigParser, section: str, option: str, default: float) -> float:
    try:
        return config.getfloat(section, option, fallback=default)
    except ValueError:
        return default


def _get_bool(config: ConfigParser, section: str, option: str, default: bool) -> bool:
    try:
        return config.getboolean(section, option, fallback=default)
    except ValueError:
        return default


def _get_env_str(name: str) -> str | None:
    raw_value = os.environ.get(name)
    if raw_value is None:
        return None
    value = raw_value.strip()
    return value or None


def _get_env_bool(name: str) -> bool | None:
    raw_value = os.environ.get(name)
    if raw_value is None:
        return None
    value = raw_value.strip().lower()
    if value in _ENV_TRUE_VALUES:
        return True
    if value in _ENV_FALSE_VALUES:
        return False
    return None


def _parse_format_map(raw: str, default: dict[str, str]) -> dict[str, str]:
    if not raw:
        return dict(default)
    mapping: dict[str, str] = {}
    for item in raw.split(","):
        item = item.strip()
        if not item:
            continue
        if ":" in item:
            key, ext = item.split(":", 1)
            key = key.strip().upper()
            ext = ext.strip().lower().lstrip(".")
        else:
            key = item.strip().upper()
            ext = key.lower()
        if key and ext:
            mapping[key] = ext
    return mapping or dict(default)

def _parse_csv(raw: str) -> list[str]:
    if not raw:
        return []
    return [item.strip() for item in raw.split(",") if item.strip()]


def configure_logging(config: ConfigParser) -> None:
    level_name = _get_str(config, "logging", "level", "INFO").strip().upper()
    level = logging._nameToLevel.get(level_name, logging.INFO)
    log_format = _get_str(
        config,
        "logging",
        "format",
        "%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    )
    date_format = _get_str(config, "logging", "date_format", "%Y-%m-%d %H:%M:%S")
    handlers: list[logging.Handler] = [logging.StreamHandler()]

    log_file = _get_str(config, "logging", "file", "").strip()
    if log_file:
        log_path = Path(log_file)
        if not log_path.is_absolute():
            log_path = get_config_path().parent / log_path
        handlers.append(logging.FileHandler(log_path))

    logging.basicConfig(
        level=level,
        format=log_format,
        datefmt=date_format,
        handlers=handlers,
        force=True,
    )
    logging.captureWarnings(True)

    for name in ("werkzeug", "engineio", "socketio", "flask", "flask_socketio"):
        logger = logging.getLogger(name)
        logger.setLevel(level)
        logger.propagate = True
        if logger.handlers:
            logger.handlers.clear()


def apply_app_config(app, config: ConfigParser) -> None:
    app.config["DEBUG"] = _get_bool(config, "app", "debug", True)
    app.config["SECRET_KEY"] = _get_str(config, "app", "secret_key", "change-me")
    app.config["SQLALCHEMY_DATABASE_URI"] = _get_str(
        config,
        "app",
        "sqlalchemy_database_uri",
        "sqlite:///database.sqlite",
    )
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = _get_bool(
        config,
        "app",
        "sqlalchemy_track_modifications",
        False,
    )
    app.config["SCRIPT_EXECUTION_ENABLED"] = _get_bool(
        config,
        "app",
        "script_execution_enabled",
        False,
    )
    app.config["SCRIPT_SANDBOX_RUNTIME"] = _get_str(
        config,
        "app",
        "script_sandbox_runtime",
        "docker",
    ).strip().lower()
    app.config["SCRIPT_SANDBOX_IMAGE"] = _get_str(
        config,
        "app",
        "script_sandbox_image",
        "yaar-script-sandbox:latest",
    ).strip()
    app.config["SCRIPT_SANDBOX_NETWORK_MODE"] = _get_str(
        config,
        "app",
        "script_sandbox_network_mode",
        "bridge",
    ).strip().lower()
    app.config["SCRIPT_SANDBOX_TIMEOUT_SECONDS"] = _get_int(
        config,
        "app",
        "script_sandbox_timeout_seconds",
        300,
    )
    app.config["SCRIPT_SANDBOX_PIDS_LIMIT"] = _get_int(
        config,
        "app",
        "script_sandbox_pids_limit",
        128,
    )
    app.config["SCRIPT_SANDBOX_MEMORY_LIMIT_MB"] = _get_int(
        config,
        "app",
        "script_sandbox_memory_limit_mb",
        256,
    )
    app.config["SCRIPT_SANDBOX_CPU_LIMIT"] = _get_float(
        config,
        "app",
        "script_sandbox_cpu_limit",
        0.5,
    )
    app.config["SCRIPT_SANDBOX_DRY_RUN"] = _get_bool(
        config,
        "app",
        "script_sandbox_dry_run",
        True,
    )
    app.config["SCRIPT_SANDBOX_REQUIRE_HOST_KEY_APPROVAL"] = _get_bool(
        config,
        "app",
        "script_sandbox_require_host_key_approval",
        True,
    )
    app.config["SCRIPT_SANDBOX_REQUIRE_EXECUTION_APPROVAL"] = _get_bool(
        config,
        "app",
        "script_sandbox_require_execution_approval",
        True,
    )
    if app.config["SQLALCHEMY_DATABASE_URI"].startswith("sqlite:///"):
        engine_options = app.config.get("SQLALCHEMY_ENGINE_OPTIONS", {})
        connect_args = dict(engine_options.get("connect_args", {}))
        connect_args.setdefault("timeout", 30)
        connect_args.setdefault("check_same_thread", False)
        engine_options["connect_args"] = connect_args
        engine_options.setdefault("pool_pre_ping", True)
        app.config["SQLALCHEMY_ENGINE_OPTIONS"] = engine_options
    else:
        engine_options = dict(app.config.get("SQLALCHEMY_ENGINE_OPTIONS", {}))
        engine_options.setdefault("pool_pre_ping", True)
        engine_options.setdefault("pool_recycle", 1800)
        app.config["SQLALCHEMY_ENGINE_OPTIONS"] = engine_options

    app.config["SERVER_HOST"] = _get_str(config, "server", "host", "127.0.0.1")
    app.config["SERVER_PORT"] = _get_int(config, "server", "port", 5000)

    app.config["SNMP_SCRAPE_INTERVAL"] = _get_int(
        config, "snmp", "scrape_interval_seconds", 30
    )
    app.config["SNMP_WALK_SCHEDULER_INTERVAL_SECONDS"] = _get_int(
        config, "snmp", "walk_scheduler_interval_seconds", 300
    )
    app.config["PING_POLL_INTERVAL_SECONDS"] = max(
        2,
        _get_int(config, "snmp", "ping_interval_seconds", 3),
    )
    app.config["PING_TIMEOUT_SECONDS"] = _get_int(
        config, "snmp", "ping_timeout_seconds", 1
    )
    app.config["PING_USE_NATIVE_ICMP"] = _get_bool(
        config, "snmp", "ping_use_native_icmp", False
    )
    app.config["PING_STATUS_MAX_AGE_SECONDS"] = _get_float(
        config, "snmp", "ping_status_max_age_seconds", 0
    )
    app.config["PING_SUMMARY_MAX_AGE_SECONDS"] = _get_float(
        config, "snmp", "ping_summary_max_age_seconds", 0
    )
    app.config["PING_FAILURES_OFFLINE_THRESHOLD"] = max(
        1,
        _get_int(config, "snmp", "ping_failures_offline_threshold", 3),
    )
    app.config["LATENCY_HIGH_THRESHOLD_MS"] = _get_int(
        config, "snmp", "latency_high_threshold_ms", 50
    )
    app.config["SNMP_DATA_RETENTION_DAYS"] = _get_int(
        config, "snmp", "data_retention_days", 14
    )
    app.config["SNMP_DATA_MAX_GB"] = _get_int(
        config, "snmp", "data_max_gb", 5
    )
    app.config["SNMP_MAX_RECORDS"] = _get_int(
        config, "snmp", "max_records", 0
    )
    app.config["SNMP_TIMEOUT_SECONDS"] = _get_int(
        config, "snmp", "timeout_seconds", 1
    )
    app.config["SNMP_RETRIES"] = _get_int(config, "snmp", "retries", 1)
    app.config["SNMP_INVENTORY_TIMEOUT_SECONDS"] = _get_int(
        config, "snmp", "inventory_timeout_seconds", 0
    )
    app.config["SNMP_INVENTORY_RETRIES"] = _get_int(
        config, "snmp", "inventory_retries", -1
    )
    app.config["SNMP_INVENTORY_INTERVAL_SECONDS"] = _get_int(
        config, "snmp", "inventory_interval_seconds", 900
    )
    app.config["POLL_MAX_WORKERS"] = _get_int(
        config, "snmp", "poll_max_workers", 0
    )
    app.config["PING_MAX_WORKERS"] = _get_int(
        config, "snmp", "ping_max_workers", 0
    )
    app.config["POLL_GLOBAL_MAX_CONCURRENCY"] = _get_int(
        config, "snmp", "poll_global_max_concurrency", 0
    )
    app.config["POLL_PER_DEVICE_MAX_CONCURRENCY"] = _get_int(
        config, "snmp", "poll_per_device_max_concurrency", 2
    )
    app.config["POLLER_SHUTDOWN_TIMEOUT_SECONDS"] = _get_float(
        config, "snmp", "poller_shutdown_timeout_seconds", 30.0
    )
    app.config["DB_WRITE_RETRY_ATTEMPTS"] = _get_int(
        config, "snmp", "db_write_retry_attempts", 3
    )
    app.config["DB_WRITE_RETRY_DELAY_SECONDS"] = _get_int(
        config, "snmp", "db_write_retry_delay_seconds", 1
    )
    app.config["POLL_JOB_LEASE_SECONDS"] = _get_int(
        config, "snmp", "poll_job_lease_seconds", 300
    )
    app.config["POLLER_STALE_RECOVERY_INTERVAL_SECONDS"] = _get_int(
        config, "snmp", "poller_stale_recovery_interval_seconds", 30
    )
    app.config["POLLER_HEARTBEAT_SECONDS"] = _get_int(
        config, "snmp", "poller_heartbeat_seconds", 15
    )
    app.config["SCHEDULER_LEASE_SECONDS"] = _get_int(
        config, "snmp", "scheduler_lease_seconds", 45
    )
    app.config["POLLER_ROLE"] = _get_str(
        config, "snmp", "poller_role", "all"
    ).strip().lower()
    app.config["POLLER_NODE_ID"] = _get_str(
        config, "snmp", "poller_node_id", ""
    ).strip()
    app.config["POLLER_NODE_NAME"] = _get_str(
        config, "snmp", "poller_node_name", ""
    ).strip()
    app.config["POLLER_GROUP"] = _get_str(
        config, "snmp", "poller_group", "default"
    ).strip() or "default"
    app.config["POLLER_GROUPS"] = _parse_csv(
        _get_str(config, "snmp", "poller_groups", "")
    )
    app.config["MAINTENANCE_WINDOW_START"] = _get_str(
        config, "snmp", "maintenance_window_start", "22:00"
    )
    app.config["MAINTENANCE_WINDOW_END"] = _get_str(
        config, "snmp", "maintenance_window_end", "02:00"
    )
    app.config["MAINTENANCE_TIMEZONE"] = _get_str(
        config, "snmp", "maintenance_timezone", "Australia/Brisbane"
    )
    app.config["SNMP_SCHEDULER_ENABLED"] = _get_bool(
        config, "snmp", "scheduler_enabled", True
    )
    app.config["POLL_STAGGER_ENABLED"] = _get_bool(
        config, "snmp", "poll_stagger_enabled", True
    )
    app.config["SNMP_TEMPERATURE_OIDS"] = _parse_csv(
        _get_str(config, "snmp", "temperature_oids", "")
    )
    app.config["SNMP_WALK_ENABLED"] = _get_bool(
        config, "snmp", "walk_enabled", True
    )
    app.config["SNMP_WALK_DEFAULT_MODE"] = _get_str(
        config, "snmp", "walk_default_mode", "on_demand"
    ).strip().lower()
    app.config["SNMP_WALK_INTERVAL_HOURS"] = _get_int(
        config, "snmp", "walk_interval_hours", 24
    )
    app.config["SNMP_WALK_RETENTION_DAYS"] = _get_int(
        config, "snmp", "walk_retention_days", 7
    )
    app.config["SNMP_WALK_ROOT_OIDS"] = _parse_csv(
        _get_str(config, "snmp", "walk_root_oids", "1.3.6.1.2.1,1.3.6.1.4.1")
    )
    app.config["SNMP_WALK_MAX_OIDS"] = _get_int(
        config, "snmp", "walk_max_oids", 0
    )
    app.config["SNMP_MIB_RESOLUTION_ENABLED"] = _get_bool(
        config, "snmp", "mib_resolution_enabled", True
    )
    mib_dir = _get_str(config, "snmp", "mib_dir", "yaar/mibs").strip()
    if not mib_dir:
        mib_dir = "yaar/mibs"
    mib_path = Path(mib_dir)
    if not mib_path.is_absolute():
        mib_path = get_config_path().parent / mib_path
    app.config["SNMP_MIB_DIR"] = mib_path
    mib_modules = _parse_csv(_get_str(config, "snmp", "mib_modules", ""))
    app.config["SNMP_MIB_MODULES"] = mib_modules or None
    community_key = _get_str(config, "snmp", "community_key", "").strip()
    app.config["SNMP_COMMUNITY_KEY"] = community_key or None
    app.config["SECRET_ROTATION_MAX_AGE_DAYS"] = _get_int(
        config,
        "security",
        "secret_rotation_max_age_days",
        90,
    )
    app.config["AUDIT_EVENT_RETENTION_DAYS"] = _get_int(
        config,
        "security",
        "audit_event_retention_days",
        3650,
    )
    app.config["AUDIT_EVENT_ARCHIVE_PATH"] = _get_str(
        config,
        "security",
        "audit_event_archive_path",
        "instance/audit_archive",
    )
    app.config["SCRIPT_EXECUTION_OUTPUT_RETENTION_DAYS"] = _get_int(
        config,
        "security",
        "script_execution_output_retention_days",
        30,
    )
    app.config["SCRIPT_EXECUTION_ARCHIVE_PATH"] = _get_str(
        config,
        "security",
        "script_execution_archive_path",
        "instance/script_execution_archive",
    )
    backup_scope = _get_str(config, "backups", "default_scope", "preferred").strip().lower()
    if backup_scope not in {"preferred", "all_supported"}:
        backup_scope = "preferred"
    app.config["CONFIG_BACKUP_DEFAULT_SCOPE"] = backup_scope
    app.config["CONFIG_BACKUP_RECENT_LIMIT"] = _get_int(
        config,
        "backups",
        "recent_limit",
        50,
    )

    app.config["IPAM_SCAN_INTERVAL_SECONDS"] = _get_int(
        config, "ipam", "scan_interval_seconds", 3600
    )
    app.config["IPAM_PING_TIMEOUT_SECONDS"] = _get_int(
        config, "ipam", "ping_timeout_seconds", 2
    )
    app.config["IPAM_SCAN_MAX_WORKERS"] = _get_int(
        config, "ipam", "scan_max_workers", 64
    )
    app.config["IPAM_PING_ATTEMPTS"] = _get_int(
        config, "ipam", "ping_attempts", 2
    )
    app.config["IPAM_PING_SUCCESS_THRESHOLD"] = _get_int(
        config, "ipam", "ping_success_threshold", 2
    )
    app.config["IPAM_PING_RETRY_DELAY_SECONDS"] = _get_float(
        config, "ipam", "ping_retry_delay_seconds", 0.35
    )

    app.config["SITE_HEALTH_STATUS_OFFLINE_WEIGHT"] = _get_int(
        config, "site_health", "status_offline_weight", 35
    )
    app.config["SITE_HEALTH_STATUS_WARNING_WEIGHT"] = _get_int(
        config, "site_health", "status_warning_weight", 22
    )
    app.config["SITE_HEALTH_STATUS_UNKNOWN_WEIGHT"] = _get_int(
        config, "site_health", "status_unknown_weight", 18
    )
    app.config["SITE_HEALTH_STATUS_MAINTENANCE_WEIGHT"] = _get_int(
        config, "site_health", "status_maintenance_weight", 10
    )
    app.config["SITE_HEALTH_INTERFACE_ISSUE_WEIGHT"] = _get_int(
        config, "site_health", "interface_issue_weight", 6
    )
    app.config["SITE_HEALTH_LATENCY_ISSUE_WEIGHT"] = _get_int(
        config, "site_health", "latency_issue_weight", 8
    )
    app.config["SITE_HEALTH_POLLER_ISSUE_WEIGHT"] = _get_int(
        config, "site_health", "poller_issue_weight", 30
    )
    app.config["SITE_HEALTH_INTERFACE_COMPONENT_CAP"] = _get_int(
        config, "site_health", "interface_component_cap", 20
    )
    app.config["SITE_HEALTH_LATENCY_COMPONENT_CAP"] = _get_int(
        config, "site_health", "latency_component_cap", 20
    )
    app.config["SITE_HEALTH_POLLER_COMPONENT_CAP"] = _get_int(
        config, "site_health", "poller_component_cap", 20
    )
    app.config["SITE_HEALTH_IPAM_UNMUTED_WARNING_WEIGHT"] = _get_int(
        config, "site_health", "ipam_unmuted_warning_weight", 8
    )
    app.config["SITE_HEALTH_IPAM_COMPONENT_CAP"] = _get_int(
        config, "site_health", "ipam_component_cap", 25
    )
    app.config["SITE_HEALTH_WARNING_THRESHOLD"] = _get_int(
        config, "site_health", "warning_threshold", 30
    )
    app.config["SITE_HEALTH_ELEVATED_THRESHOLD"] = _get_int(
        config, "site_health", "elevated_threshold", 55
    )
    app.config["SITE_HEALTH_CRITICAL_THRESHOLD"] = _get_int(
        config, "site_health", "critical_threshold", 80
    )

    socketio_queue = _get_env_str("SOCKETIO_MESSAGE_QUEUE")
    if socketio_queue is None:
        socketio_queue = _get_str(config, "socketio", "message_queue", "").strip()
    app.config["SOCKETIO_MESSAGE_QUEUE"] = socketio_queue or None
    socketio_required = _get_bool(
        config,
        "socketio",
        "require_message_queue",
        True,
    )
    socketio_required_override = _get_env_bool("SOCKETIO_REQUIRE_MESSAGE_QUEUE")
    if socketio_required_override is not None:
        socketio_required = socketio_required_override
    app.config["SOCKETIO_REQUIRE_MESSAGE_QUEUE"] = socketio_required
    socketio_health_timeout = _get_int(
        config,
        "socketio",
        "healthcheck_timeout_seconds",
        2,
    )
    socketio_health_timeout_override = _get_env_str(
        "SOCKETIO_HEALTHCHECK_TIMEOUT_SECONDS"
    )
    if socketio_health_timeout_override is not None:
        try:
            socketio_health_timeout = int(socketio_health_timeout_override)
        except ValueError:
            pass
    app.config["SOCKETIO_HEALTHCHECK_TIMEOUT_SECONDS"] = max(
        1, socketio_health_timeout
    )

    app.config["SESSION_COOKIE_HTTPONLY"] = _get_bool(
        config, "session", "session_cookie_httponly", True
    )
    app.config["SESSION_COOKIE_SAMESITE"] = _get_str(
        config, "session", "session_cookie_samesite", "Lax"
    )
    app.config["SESSION_COOKIE_SECURE"] = _get_bool(
        config, "session", "session_cookie_secure", False
    )
    app.config["PERMANENT_SESSION_LIFETIME"] = timedelta(
        minutes=_get_int(config, "session", "permanent_session_minutes", 60)
    )

    app.config["REMEMBER_COOKIE_HTTPONLY"] = _get_bool(
        config, "session", "remember_cookie_httponly", True
    )
    app.config["REMEMBER_COOKIE_SAMESITE"] = _get_str(
        config, "session", "remember_cookie_samesite", "Lax"
    )
    app.config["REMEMBER_COOKIE_SECURE"] = _get_bool(
        config, "session", "remember_cookie_secure", False
    )
    app.config["REMEMBER_COOKIE_DURATION"] = timedelta(
        days=_get_int(config, "session", "remember_days", 7)
    )

    app.config["WTF_CSRF_TIME_LIMIT"] = _get_int(
        config, "session", "wtf_csrf_time_limit_seconds", 3600
    )
    app.config["WTF_CSRF_SSL_STRICT"] = _get_bool(
        config, "session", "wtf_csrf_ssl_strict", True
    )

    app.config["PROFILE_MAX_IMAGE_BYTES"] = _get_int(
        config, "profile", "max_image_bytes", 2 * 1024 * 1024
    )
    raw_formats = _get_str(config, "profile", "allowed_image_formats", "")
    app.config["PROFILE_ALLOWED_IMAGE_FORMATS"] = _parse_format_map(
        raw_formats, _DEFAULT_PROFILE_FORMATS
    )


if __name__ == "__main__":
    #Test loading the config and configuring logging
    config = load_config()
    configure_logging(config)
    logger = logging.getLogger(__name__)
    logger.info("Configuration loaded and logging configured.")
