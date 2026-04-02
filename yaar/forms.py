from flask_wtf import FlaskForm
from flask_wtf.file import FileAllowed, FileField
from wtforms import (
    BooleanField,
    HiddenField,
    IntegerField,
    PasswordField,
    SelectField,
    StringField,
    TextAreaField,
    SubmitField,
)
from wtforms.validators import (
    DataRequired,
    Email,
    EqualTo,
    IPAddress,
    InputRequired,
    Length,
    NumberRange,
    Optional,
    Regexp,
    ValidationError,
)

from yaar.device_types import DEVICE_TYPE_CHOICES, DEVICE_TYPE_OTHER
from yaar.security import FERNET_AVAILABLE
from yaar.snmp_client import check_snmp_availability

PASSWORD_POLICY_REGEX = r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[^A-Za-z0-9]).+$"
PASSWORD_POLICY_MESSAGE = "Password must include upper, lower, number, and symbol."

# Forms for the data entry throuhgout the application.
# 1. LoginForm - User login form
# 2. SetupAdminForm - Initial admin user setup form
# 3. ProfileForm - User profile update form
# 4. DeviceForm - Device create/update form

# 1. LoginForm - used to login within login.html
class LoginForm(FlaskForm):
    """User login from from login.html"""
    
    identifier = StringField(
        "Email or username",
        validators=[DataRequired(), Length(max=120)],
    )
    password = PasswordField(
        "Password",
        validators=[DataRequired(), Length(max=128)],
    )
    remember = BooleanField("Remember me")
    next = HiddenField()
    submit = SubmitField("Sign In")


# 2. SetupAdminForm - used during initial application setup
class SetupAdminForm(FlaskForm):
    """Admin setup form, used during initial application setup."""

    username = StringField(
        "Username",
        validators=[
            DataRequired(),
            Length(min=3, max=64),
            Regexp(
                r"^[A-Za-z0-9_.-]+$",
                message="Username may include letters, numbers, ., _, -.",
            ),
        ],
    )
    email = StringField(
        "Email",
        validators=[DataRequired(), Email(), Length(max=120)],
    )
    password = PasswordField(
        "Password",
        validators=[
            DataRequired(),
            Length(min=12, max=128),
            Regexp(
                PASSWORD_POLICY_REGEX,
                message=PASSWORD_POLICY_MESSAGE,
            ),
        ],
        render_kw={"autocomplete": "new-password", "minlength": 12},
    )
    confirm_password = PasswordField(
        "Confirm password",
        validators=[DataRequired(), EqualTo("password", message="Passwords must match.")],
    )
    submit = SubmitField("Create Admin")

# 3. ProfileForm - User profile update form on profile.html
class ProfileForm(FlaskForm):
    first_name = StringField(
        "First name",
        validators=[Optional(), Length(max=64)],
    )
    last_name = StringField(
        "Last name",
        validators=[Optional(), Length(max=64)],
    )
    team = StringField(
        "Team",
        validators=[Optional(), Length(max=64)],
    )
    profile_image = FileField(
        "Profile picture",
        validators=[Optional(), FileAllowed(["jpg", "jpeg", "png", "gif"], "Images only.")],
    )
    current_password = PasswordField(
        "Current password",
        validators=[Optional(), Length(max=128)],
    )
    new_password = PasswordField(
        "New password",
        validators=[
            Optional(),
            Length(min=12, max=128),
            Regexp(
                PASSWORD_POLICY_REGEX,
                message=PASSWORD_POLICY_MESSAGE,
            ),
        ],
        render_kw={"autocomplete": "new-password", "minlength": 12},
    )
    confirm_password = PasswordField(
        "Confirm new password",
        validators=[Optional(), EqualTo("new_password", message="Passwords must match.")],
    )
    submit = SubmitField("Save changes")

# 4. DeviceForm - Device create/update form on device_create.html and device_update.html
class DeviceForm(FlaskForm):
    """Device create/update form."""

    HOSTNAME_RE = r"^[A-Za-z0-9._-]+$"
    POLLER_GROUP_RE = r"^[A-Za-z0-9._:-]+$"
    SAFE_TEXT_RE = r"^[A-Za-z0-9 ._()/,:;+=#@&\[\]%'-]+$"
    SAFE_TEXT_MESSAGE = (
        "may include letters, numbers, space, and . _ ( ) / , : ; + = # @ & [ ] % ' -."
    )

    MANAGEMENT_SUBNET_CHOICES = [
        ("", "Select subnet"),
        ("255.0.0.0", "/8"),
        ("255.128.0.0", "/9"),
        ("255.192.0.0", "/10"),
        ("255.224.0.0", "/11"),
        ("255.240.0.0", "/12"),
        ("255.248.0.0", "/13"),
        ("255.252.0.0", "/14"),
        ("255.254.0.0", "/15"),
        ("255.255.0.0", "/16"),
        ("255.255.128.0", "/17"),
        ("255.255.192.0", "/18"),
        ("255.255.224.0", "/19"),
        ("255.255.240.0", "/20"),
        ("255.255.248.0", "/21"),
        ("255.255.252.0", "/22"),
        ("255.255.254.0", "/23"),
        ("255.255.255.0", "/24"),
        ("255.255.255.128", "/25"),
        ("255.255.255.192", "/26"),
        ("255.255.255.224", "/27"),
        ("255.255.255.240", "/28"),
        ("255.255.255.248", "/29"),
        ("255.255.255.252", "/30"),
        ("255.255.255.254", "/31"),
        ("255.255.255.255", "/32"),
    ]

    hostname = StringField(
        "Hostname",
        validators=[
            DataRequired(),
            Length(max=64),
            Regexp(
                HOSTNAME_RE,
                message="Hostname may include letters, numbers, ., _, -.",
            ),
        ],
    )
    ip_address = StringField(
        "IP address",
        validators=[DataRequired(), IPAddress()],
    )
    device_type = SelectField(
        "Device type",
        choices=DEVICE_TYPE_CHOICES,
        validators=[Optional()],
        default=DEVICE_TYPE_OTHER,
    )
    ipv6_address = StringField(
        "IPv6 address",
        validators=[Optional(), IPAddress(ipv6=True)],
    )
    serial_number = StringField(
        "Serial number",
        validators=[
            Optional(),
            Length(max=64),
            Regexp(
                SAFE_TEXT_RE,
                message=f"Serial number {SAFE_TEXT_MESSAGE}",
            ),
        ],
    )
    firmware_version = StringField(
        "Firmware version",
        validators=[
            Optional(),
            Length(max=64),
            Regexp(
                SAFE_TEXT_RE,
                message=f"Firmware version {SAFE_TEXT_MESSAGE}",
            ),
        ],
    )
    management_vlan = StringField(
        "Management VLAN",
        validators=[
            Optional(),
            Length(max=64),
            Regexp(
                SAFE_TEXT_RE,
                message=f"Management VLAN {SAFE_TEXT_MESSAGE}",
            ),
        ],
    )
    managagement_subnet = SelectField(
        "Management subnet",
        choices=MANAGEMENT_SUBNET_CHOICES,
        validators=[Optional()],
    )
    management_default_gateway = StringField(
        "Management gateway",
        validators=[Optional(), IPAddress()],
    )
    management_ipv6_address = StringField(
        "Management IPv6",
        validators=[Optional(), IPAddress(ipv6=True)],
    )
    management_ipv6_prefixlen = IntegerField(
        "Management IPv6 prefix length",
        validators=[Optional(), NumberRange(min=0, max=128)],
    )
    management_ipv6_gateway = StringField(
        "Management IPv6 gateway",
        validators=[Optional(), IPAddress(ipv6=True)],
    )
    model = StringField(
        "Model",
        validators=[
            Optional(),
            Length(max=64),
            Regexp(
                SAFE_TEXT_RE,
                message=f"Model {SAFE_TEXT_MESSAGE}",
            ),
        ],
    )
    manufacturer = StringField(
        "Manufacturer",
        validators=[
            Optional(),
            Length(max=64),
            Regexp(
                SAFE_TEXT_RE,
                message=f"Manufacturer {SAFE_TEXT_MESSAGE}",
            ),
        ],
    )
    status = SelectField(
        "Status",
        choices=[
            ("Unknown", "Unknown"),
            ("Online", "Online"),
            ("Offline", "Offline"),
            ("Warning", "Warning"),
            ("Maintenance", "Maintenance"),
        ],
    )
    device_criticality = SelectField(
        "Device criticality",
        choices=[
            (1, "1 - Low"),
            (2, "2 - Reduced"),
            (3, "3 - Standard"),
            (4, "4 - High"),
            (5, "5 - Mission critical"),
        ],
        coerce=int,
        validators=[Optional()],
        default=3,
    )
    alive_check_method = SelectField(
        "Keepalive method",
        choices=[
            ("ping", "Ping"),
            ("snmpv2", "SNMPv2"),
            ("snmpv3", "SNMPv3"),
        ],
        validators=[DataRequired()],
        default="ping",
    )
    poller_group = StringField(
        "Poller group",
        validators=[
            Optional(),
            Length(max=64),
            Regexp(
                POLLER_GROUP_RE,
                message="Poller group may include letters, numbers, ., _, :, -.",
            ),
        ],
        default="default",
    )
    snmp_port = IntegerField(
        "SNMP port",
        validators=[Optional(), NumberRange(min=1, max=65535)],
        default=161,
    )
    snmp_community = PasswordField(
        "SNMPv2 community",
        validators=[Optional(), Length(max=128)],
        render_kw={"autocomplete": "new-password"},
    )
    snmp_v3_user = StringField(
        "SNMPv3 username",
        validators=[Optional(), Length(max=64)],
    )
    snmp_v3_auth_protocol = SelectField(
        "SNMPv3 auth protocol",
        choices=[
            ("none", "None"),
            ("sha", "SHA"),
            ("md5", "MD5"),
        ],
        default="sha",
    )
    snmp_v3_auth_key = PasswordField(
        "SNMPv3 auth key",
        validators=[Optional(), Length(max=128)],
        render_kw={"autocomplete": "new-password"},
    )
    snmp_v3_priv_protocol = SelectField(
        "SNMPv3 privacy protocol",
        choices=[
            ("none", "None"),
            ("aes", "AES-128"),
            ("des", "DES"),
        ],
        default="aes",
    )
    snmp_v3_priv_key = PasswordField(
        "SNMPv3 privacy key",
        validators=[Optional(), Length(max=128)],
        render_kw={"autocomplete": "new-password"},
    )
    script_execution_enabled = BooleanField("Allow script execution on this device")
    ssh_username = StringField(
        "SSH username",
        validators=[Optional(), Length(max=64)],
    )
    ssh_password = PasswordField(
        "SSH password",
        validators=[Optional(), Length(max=128)],
        render_kw={"autocomplete": "new-password"},
    )
    site_id = SelectField(
        "Site",
        coerce=int,
        validators=[Optional()],
    )
    submit = SubmitField("Save device")

    # Validate method override to add custom validation logic
    def validate(self, extra_validators=None):
        if not super().validate(extra_validators=extra_validators):
            return False
        method = (self.alive_check_method.data or "ping").lower()
        if method == "snmpv2":
            available, error = check_snmp_availability()
            if not available:
                detail = f" ({error})" if error else ""
                self.snmp_community.errors.append(
                    f"pysnmp is required to poll SNMPv2 devices.{detail}"
                )
                return False
            if not FERNET_AVAILABLE:
                self.snmp_community.errors.append(
                    "cryptography is required to store SNMP community strings."
                )
                return False
            has_existing = getattr(self, "has_snmp_community", False)
            if not self.snmp_community.data and not has_existing:
                self.snmp_community.errors.append(
                    "SNMP community is required when SNMPv2 is selected."
                )
                return False
        if method == "snmpv3":
            available, error = check_snmp_availability()
            if not available:
                detail = f" ({error})" if error else ""
                self.snmp_v3_user.errors.append(
                    f"pysnmp is required to poll SNMPv3 devices.{detail}"
                )
                return False
            if not FERNET_AVAILABLE:
                self.snmp_v3_user.errors.append(
                    "cryptography is required to store SNMPv3 secrets."
                )
                return False
            username = (self.snmp_v3_user.data or "").strip()
            if not username:
                self.snmp_v3_user.errors.append(
                    "SNMPv3 username is required when SNMPv3 is selected."
                )
                return False
            auth_protocol = (self.snmp_v3_auth_protocol.data or "none").lower()
            priv_protocol = (self.snmp_v3_priv_protocol.data or "none").lower()
            has_auth = bool(getattr(self, "has_snmp_v3_auth", False))
            has_priv = bool(getattr(self, "has_snmp_v3_priv", False))
            if auth_protocol != "none":
                if not self.snmp_v3_auth_key.data and not has_auth:
                    self.snmp_v3_auth_key.errors.append(
                        "Auth key is required for the selected auth protocol."
                    )
                    return False
            if priv_protocol != "none":
                if auth_protocol == "none":
                    self.snmp_v3_priv_key.errors.append(
                        "Privacy requires an auth protocol."
                    )
                    return False
                if not self.snmp_v3_priv_key.data and not has_priv:
                    self.snmp_v3_priv_key.errors.append(
                        "Privacy key is required for the selected privacy protocol."
                    )
                    return False
        return True


# 5. SNMP Settings Form - manage SNMP walk settings
class SnmpSettingsForm(FlaskForm):
    walk_enabled = BooleanField("Enable SNMP walks")
    mib_resolution_enabled = BooleanField("Enable MIB resolution")
    mib_modules = StringField(
        "MIB modules (comma separated)",
        validators=[Optional(), Length(max=4096)],
    )
    walk_default_mode = SelectField(
        "Default walk mode",
        choices=[
            ("on_demand", "On demand"),
        ],
    )
    walk_interval_hours = IntegerField(
        "Walk interval (hours)",
        validators=[Optional(), NumberRange(min=1, max=168)],
    )
    walk_retention_days = IntegerField(
        "Walk retention (days)",
        validators=[Optional(), NumberRange(min=0, max=3650)],
    )
    walk_root_oids = StringField(
        "Walk root OIDs (comma separated)",
        validators=[Optional(), Length(max=2048)],
    )
    walk_max_oids = IntegerField(
        "Max OIDs per walk (0 = unlimited)",
        validators=[Optional(), NumberRange(min=0, max=1000000)],
    )
    submit = SubmitField("Save SNMP settings")


# 6. SNMP Defaults Form - manage default polling settings
class SnmpDefaultsForm(FlaskForm):
    ping_interval_seconds = IntegerField(
        "Ping polling interval (seconds)",
        validators=[Optional(), NumberRange(min=2, max=86400)],
        default=3,
    )
    ping_timeout_seconds = IntegerField(
        "Ping timeout (seconds)",
        validators=[Optional(), NumberRange(min=1, max=60)],
        default=1,
    )
    ping_failures_offline_threshold = IntegerField(
        "Offline after ping failures",
        validators=[Optional(), NumberRange(min=1, max=20)],
        default=3,
    )
    scrape_interval_seconds = IntegerField(
        "SNMP polling interval (seconds)",
        validators=[Optional(), NumberRange(min=1, max=86400)],
    )
    walk_scheduler_interval_seconds = IntegerField(
        "SNMP walk scheduler interval (seconds)",
        validators=[Optional(), NumberRange(min=1, max=86400)],
        default=300,
    )
    latency_high_threshold_ms = IntegerField(
        "Latency high threshold (ms)",
        validators=[Optional(), NumberRange(min=1, max=10000)],
    )
    timeout_seconds = IntegerField(
        "SNMP timeout (seconds)",
        validators=[Optional(), NumberRange(min=1, max=120)],
    )
    retries = IntegerField(
        "SNMP retries",
        validators=[Optional(), NumberRange(min=0, max=10)],
    )
    data_retention_days = IntegerField(
        "SNMP data retention (days)",
        validators=[Optional(), NumberRange(min=0, max=3650)],
    )
    data_max_gb = IntegerField(
        "Max SNMP data size (GB)",
        validators=[Optional(), NumberRange(min=0, max=10000)],
    )
    max_records = IntegerField(
        "Max SNMP records (0 = unlimited)",
        validators=[Optional(), NumberRange(min=0, max=10000000)],
    )
    poll_max_workers = IntegerField(
        "Max concurrent poll workers (0 = one per device)",
        validators=[Optional(), NumberRange(min=0, max=100000)],
        default=0,
    )
    db_write_retry_attempts = IntegerField(
        "DB write retry attempts",
        validators=[Optional(), NumberRange(min=0, max=20)],
        default=3,
    )
    db_write_retry_delay_seconds = IntegerField(
        "DB write retry delay (seconds)",
        validators=[Optional(), NumberRange(min=0, max=60)],
        default=1,
    )
    poll_global_max_concurrency = IntegerField(
        "Global poll concurrency (0 = auto)",
        validators=[Optional(), NumberRange(min=0, max=100000)],
        default=0,
    )
    poll_per_device_max_concurrency = IntegerField(
        "Per-device poll concurrency",
        validators=[Optional(), NumberRange(min=1, max=1000)],
        default=2,
    )
    maintenance_window_start = StringField(
        "Maintenance window start (HH:MM)",
        validators=[Optional(), Length(max=5)],
    )
    maintenance_window_end = StringField(
        "Maintenance window end (HH:MM)",
        validators=[Optional(), Length(max=5)],
    )
    maintenance_timezone = StringField(
        "Maintenance timezone",
        validators=[Optional(), Length(max=64)],
    )
    scheduler_enabled = BooleanField("Enable SNMP scheduler")
    poll_stagger_enabled = BooleanField("Stagger device polls across interval")
    submit = SubmitField("Save default settings")

    def validate_ping_timeout_seconds(self, field):
        interval = self.ping_interval_seconds.data
        timeout = field.data
        if (
            interval is not None
            and timeout is not None
            and timeout >= interval
        ):
            raise ValidationError(
                "Ping timeout must be less than the ping polling interval."
            )

    def _validate_time_field(self, field):
        value = (field.data or "").strip()
        if not value:
            return
        if ":" not in value:
            raise ValidationError("Time must be in HH:MM format.")
        parts = value.split(":", 1)
        try:
            hour = int(parts[0])
            minute = int(parts[1])
        except ValueError:
            raise ValidationError("Time must be in HH:MM format.")
        if hour < 0 or hour > 23 or minute < 0 or minute > 59:
            raise ValidationError("Time must be a valid 24-hour HH:MM value.")

    def validate_maintenance_window_start(self, field):
        self._validate_time_field(field)

    def validate_maintenance_window_end(self, field):
        self._validate_time_field(field)


# 7. Site Health Monitoring Form - tune site health score weighting
class SiteHealthMonitoringForm(FlaskForm):
    status_offline_weight = IntegerField(
        "Offline status weight",
        validators=[InputRequired(), NumberRange(min=0, max=100)],
        default=35,
    )
    status_warning_weight = IntegerField(
        "Warning status weight",
        validators=[InputRequired(), NumberRange(min=0, max=100)],
        default=22,
    )
    status_unknown_weight = IntegerField(
        "Unknown status weight",
        validators=[InputRequired(), NumberRange(min=0, max=100)],
        default=18,
    )
    status_maintenance_weight = IntegerField(
        "Maintenance status weight",
        validators=[InputRequired(), NumberRange(min=0, max=100)],
        default=10,
    )
    interface_issue_weight = IntegerField(
        "Interface issue weight",
        validators=[InputRequired(), NumberRange(min=0, max=100)],
        default=6,
    )
    latency_issue_weight = IntegerField(
        "Latency issue weight",
        validators=[InputRequired(), NumberRange(min=0, max=100)],
        default=8,
    )
    poller_issue_weight = IntegerField(
        "Poller issue weight",
        validators=[InputRequired(), NumberRange(min=0, max=100)],
        default=30,
    )
    interface_component_cap = IntegerField(
        "Interface component cap",
        validators=[InputRequired(), NumberRange(min=0, max=100)],
        default=20,
    )
    latency_component_cap = IntegerField(
        "Latency component cap",
        validators=[InputRequired(), NumberRange(min=0, max=100)],
        default=20,
    )
    poller_component_cap = IntegerField(
        "Poller component cap",
        validators=[InputRequired(), NumberRange(min=0, max=100)],
        default=20,
    )
    ipam_unmuted_warning_weight = IntegerField(
        "IPAM unmuted warning weight",
        validators=[InputRequired(), NumberRange(min=0, max=100)],
        default=8,
    )
    ipam_component_cap = IntegerField(
        "IPAM warning component cap",
        validators=[InputRequired(), NumberRange(min=0, max=100)],
        default=25,
    )
    warning_threshold = IntegerField(
        "Warning threshold",
        validators=[InputRequired(), NumberRange(min=0, max=100)],
        default=30,
    )
    elevated_threshold = IntegerField(
        "Elevated threshold",
        validators=[InputRequired(), NumberRange(min=0, max=100)],
        default=55,
    )
    critical_threshold = IntegerField(
        "Critical threshold",
        validators=[InputRequired(), NumberRange(min=0, max=100)],
        default=80,
    )
    submit = SubmitField("Save site health settings")

    def validate(self, extra_validators=None):
        if not super().validate(extra_validators):
            return False
        valid = True
        warning = int(self.warning_threshold.data or 0)
        elevated = int(self.elevated_threshold.data or 0)
        critical = int(self.critical_threshold.data or 0)
        if elevated < warning:
            self.elevated_threshold.errors.append(
                "Elevated threshold must be greater than or equal to warning threshold."
            )
            valid = False
        if critical < elevated:
            self.critical_threshold.errors.append(
                "Critical threshold must be greater than or equal to elevated threshold."
            )
            valid = False
        return valid


# 8. SNMP Profile Form - manage default OID profiles
class SnmpProfileForm(FlaskForm):
    profile_id = HiddenField()
    name = StringField(
        "Profile name",
        validators=[DataRequired(), Length(max=64)],
    )
    vendor = StringField(
        "Vendor",
        validators=[DataRequired(), Length(max=64)],
    )
    sysobjectid_prefix = StringField(
        "sysObjectID prefix",
        validators=[Optional(), Length(max=64)],
    )
    temperature_oid = StringField(
        "Temperature OID",
        validators=[Optional(), Length(max=255)],
    )
    default_oids = TextAreaField(
        "Default monitored OIDs",
        validators=[Optional(), Length(max=8000)],
    )
    submit = SubmitField("Save profile")


# 9. User Management Form - add users
class UserCreateForm(FlaskForm):
    username = StringField(
        "Username",
        validators=[
            DataRequired(),
            Length(min=3, max=64),
            Regexp(
                r"^[A-Za-z0-9_.-]+$",
                message="Username may include letters, numbers, ., _, -.",
            ),
        ],
    )
    email = StringField(
        "Email",
        validators=[DataRequired(), Email(), Length(max=120)],
    )
    password = PasswordField(
        "Password",
        validators=[
            DataRequired(),
            Length(min=12, max=128),
            Regexp(
                PASSWORD_POLICY_REGEX,
                message=PASSWORD_POLICY_MESSAGE,
            ),
        ],
        render_kw={"autocomplete": "new-password", "minlength": 12},
    )
    confirm_password = PasswordField(
        "Confirm password",
        validators=[DataRequired(), EqualTo("password", message="Passwords must match.")],
        render_kw={"autocomplete": "new-password", "minlength": 12},
    )
    is_admin = BooleanField("Administrator")
    submit = SubmitField("Add user")


# 10. Password Management Form - admin reset password for user
class PasswordManagementForm(FlaskForm):
    user_id = SelectField(
        "User",
        coerce=int,
        validators=[DataRequired()],
    )
    password = PasswordField(
        "New password",
        validators=[
            DataRequired(),
            Length(min=12, max=128),
            Regexp(
                PASSWORD_POLICY_REGEX,
                message=PASSWORD_POLICY_MESSAGE,
            ),
        ],
        render_kw={"autocomplete": "new-password", "minlength": 12},
    )
    confirm_password = PasswordField(
        "Confirm password",
        validators=[DataRequired(), EqualTo("password", message="Passwords must match.")],
        render_kw={"autocomplete": "new-password", "minlength": 12},
    )
    submit = SubmitField("Reset password")


# 11. Logging Settings Form - update logging configuration
class LoggingSettingsForm(FlaskForm):
    level = SelectField(
        "Log level",
        choices=[
            ("DEBUG", "DEBUG"),
            ("INFO", "INFO"),
            ("WARNING", "WARNING"),
            ("ERROR", "ERROR"),
            ("CRITICAL", "CRITICAL"),
        ],
        validators=[DataRequired()],
    )
    file = StringField(
        "Log file path",
        validators=[Optional(), Length(max=512)],
    )
    format = StringField(
        "Log format",
        validators=[DataRequired(), Length(max=512)],
    )
    date_format = StringField(
        "Date format",
        validators=[DataRequired(), Length(max=128)],
    )
    submit = SubmitField("Save logging settings")


# 12. Database Backup Form - trigger backup creation
class DatabaseBackupForm(FlaskForm):
    submit = SubmitField("Create backup")


# 13. Database Cleanup Form - trigger cleanup operation
class DatabaseCleanupForm(FlaskForm):
    submit = SubmitField("Run cleanup")


# 14. Config Backup Run Form - trigger multivendor config collection
class ConfigBackupRunForm(FlaskForm):
    scope = SelectField(
        "Collection scope",
        choices=[
            ("preferred", "Preferred source per vendor"),
            ("all_supported", "All supported sources"),
        ],
        validators=[DataRequired()],
        default="preferred",
    )
    submit = SubmitField("Run config backup")


# 15. Service Control Form - run configured service actions
class ServiceControlForm(FlaskForm):
    action = HiddenField(validators=[DataRequired()])
    submit = SubmitField("Run action")


# 16. MIB Upload Form - upload custom MIB files
class MibUploadForm(FlaskForm):
    mib_file = FileField(
        "Upload MIB file",
        validators=[
            Optional(),
            FileAllowed(["mib", "txt", "my"], "MIB files only."),
        ],
    )
    submit = SubmitField("Upload MIB")
