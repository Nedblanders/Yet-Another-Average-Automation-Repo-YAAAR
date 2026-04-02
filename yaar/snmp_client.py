import asyncio
import logging
import re
import string
import time
from pathlib import Path

# SNMP symbol placeholders; these will be populated by _import_snmp_symbols() when pysnmp is imported.
CommunityData = None
ContextData = None
ObjectIdentity = None
ObjectType = None
SnmpEngine = None
UdpTransportTarget = None
UsmUserData = None
usmNoAuthProtocol = None
usmHMACMD5AuthProtocol = None
usmHMACSHAAuthProtocol = None
usmNoPrivProtocol = None
usmDESPrivProtocol = None
usmAesCfb128Protocol = None
getCmd = None
bulkCmd = None
bulkWalkCmd = None
nextCmd = None
walkCmd = None
_USING_GET_CMD = False

SNMP_AVAILABLE = False
SNMP_IMPORT_ERROR: Exception | None = None

logger = logging.getLogger(__name__)

_MIB_VIEW_CACHE = None
_MIB_VIEW_SIGNATURE = None
_BASE_MIBS = [
    "SNMPv2-SMI",
    "SNMPv2-TC",
    "SNMPv2-CONF",
    "SNMPv2-MIB",
]
_MIB_LOAD_FAILURES: set[str] = set()
_SNMP_BULK_MAX_REPETITIONS = 25

_NUMERIC_OID_RE = re.compile(r"^\d+(?:\.\d+)*$")
_SNMP_CORE_SYMBOLS = (
    "CommunityData",
    "ContextData",
    "ObjectIdentity",
    "ObjectType",
    "SnmpEngine",
    "UdpTransportTarget",
    "UsmUserData",
    "usmNoAuthProtocol",
    "usmHMACMD5AuthProtocol",
    "usmHMACSHAAuthProtocol",
    "usmNoPrivProtocol",
    "usmDESPrivProtocol",
    "usmAesCfb128Protocol",
)
_SNMP_IMPORT_VARIANTS = (
    (
        "pysnmp.hlapi",
        False,
        {
            "getCmd": "getCmd",
            "bulkCmd": "bulkCmd",
            "bulkWalkCmd": None,
            "nextCmd": "nextCmd",
            "walkCmd": "nextCmd",
        },
    ),
    (
        "pysnmp.hlapi.v3arch",
        True,
        {
            "getCmd": "get_cmd",
            "bulkCmd": "bulk_cmd",
            "bulkWalkCmd": "bulk_walk_cmd",
            "nextCmd": None,
            "walkCmd": "walk_cmd",
        },
    ),
)


def _resolve_auth_protocol(name: str | None):
    name = (name or "none").strip().lower()
    if name in {"none", "noauth"}:
        return usmNoAuthProtocol
    mapping = {
        "md5": usmHMACMD5AuthProtocol,
        "sha": usmHMACSHAAuthProtocol,
    }
    return mapping.get(name, usmHMACSHAAuthProtocol)


def _resolve_priv_protocol(name: str | None):
    name = (name or "none").strip().lower()
    if name in {"none", "nopriv"}:
        return usmNoPrivProtocol
    mapping = {
        "des": usmDESPrivProtocol,
        "aes": usmAesCfb128Protocol,
        "aes128": usmAesCfb128Protocol,
    }
    return mapping.get(name, usmAesCfb128Protocol)

def _import_snmp_symbols(
    module_name: str,
    command_symbols: dict[str, str | None],
) -> dict[str, object]:
    module = __import__(module_name, fromlist=["*"])
    symbols = {name: getattr(module, name) for name in _SNMP_CORE_SYMBOLS}
    for target_name, source_name in command_symbols.items():
        symbols[target_name] = (
            None if source_name is None else getattr(module, source_name)
        )
    return symbols


def _ensure_snmp_imported() -> tuple[bool, str | None]:
    """Load pysnmp symbols and cache them for reuse.

    Returns:
        Tuple of (available, error_message). error_message is None on success.
    """
    global _USING_GET_CMD
    global SNMP_AVAILABLE
    global SNMP_IMPORT_ERROR

    if SNMP_AVAILABLE:
        return True, None
    if SNMP_IMPORT_ERROR is not None:
        return False, str(SNMP_IMPORT_ERROR)

    last_error: Exception | None = None
    for module_name, using_get_cmd, command_symbols in _SNMP_IMPORT_VARIANTS:
        try:
            globals().update(_import_snmp_symbols(module_name, command_symbols))
        except (ImportError, AttributeError) as exc:
            last_error = exc
            continue

        _USING_GET_CMD = using_get_cmd
        SNMP_AVAILABLE = True
        SNMP_IMPORT_ERROR = None
        return True, None

    SNMP_AVAILABLE = False
    SNMP_IMPORT_ERROR = last_error
    return False, str(last_error) if last_error else "pysnmp is not installed."


def check_snmp_availability() -> tuple[bool, str | None]:
    """Check whether pysnmp can be imported.

    Returns:
        Tuple of (available, error_message). error_message is None on success.
    """
    available, error = _ensure_snmp_imported()
    if available:
        return True, None
    if error:
        return False, error
    if SNMP_IMPORT_ERROR:
        return False, str(SNMP_IMPORT_ERROR)
    return False, "pysnmp is not installed."


def _run_coroutine(coro):
    """Run a coroutine in a new event loop if none is running.

    Args:
        coro: Coroutine to execute.

    Returns:
        The coroutine result.

    Raises:
        RuntimeError: If called while an event loop is already running.
    """
    try:
        loop = asyncio.get_running_loop()
    except RuntimeError:
        loop = None
    if loop and loop.is_running():
        raise RuntimeError(
            "Cannot run coroutine while event loop is running; use async path."
        )
    return asyncio.run(coro)


def _collect_async_results(async_iter):
    """Collect all items from an async iterator into a list.

    Args:
        async_iter: Async iterator yielding items.

    Returns:
        List of collected items.
    """
    async def _collect():
        items = []
        async for item in async_iter:
            items.append(item)
        return items

    return _run_coroutine(_collect())


def _snmp_get(*args, **kwargs):
    """Execute a single SNMP GET for either pysnmp API variant.

    Args:
        *args: Positional arguments passed to the pysnmp get command.
        **kwargs: Keyword arguments passed to the pysnmp get command.

    Returns:
        The pysnmp GET result tuple.
    """
    result = getCmd(*args, **kwargs)
    if _USING_GET_CMD:
        if asyncio.iscoroutine(result):
            return _run_coroutine(result)
        return result
    return next(result)


def _normalize_walk_result(result):
    """Normalize walk results into a concrete sequence when needed.

    Args:
        result: Result from the pysnmp walk command.

    Returns:
        Normalized result suitable for iteration.
    """
    if _USING_GET_CMD:
        if asyncio.iscoroutine(result):
            result = _run_coroutine(result)
        if hasattr(result, "__aiter__"):
            result = _collect_async_results(result)
    return result


def _make_transport_target(host: str, port: int, timeout: int, retries: int):
    """Create a transport target for SNMP requests.

    Args:
        host: Target host or IP.
        port: UDP port for SNMP.
        timeout: Request timeout in seconds.
        retries: Number of retries.

    Returns:
        Transport target instance for the active pysnmp API.
    """
    if _USING_GET_CMD:
        target = UdpTransportTarget.create(
            (host, port),
            timeout=timeout,
            retries=retries,
        )
        if asyncio.iscoroutine(target):
            return _run_coroutine(target)
        return target
    return UdpTransportTarget((host, port), timeout=timeout, retries=retries)


def _build_security_data(
    *,
    community: str | None,
    snmp_version: str | None,
    v3_user: str | None,
    v3_auth_key: str | None,
    v3_auth_protocol: str | None,
    v3_priv_key: str | None,
    v3_priv_protocol: str | None,
):
    version = (snmp_version or "v2c").lower()
    if version in {"v3", "snmpv3"}:
        if not v3_user:
            raise ValueError("SNMPv3 username missing.")
        auth_key = v3_auth_key or None
        priv_key = v3_priv_key or None
        auth_protocol = _resolve_auth_protocol(v3_auth_protocol)
        priv_protocol = _resolve_priv_protocol(v3_priv_protocol)
        if not auth_key:
            auth_protocol = usmNoAuthProtocol
        if not priv_key:
            priv_protocol = usmNoPrivProtocol
        return UsmUserData(
            v3_user,
            authKey=auth_key,
            privKey=priv_key,
            authProtocol=auth_protocol,
            privProtocol=priv_protocol,
        )
    if not community:
        raise ValueError("SNMP community missing.")
    return CommunityData(community, mpModel=1)


async def _make_transport_target_async(
    host: str, port: int, timeout: int, retries: int
):
    """Create a transport target for async SNMP walks.

    Args:
        host: Target host or IP.
        port: UDP port for SNMP.
        timeout: Request timeout in seconds.
        retries: Number of retries.

    Returns:
        Transport target instance for the active pysnmp API.
    """
    target = UdpTransportTarget.create(
        (host, port),
        timeout=timeout,
        retries=retries,
    )
    if asyncio.iscoroutine(target):
        return await target
    return target


DEFAULT_OIDS = {
    "sysDescr": "1.3.6.1.2.1.1.1.0",
    "sysObjectID": "1.3.6.1.2.1.1.2.0",
    "sysUpTime": "1.3.6.1.2.1.1.3.0",
    "sysContact": "1.3.6.1.2.1.1.4.0",
    "sysName": "1.3.6.1.2.1.1.5.0",
    "sysLocation": "1.3.6.1.2.1.1.6.0",
    "ifNumber": "1.3.6.1.2.1.2.1.0",
    "serialNumber": "1.3.6.1.2.1.47.1.1.1.1.11.1",
}


def _decode_hex_string(value: str) -> str | None:
    """Decode a hex string payload into UTF-8 text.

    Args:
        value: String value that may be formatted as hex (prefixed with 0x).

    Returns:
        Decoded text if the value is a hex string, otherwise None.
    """
    if not value or not value.startswith("0x"):
        return None
    hex_part = value[2:]
    if len(hex_part) % 2 != 0:
        return None
    if any(ch not in string.hexdigits for ch in hex_part):
        return None
    try:
        decoded = bytes.fromhex(hex_part).decode("utf-8", errors="replace")
    except ValueError:
        return None
    return decoded if _is_printable_text(decoded) else None


def _is_printable_text(value: str) -> bool:
    if value == "":
        return True
    for char in value:
        if char in "\t\r\n":
            continue
        if not char.isprintable():
            return False
    return True


_CDP_CAPABILITIES_OID = "1.3.6.1.4.1.9.9.23.1.2.1.1.9"
_CDP_CAPABILITY_BITS = {
    0x01: "Router",
    0x02: "Transparent Bridge",
    0x04: "Source Route Bridge",
    0x08: "Switch",
    0x10: "Host",
    0x20: "IGMP",
    0x40: "Repeater",
}
_CDP_CAPABILITY_MASK = 0
for _bit in _CDP_CAPABILITY_BITS:
    _CDP_CAPABILITY_MASK |= _bit


def decode_cdp_capabilities(value) -> str | None:
    raw_int = None
    raw_bytes: bytes | None = None
    if value is None:
        return None
    if isinstance(value, (bytes, bytearray)):
        raw_bytes = bytes(value)
    elif hasattr(value, "asOctets"):
        try:
            raw = value.asOctets()
            if isinstance(raw, (bytes, bytearray)):
                raw_bytes = bytes(raw)
        except Exception:
            raw_bytes = None
    elif isinstance(value, int):
        raw_int = value
    elif isinstance(value, str):
        text = value.strip()
        if not text:
            return None
        if text.startswith("0x"):
            hex_part = text[2:]
            if hex_part:
                try:
                    raw_int = int(hex_part, 16)
                except ValueError:
                    raw_int = None
        elif re.match(r"^\d+(?:\.\d+){3}$", text):
            try:
                raw_bytes = bytes(int(part) for part in text.split("."))
            except (ValueError, OverflowError):
                raw_bytes = None
        else:
            try:
                raw_int = int(text)
            except ValueError:
                raw_int = None

    if raw_int is None and raw_bytes is not None:
        if not raw_bytes:
            return None
        raw_int = int.from_bytes(raw_bytes, byteorder="big", signed=False)

    if raw_int is None:
        return None
    if raw_int == 0:
        return "None"

    labels = [
        name for bit, name in _CDP_CAPABILITY_BITS.items() if raw_int & bit
    ]
    unknown_mask = raw_int & ~_CDP_CAPABILITY_MASK
    if unknown_mask:
        labels.append(f"Unknown(0x{unknown_mask:08x})")
    return ", ".join(labels) if labels else None


def _get_mib_view(mib_dir: Path | str | None, mib_modules: list[str] | None):
    global _MIB_VIEW_CACHE
    global _MIB_VIEW_SIGNATURE

    signature = _mib_signature(mib_dir, mib_modules)
    if _MIB_VIEW_CACHE is None or _MIB_VIEW_SIGNATURE != signature:
        _MIB_VIEW_CACHE = _build_mib_view(mib_dir, mib_modules)
        _MIB_VIEW_SIGNATURE = signature
    return _MIB_VIEW_CACHE


def _format_snmp_raw_value(value) -> str:
    if hasattr(value, "prettyPrint"):
        return value.prettyPrint()
    return str(value)


def _normalize_mib_value(value: str) -> str:
    match = re.match(r"^([A-Za-z][^()]*)\((-?\d+)\)$", value)
    if match:
        return match.group(1).strip()
    return value


def _format_snmp_display_value(
    oid: str,
    value,
    mib_view,
    errors: list[str] | None = None,
) -> str:
    if oid.startswith(_CDP_CAPABILITIES_OID):
        decoded = decode_cdp_capabilities(value)
        if decoded:
            return decoded

    if mib_view is not None:
        try:
            from pysnmp.smi import rfc1902

            obj = rfc1902.ObjectType(rfc1902.ObjectIdentity(oid), value)
            obj.resolveWithMib(mib_view)
            pretty = obj.prettyPrint()
            if " = " in pretty:
                pretty = pretty.split(" = ", 1)[1].strip()
            return _normalize_mib_value(pretty)
        except Exception as exc:
            if errors is not None:
                message = f"{oid}: {exc}"
                if message not in errors:
                    errors.append(message)

    if hasattr(value, "asOctets"):
        try:
            raw = value.asOctets()
            if isinstance(raw, (bytes, bytearray)):
                raw_bytes = bytes(raw)
                try:
                    decoded = raw_bytes.decode("utf-8")
                except UnicodeDecodeError:
                    decoded = None
                if decoded is not None and _is_printable_text(decoded):
                    return decoded
        except Exception:
            pass

    text = _format_snmp_raw_value(value)
    decoded = _decode_hex_string(text)
    return decoded if decoded is not None else text


def _mib_signature(
    mib_dir: Path | str | None, mib_modules: list[str] | None
) -> tuple:
    """Build a signature for MIB sources and module list.

    Args:
        mib_dir: Directory containing MIB files, if any.
        mib_modules: Explicit list of MIB module names.

    Returns:
        Tuple representing current MIB source signature.
    """
    modules_signature = tuple(mib_modules or [])
    if not mib_dir:
        return ("modules", modules_signature)
    try:
        entries = []
        mib_path = Path(mib_dir)
        for item in mib_path.iterdir():
            if item.is_file() and item.suffix.lower() == ".py":
                entries.append((item.name, item.stat().st_mtime_ns))
        return ("modules", modules_signature, "files", tuple(sorted(entries)))
    except FileNotFoundError:
        return ("modules", modules_signature)


def _discover_mib_modules(mib_dir: Path | str | None) -> list[str]:
    """Discover MIB modules in a directory.

    Args:
        mib_dir: Directory containing MIB files, if any.

    Returns:
        Sorted list of module names.
    """
    if not mib_dir:
        return []
    mib_path = Path(mib_dir)
    if not mib_path.exists():
        return []
    modules: list[str] = []
    for entry in mib_path.iterdir():
        if not entry.is_file():
            continue
        if entry.suffix.lower() not in {".py"}:
            continue
        modules.append(entry.stem)
    return sorted(set(modules))


def _build_mib_view(mib_dir: Path | str | None, mib_modules: list[str] | None):
    """Build a MIB view controller using local compiled MIB sources.

    Args:
        mib_dir: Directory containing MIB files, if any.
        mib_modules: Explicit list of MIB module names to load.

    Returns:
        MibViewController for name resolution.
    """
    from pysnmp.smi import builder, view

    mib_builder = builder.MibBuilder()
    mib_builder.loadTexts = True

    if mib_dir:
        mib_path = Path(mib_dir)
        if mib_path.exists():
            mib_builder.add_mib_sources(builder.DirMibSource(str(mib_path)))
        else:
            logger.warning("MIB directory not found: %s", mib_path)

    modules = list(mib_modules or [])
    if not modules:
        modules = _discover_mib_modules(mib_dir)
        if modules:
            for base_module in _BASE_MIBS:
                if base_module not in modules:
                    modules.append(base_module)
        else:
            modules = list(_BASE_MIBS)

    for module in modules:
        try:
            mib_builder.load_modules(module)
        except Exception as exc:
            if module not in _MIB_LOAD_FAILURES:
                _MIB_LOAD_FAILURES.add(module)
                logger.debug("Failed to load MIB module %s: %s", module, exc)

    return view.MibViewController(mib_builder)


def resolve_oid_names(
    oids: list[str],
    mib_dir: Path | str | None,
    mib_modules: list[str] | None = None,
) -> dict[str, str]:
    """Resolve OID strings into MIB names using the local view.

    Args:
        oids: List of numeric OID strings.
        mib_dir: Directory containing MIB files, if any.
        mib_modules: Explicit list of MIB module names to load.

    Returns:
        Mapping of OID string to resolved name.
    """
    global _MIB_VIEW_CACHE
    global _MIB_VIEW_SIGNATURE

    signature = _mib_signature(mib_dir, mib_modules)
    if _MIB_VIEW_CACHE is None or _MIB_VIEW_SIGNATURE != signature:
        _MIB_VIEW_CACHE = _build_mib_view(mib_dir, mib_modules)
        _MIB_VIEW_SIGNATURE = signature

    if _MIB_VIEW_CACHE is None:
        return {}

    try:
        from pysnmp.proto.rfc1902 import ObjectName
    except Exception:
        return {}

    resolved: dict[str, str] = {}
    for oid in oids:
        try:
            module, symbol, suffix = _MIB_VIEW_CACHE.get_node_location(ObjectName(oid))
            suffix_parts = list(suffix)
            suffix_text = ""
            if suffix_parts:
                suffix_text = "." + ".".join(str(part) for part in suffix_parts)
            resolved[oid] = f"{module}::{symbol}{suffix_text}"
        except Exception:
            continue
    return resolved


def _split_mib_name(oid: str) -> tuple[str | None, str | None, str]:
    """Split a textual MIB reference into module, symbol, and suffix.

    Args:
        oid: Textual OID name, e.g. IF-MIB::ifDescr.1

    Returns:
        Tuple of (module, symbol, suffix). module/symbol are None if parsing fails.
    """
    if not oid or "::" not in oid:
        return None, None, ""
    module, rest = oid.split("::", 1)
    if not module or not rest:
        return None, None, ""
    symbol, *suffix_parts = rest.split(".")
    suffix = ".".join(part for part in suffix_parts if part)
    return module.strip(), symbol.strip(), suffix


def resolve_mib_oids(
    oids: list[str],
    mib_dir: Path | str | None,
    mib_modules: list[str] | None = None,
) -> dict[str, str]:
    """Resolve MIB names into numeric OID strings using the local view.

    Args:
        oids: List of OID names (e.g. IF-MIB::ifDescr) or numeric OIDs.
        mib_dir: Directory containing MIB files, if any.
        mib_modules: Explicit list of MIB module names to load.

    Returns:
        Mapping of input OID strings to numeric OID strings.
    """
    global _MIB_VIEW_CACHE
    global _MIB_VIEW_SIGNATURE

    available, error = _ensure_snmp_imported()
    if not available:
        logger.warning("MIB resolution unavailable: %s", error)
        return {}

    signature = _mib_signature(mib_dir, mib_modules)
    if _MIB_VIEW_CACHE is None or _MIB_VIEW_SIGNATURE != signature:
        _MIB_VIEW_CACHE = _build_mib_view(mib_dir, mib_modules)
        _MIB_VIEW_SIGNATURE = signature

    if _MIB_VIEW_CACHE is None:
        return {}

    try:
        from pysnmp.smi import rfc1902
    except Exception:
        return {}

    resolved: dict[str, str] = {}
    for oid in oids:
        if not oid:
            continue
        if _NUMERIC_OID_RE.match(oid):
            resolved[oid] = oid.lstrip(".")
            continue
        module, symbol, suffix = _split_mib_name(oid)
        if not module or not symbol:
            continue
        try:
            identity = rfc1902.ObjectIdentity(module, symbol)
            identity.resolveWithMib(_MIB_VIEW_CACHE)
            numeric = str(identity.getOid())
            numeric = numeric.lstrip(".")
            if suffix:
                numeric = f"{numeric}.{suffix}"
            resolved[oid] = numeric
        except Exception as exc:
            logger.warning("Failed to resolve MIB name %s: %s", oid, exc)
    return resolved


def fetch_snmp_data(
    host: str,
    community: str | None,
    port: int = 161,
    timeout: int = 1,
    retries: int = 1,
    oids: dict[str, str] | None = None,
    mib_dir: Path | str | None = None,
    mib_modules: list[str] | None = None,
    include_display: bool = False,
    snmp_version: str | None = None,
    v3_user: str | None = None,
    v3_auth_key: str | None = None,
    v3_auth_protocol: str | None = None,
    v3_priv_key: str | None = None,
    v3_priv_protocol: str | None = None,
) -> tuple[bool, dict[str, str], str | None]:
    """Fetch a small set of SNMP OIDs using a single GET.

    Args:
        host: Target host or IP.
        community: SNMP community string (for SNMPv2c).
        port: UDP port for SNMP.
        timeout: Request timeout in seconds.
        retries: Number of retries.
        oids: Mapping of name to OID string.
        mib_dir: Directory containing MIB files, if any.
        mib_modules: Explicit list of MIB module names to load for decoding.
        include_display: When True, include decoded display values.

    Returns:
        Tuple of (success, data, error_message).
    """
    available, error = _ensure_snmp_imported()
    if not available:
        return False, {}, error or "pysnmp is not installed."
    if not host:
        return False, {}, "SNMP host missing."

    snmp_version_text = (snmp_version or "v2c").strip().lower()
    oids = oids or DEFAULT_OIDS
    object_types = [
        ObjectType(ObjectIdentity(oid)) for oid in oids.values()
    ]

    try:
        security = _build_security_data(
            community=community,
            snmp_version=snmp_version,
            v3_user=v3_user,
            v3_auth_key=v3_auth_key,
            v3_auth_protocol=v3_auth_protocol,
            v3_priv_key=v3_priv_key,
            v3_priv_protocol=v3_priv_protocol,
        )
    except ValueError as exc:
        message = str(exc)
        logger.warning(
            "SNMP GET request not sent. host=%s port=%s version=%s error=%s",
            host,
            port,
            snmp_version_text,
            message,
        )
        return False, {}, message

    logger.debug(
        "SNMP GET request starting. host=%s port=%s version=%s timeout=%ss retries=%s oid_count=%s include_display=%s",
        host,
        port,
        snmp_version_text,
        timeout,
        retries,
        len(oids),
        include_display,
    )
    request_started = time.monotonic()

    try:
        result = _snmp_get(
            SnmpEngine(),
            security,
            _make_transport_target(host, port, timeout, retries),
            ContextData(),
            *object_types,
        )
    except Exception:
        duration_ms = int((time.monotonic() - request_started) * 1000)
        logger.exception(
            "SNMP GET request raised exception. host=%s port=%s version=%s duration_ms=%s",
            host,
            port,
            snmp_version_text,
            duration_ms,
        )
        raise

    error_indication, error_status, error_index, var_binds = result
    duration_ms = int((time.monotonic() - request_started) * 1000)

    if error_indication:
        logger.warning(
            "SNMP GET request failed. host=%s port=%s version=%s duration_ms=%s error=%s",
            host,
            port,
            snmp_version_text,
            duration_ms,
            error_indication,
        )
        return False, {}, str(error_indication)
    if error_status:
        message = f"{error_status.prettyPrint()} at {error_index}"
        logger.warning(
            "SNMP GET request failed with status. host=%s port=%s version=%s duration_ms=%s error=%s",
            host,
            port,
            snmp_version_text,
            duration_ms,
            message,
        )
        return False, {}, message

    logger.debug(
        "SNMP GET request succeeded. host=%s port=%s version=%s duration_ms=%s var_binds=%s",
        host,
        port,
        snmp_version_text,
        duration_ms,
        len(var_binds),
    )

    data: dict[str, str] = {}
    display: dict[str, str] = {}
    mib_errors: list[str] = []
    mib_view = _get_mib_view(mib_dir, mib_modules) if include_display else None
    for name, (oid, value) in zip(oids.keys(), var_binds):
        data[name] = _format_snmp_raw_value(value)
        if include_display:
            display[name] = _format_snmp_display_value(
                str(oid),
                value,
                mib_view,
                errors=mib_errors,
            )
    if include_display and display:
        data["_display"] = display
    if include_display and mib_errors:
        data["_mib_errors"] = mib_errors[:50]
    if include_display:
        logger.debug(
            "SNMP MIB parsing complete. host=%s port=%s display_values=%s mib_errors=%s",
            host,
            port,
            len(display),
            len(mib_errors),
        )

    return True, data, None


def walk_snmp_data(
    host: str,
    community: str | None,
    roots: list[str],
    port: int = 161,
    timeout: int = 1,
    retries: int = 1,
    max_oids: int | None = None,
    mib_dir: Path | str | None = None,
    mib_modules: list[str] | None = None,
    include_display: bool = False,
    snmp_version: str | None = None,
    v3_user: str | None = None,
    v3_auth_key: str | None = None,
    v3_auth_protocol: str | None = None,
    v3_priv_key: str | None = None,
    v3_priv_protocol: str | None = None,
) -> tuple[bool, dict[str, str], str | None, dict[str, str]]:
    """Walk OID subtrees and return values.

    Args:
        host: Target host or IP.
        community: SNMP community string (for SNMPv2c).
        roots: List of OID roots to walk.
        port: UDP port for SNMP.
        timeout: Request timeout in seconds.
        retries: Number of retries.
        max_oids: Optional cap on number of OIDs to collect.
        mib_dir: Directory containing MIB files, if any.
        mib_modules: Explicit list of MIB module names to load for decoding.
        include_display: When True, include decoded display values.

    Returns:
        Tuple of (success, data, error_message, display_data).
    """
    available, error = _ensure_snmp_imported()
    if not available:
        return False, {}, error or "pysnmp is not installed.", {}
    if not host:
        return False, {}, "SNMP host missing.", {}
    if not roots:
        return False, {}, "SNMP walk roots not configured.", {}

    try:
        security = _build_security_data(
            community=community,
            snmp_version=snmp_version,
            v3_user=v3_user,
            v3_auth_key=v3_auth_key,
            v3_auth_protocol=v3_auth_protocol,
            v3_priv_key=v3_priv_key,
            v3_priv_protocol=v3_priv_protocol,
        )
    except ValueError as exc:
        return False, {}, str(exc), {}

    data: dict[str, str] = {}
    display_data: dict[str, str] = {}
    mib_errors: list[str] = []
    max_oids = max_oids or None
    mib_view = _get_mib_view(mib_dir, mib_modules) if include_display else None
    use_bulk_walk = (
        (
            (_USING_GET_CMD and bulkWalkCmd is not None)
            or (not _USING_GET_CMD and bulkCmd is not None)
        )
        and (snmp_version or "2c").strip().lower() not in {"1", "v1", "snmpv1"}
    )

    def _finalize_display() -> dict[str, str]:
        return dict(display_data)

    async def _walk_async() -> tuple[bool, dict[str, str], str | None, dict[str, str]]:
        for root in roots:
            if walkCmd is None and not use_bulk_walk:
                return False, data, "SNMP walk is not available.", display_data
            object_type = ObjectType(ObjectIdentity(root))
            transport_target = await _make_transport_target_async(host, port, timeout, retries)
            if use_bulk_walk:
                walker = bulkWalkCmd(
                    SnmpEngine(),
                    security,
                    transport_target,
                    ContextData(),
                    0,
                    _SNMP_BULK_MAX_REPETITIONS,
                    object_type,
                    lexicographicMode=False,
                    ignoreNonIncreasingOid=True,
                )
            else:
                walker = walkCmd(
                    SnmpEngine(),
                    security,
                    transport_target,
                    ContextData(),
                    object_type,
                    lexicographicMode=False,
                    ignoreNonIncreasingOid=True,
                )
            async for error_indication, error_status, error_index, var_binds in walker:
                if error_indication:
                    logger.warning("SNMP walk error: %s", error_indication)
                    return False, data, str(error_indication), display_data
                if error_status:
                    message = f"{error_status.prettyPrint()} at {error_index}"
                    logger.warning("SNMP walk error status: %s", message)
                    return False, data, message, display_data

                for oid, value in var_binds:
                    oid_text = str(oid)
                    data[oid_text] = _format_snmp_raw_value(value)
                    if include_display:
                        display_data[oid_text] = _format_snmp_display_value(
                            oid_text,
                            value,
                            mib_view,
                            errors=mib_errors,
                        )
                    if max_oids and len(data) >= max_oids:
                        return True, data, None, _finalize_display()
        return True, data, None, _finalize_display()

    if _USING_GET_CMD:
        return _run_coroutine(_walk_async())

    for root in roots:
        if nextCmd is None and not use_bulk_walk:
            return False, data, "SNMP walk is not available.", display_data
        object_types = [ObjectType(ObjectIdentity(root))]
        transport_target = _make_transport_target(host, port, timeout, retries)
        if use_bulk_walk:
            result = bulkCmd(
                SnmpEngine(),
                security,
                transport_target,
                ContextData(),
                0,
                _SNMP_BULK_MAX_REPETITIONS,
                *object_types,
                lexicographicMode=False,
                ignoreNonIncreasingOid=True,
            )
        else:
            result = nextCmd(
                SnmpEngine(),
                security,
                transport_target,
                ContextData(),
                *object_types,
                lexicographicMode=False,
                ignoreNonIncreasingOid=True,
            )

        for error_indication, error_status, error_index, var_binds in result:
            if error_indication:
                logger.warning("SNMP walk error: %s", error_indication)
                return False, data, str(error_indication), display_data
            if error_status:
                message = f"{error_status.prettyPrint()} at {error_index}"
                logger.warning("SNMP walk error status: %s", message)
                return False, data, message, display_data

            for oid, value in var_binds:
                oid_text = str(oid)
                data[oid_text] = _format_snmp_raw_value(value)
                if include_display:
                    display_data[oid_text] = _format_snmp_display_value(
                        oid_text,
                        value,
                        mib_view,
                        errors=mib_errors,
                    )
                if max_oids and len(data) >= max_oids:
                    return True, data, None, _finalize_display()

    return True, data, None, _finalize_display()
