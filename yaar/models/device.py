from datetime import datetime

from yaar.device_types import (
    DEVICE_TYPE_OTHER,
    get_device_type_icon,
    get_device_type_tone,
    normalize_device_type,
)
from yaar.extensions import db
from yaar.models.associations import device_groups, device_scripts
from yaar.security import decrypt_secret, encrypt_secret


class Device(db.Model):
    __tablename__ = "devices"
    id = db.Column(db.Integer, primary_key=True)
    hostname = db.Column(db.String(64), unique=True, nullable=False)
    ip_address = db.Column(db.String(45), unique=True, nullable=False)
    device_type = db.Column(
        db.String(32), nullable=False, default=DEVICE_TYPE_OTHER
    )
    ipv6_address = db.Column(db.String(45), unique=True, nullable=True)
    serial_number = db.Column(db.String(64), unique=True, nullable=True)
    firmware_version = db.Column(db.String(64), nullable=True)
    management_vlan = db.Column(db.String(64), nullable=True)
    managament_ip = db.Column(db.String(45), nullable=False)
    managagement_subnet = db.Column(db.String(45), nullable=True)
    management_default_gateway = db.Column(db.String(45), nullable=True)
    management_ipv6_address = db.Column(db.String(45), nullable=True)
    management_ipv6_prefixlen = db.Column(db.Integer, nullable=True)
    management_ipv6_gateway = db.Column(db.String(45), nullable=True)
    model = db.Column(db.String(64), nullable=True)
    manufacturer = db.Column(db.String(64), nullable=True)
    system_description = db.Column(db.String(255), nullable=True)
    system_location = db.Column(db.String(128), nullable=True)
    system_uptime_ticks = db.Column(db.BigInteger, nullable=True)
    system_uptime_display = db.Column(db.String(64), nullable=True)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    last_updated = db.Column(db.DateTime, nullable=False)
    configuration = db.Column(db.Text, nullable=True)
    status = db.Column(db.String(32), nullable=True)
    criticality = db.Column(db.Integer, nullable=False, default=3)
    alive_check_method = db.Column(db.String(16), nullable=False, default="ping")
    snmp_port = db.Column(db.Integer, nullable=True, default=161)
    snmp_community_encrypted = db.Column(db.LargeBinary, nullable=True)
    snmp_secret_id = db.Column(
        db.Integer,
        db.ForeignKey("secret_store.id"),
        nullable=True,
    )
    snmp_secret = db.relationship(
        "SecretStore",
        foreign_keys=[snmp_secret_id],
    )
    snmp_v3_user = db.Column(db.String(64), nullable=True)
    snmp_v3_auth_protocol = db.Column(db.String(16), nullable=True)
    snmp_v3_priv_protocol = db.Column(db.String(16), nullable=True)
    snmp_v3_auth_secret_id = db.Column(
        db.Integer,
        db.ForeignKey("secret_store.id"),
        nullable=True,
    )
    snmp_v3_priv_secret_id = db.Column(
        db.Integer,
        db.ForeignKey("secret_store.id"),
        nullable=True,
    )
    snmp_v3_auth_secret = db.relationship(
        "SecretStore",
        foreign_keys=[snmp_v3_auth_secret_id],
    )
    snmp_v3_priv_secret = db.relationship(
        "SecretStore",
        foreign_keys=[snmp_v3_priv_secret_id],
    )
    snmp_walk_mode = db.Column(db.String(16), nullable=True)
    script_execution_enabled = db.Column(
        db.Boolean,
        nullable=False,
        default=False,
    )
    ssh_username = db.Column(db.String(64), nullable=True)
    ssh_password_secret_id = db.Column(
        db.Integer,
        db.ForeignKey("secret_store.id"),
        nullable=True,
    )
    ssh_password_secret = db.relationship(
        "SecretStore",
        foreign_keys=[ssh_password_secret_id],
    )
    poller_group = db.Column(db.String(64), nullable=False, default="default")
    enrollment_source = db.Column(db.String(16), nullable=False, default="manual")
    enrollment_completed = db.Column(db.Boolean, nullable=False, default=True)
    last_ping_poll_at = db.Column(db.DateTime, nullable=True)
    last_ping_result_at = db.Column(db.DateTime, nullable=True)
    last_ping_success = db.Column(db.Boolean, nullable=True)
    last_ping_latency_ms = db.Column(db.Float, nullable=True)
    consecutive_ping_failures = db.Column(db.Integer, nullable=False, default=0)
    last_snmp_poll_at = db.Column(db.DateTime, nullable=True)
    last_inventory_poll_at = db.Column(db.DateTime, nullable=True)
    last_inventory_success_at = db.Column(db.DateTime, nullable=True)
    site_id = db.Column(db.Integer, db.ForeignKey("sites.id"), nullable=True)
    site_element_id = db.Column(
        db.Integer,
        db.ForeignKey("site_elements.id"),
        nullable=True,
    )
    site_element = db.relationship("SiteElement", back_populates="devices")
    groups = db.relationship("Group", secondary=device_groups, back_populates="devices")
    scripts = db.relationship("Script", secondary=device_scripts, back_populates="devices")
    snmp_samples = db.relationship(
        "DeviceSnmpSample",
        back_populates="device",
        cascade="all, delete-orphan",
    )
    ping_samples = db.relationship(
        "DevicePingSample",
        back_populates="device",
        cascade="all, delete-orphan",
    )
    snmp_walks = db.relationship(
        "DeviceSnmpWalk",
        back_populates="device",
        cascade="all, delete-orphan",
    )
    oid_aliases = db.relationship(
        "DeviceOidAlias",
        back_populates="device",
        cascade="all, delete-orphan",
    )
    monitored_oids = db.relationship(
        "DeviceMonitoredOid",
        back_populates="device",
        cascade="all, delete-orphan",
    )
    interfaces = db.relationship(
        "DeviceInterface",
        back_populates="device",
        cascade="all, delete-orphan",
    )
    routes = db.relationship(
        "DeviceRoute",
        back_populates="device",
        cascade="all, delete-orphan",
    )
    changes = db.relationship(
        "DeviceChange",
        back_populates="device",
        cascade="all, delete-orphan",
    )
    config_backups = db.relationship(
        "DeviceConfigBackup",
        back_populates="device",
        cascade="all, delete-orphan",
        order_by="desc(DeviceConfigBackup.collected_at)",
    )

    @property
    def snmp_community(self) -> str | None:
        if self.snmp_secret_id:
            try:
                secret = self.snmp_secret
                if secret and secret.ciphertext:
                    return decrypt_secret(secret.ciphertext)
            except Exception:
                return None
        if not self.snmp_community_encrypted:
            return None
        return decrypt_secret(self.snmp_community_encrypted)

    @snmp_community.setter
    def snmp_community(self, value: str | None) -> None:
        from yaar.models.secret_store import SecretStore

        old_secret_id = self.snmp_secret_id
        if value:
            identifier = (
                str(self.id)
                if self.id is not None
                else (self.hostname or self.ip_address or "unknown")
            )
            secret = SecretStore(
                name=f"device:{identifier}:snmp_community",
                secret_type="snmp_community",
                ciphertext=encrypt_secret(value),
                active=True,
            )
            db.session.add(secret)
            db.session.flush()
            self.snmp_secret_id = secret.id
            self.snmp_community_encrypted = None
        else:
            self.snmp_secret_id = None
            self.snmp_community_encrypted = None

        if old_secret_id:
            old = SecretStore.query.get(old_secret_id)
            if old:
                old.active = False

    @property
    def snmp_v3_auth_key(self) -> str | None:
        if self.snmp_v3_auth_secret_id:
            try:
                secret = self.snmp_v3_auth_secret
                if secret and secret.ciphertext:
                    return decrypt_secret(secret.ciphertext)
            except Exception:
                return None
        return None

    @snmp_v3_auth_key.setter
    def snmp_v3_auth_key(self, value: str | None) -> None:
        from yaar.models.secret_store import SecretStore

        old_secret_id = self.snmp_v3_auth_secret_id
        if value:
            identifier = (
                str(self.id)
                if self.id is not None
                else (self.hostname or self.ip_address or "unknown")
            )
            secret = SecretStore(
                name=f"device:{identifier}:snmpv3_auth",
                secret_type="snmpv3_auth",
                ciphertext=encrypt_secret(value),
                active=True,
            )
            db.session.add(secret)
            db.session.flush()
            self.snmp_v3_auth_secret_id = secret.id
        else:
            self.snmp_v3_auth_secret_id = None

        if old_secret_id:
            old = SecretStore.query.get(old_secret_id)
            if old:
                old.active = False

    @property
    def snmp_v3_priv_key(self) -> str | None:
        if self.snmp_v3_priv_secret_id:
            try:
                secret = self.snmp_v3_priv_secret
                if secret and secret.ciphertext:
                    return decrypt_secret(secret.ciphertext)
            except Exception:
                return None
        return None

    @snmp_v3_priv_key.setter
    def snmp_v3_priv_key(self, value: str | None) -> None:
        from yaar.models.secret_store import SecretStore

        old_secret_id = self.snmp_v3_priv_secret_id
        if value:
            identifier = (
                str(self.id)
                if self.id is not None
                else (self.hostname or self.ip_address or "unknown")
            )
            secret = SecretStore(
                name=f"device:{identifier}:snmpv3_priv",
                secret_type="snmpv3_priv",
                ciphertext=encrypt_secret(value),
                active=True,
            )
            db.session.add(secret)
            db.session.flush()
            self.snmp_v3_priv_secret_id = secret.id
        else:
            self.snmp_v3_priv_secret_id = None

        if old_secret_id:
            old = SecretStore.query.get(old_secret_id)
            if old:
                old.active = False

    @property
    def ssh_password(self) -> str | None:
        if self.ssh_password_secret_id:
            try:
                secret = self.ssh_password_secret
                if secret and secret.ciphertext:
                    return decrypt_secret(secret.ciphertext)
            except Exception:
                return None
        return None

    @ssh_password.setter
    def ssh_password(self, value: str | None) -> None:
        from yaar.models.secret_store import SecretStore

        old_secret_id = self.ssh_password_secret_id
        if value:
            identifier = (
                str(self.id)
                if self.id is not None
                else (self.hostname or self.ip_address or "unknown")
            )
            secret = SecretStore(
                name=f"device:{identifier}:ssh_password",
                secret_type="ssh_password",
                ciphertext=encrypt_secret(value),
                active=True,
            )
            db.session.add(secret)
            db.session.flush()
            self.ssh_password_secret_id = secret.id
        else:
            self.ssh_password_secret_id = None

        if old_secret_id:
            old = SecretStore.query.get(old_secret_id)
            if old:
                old.active = False

    def __repr__(self):
        return (
            f"Id={self.id}, Hostname={self.hostname}, IP Address={self.ip_address}, "
            f"Device Type={self.normalized_device_type}, "
            f"Serial Number={self.serial_number}, Firmware Version={self.firmware_version}, "
            f"Management VLAN={self.management_vlan}, Management IP={self.managament_ip}, "
            f"Management Subnet={self.managagement_subnet}, "
            f"Management Default Gateway={self.management_default_gateway}, "
            f"Model={self.model}, Manufacturer={self.manufacturer}, "
            f"Created At={self.created_at}, "
            f"Last Updated={self.last_updated}, "
            f"Alive Check={self.alive_check_method}, "
            f"Enrollment Source={self.enrollment_source}, "
            f"Enrollment Completed={self.enrollment_completed})"
        )

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "hostname": self.hostname,
            "ip_address": self.ip_address,
            "device_type": self.normalized_device_type,
            "ipv6_address": self.ipv6_address,
            "serial_number": self.serial_number,
            "firmware_version": self.firmware_version,
            "management_vlan": self.management_vlan,
            "managament_ip": self.managament_ip,
            "managagement_subnet": self.managagement_subnet,
            "management_default_gateway": self.management_default_gateway,
            "management_ipv6_address": self.management_ipv6_address,
            "management_ipv6_prefixlen": self.management_ipv6_prefixlen,
            "management_ipv6_gateway": self.management_ipv6_gateway,
            "model": self.model,
            "manufacturer": self.manufacturer,
            "system_description": self.system_description,
            "system_location": self.system_location,
            "system_uptime_ticks": self.system_uptime_ticks,
            "system_uptime_display": self.system_uptime_display,
            "created_at": self.created_at.isoformat(),
            "last_updated": self.last_updated.isoformat(),
            "alive_check_method": self.alive_check_method,
            "criticality": self.criticality,
            "snmp_port": self.snmp_port,
            "snmp_walk_mode": self.snmp_walk_mode,
            "script_execution_enabled": bool(self.script_execution_enabled),
            "ssh_username": self.ssh_username,
            "poller_group": self.poller_group or "default",
            "enrollment_source": self.normalized_enrollment_source,
            "enrollment_completed": bool(self.enrollment_completed),
        }

    @property
    def normalized_device_type(self) -> str:
        return normalize_device_type(self.device_type)

    @property
    def normalized_enrollment_source(self) -> str:
        source = (self.enrollment_source or "manual").strip().lower()
        if source not in {"manual", "snmp", "ipam"}:
            return "manual"
        return source

    @property
    def device_type_icon(self) -> str:
        return get_device_type_icon(self.device_type)

    @property
    def device_type_tone(self) -> str:
        return get_device_type_tone(self.device_type)

    @classmethod
    def get_all_devices(cls) -> list:
        return db.session.query(cls).all()

    @classmethod
    def get_device_by_ip(cls, ip_address: str):
        return db.session.query(cls).filter_by(ip_address=ip_address).first()

    @classmethod
    def get_device_by_hostname(cls, hostname: str):
        return db.session.query(cls).filter_by(hostname=hostname).first()
