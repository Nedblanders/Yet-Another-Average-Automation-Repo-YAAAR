from __future__ import annotations

from dataclasses import dataclass, field
import ipaddress

from yaar.snmp_client import resolve_mib_oids, walk_snmp_data


REQUIRED_MIBS = [
    "IF-MIB",
    "IP-MIB",
    "IP-FORWARD-MIB",
    "INET-ADDRESS-MIB",
    "CISCO-CDP-MIB",
]


IF_TABLE_OIDS = {
    "ifIndex": ("IF-MIB::ifIndex", "1.3.6.1.2.1.2.2.1.1"),
    "ifDescr": ("IF-MIB::ifDescr", "1.3.6.1.2.1.2.2.1.2"),
    "ifType": ("IF-MIB::ifType", "1.3.6.1.2.1.2.2.1.3"),
    "ifMtu": ("IF-MIB::ifMtu", "1.3.6.1.2.1.2.2.1.4"),
    "ifSpeed": ("IF-MIB::ifSpeed", "1.3.6.1.2.1.2.2.1.5"),
    "ifAdminStatus": ("IF-MIB::ifAdminStatus", "1.3.6.1.2.1.2.2.1.7"),
    "ifOperStatus": ("IF-MIB::ifOperStatus", "1.3.6.1.2.1.2.2.1.8"),
    "ifInOctets": ("IF-MIB::ifInOctets", "1.3.6.1.2.1.2.2.1.10"),
    "ifInUcastPkts": ("IF-MIB::ifInUcastPkts", "1.3.6.1.2.1.2.2.1.11"),
    "ifInDiscards": ("IF-MIB::ifInDiscards", "1.3.6.1.2.1.2.2.1.13"),
    "ifInErrors": ("IF-MIB::ifInErrors", "1.3.6.1.2.1.2.2.1.14"),
    "ifOutOctets": ("IF-MIB::ifOutOctets", "1.3.6.1.2.1.2.2.1.16"),
    "ifOutUcastPkts": ("IF-MIB::ifOutUcastPkts", "1.3.6.1.2.1.2.2.1.17"),
    "ifOutDiscards": ("IF-MIB::ifOutDiscards", "1.3.6.1.2.1.2.2.1.19"),
    "ifOutErrors": ("IF-MIB::ifOutErrors", "1.3.6.1.2.1.2.2.1.20"),
}

IFX_TABLE_OIDS = {
    "ifName": ("IF-MIB::ifName", "1.3.6.1.2.1.31.1.1.1.1"),
    "ifInMulticastPkts": (
        "IF-MIB::ifInMulticastPkts",
        "1.3.6.1.2.1.31.1.1.1.2",
    ),
    "ifInBroadcastPkts": (
        "IF-MIB::ifInBroadcastPkts",
        "1.3.6.1.2.1.31.1.1.1.3",
    ),
    "ifOutMulticastPkts": (
        "IF-MIB::ifOutMulticastPkts",
        "1.3.6.1.2.1.31.1.1.1.4",
    ),
    "ifOutBroadcastPkts": (
        "IF-MIB::ifOutBroadcastPkts",
        "1.3.6.1.2.1.31.1.1.1.5",
    ),
    "ifHCInOctets": ("IF-MIB::ifHCInOctets", "1.3.6.1.2.1.31.1.1.1.6"),
    "ifHCInUcastPkts": (
        "IF-MIB::ifHCInUcastPkts",
        "1.3.6.1.2.1.31.1.1.1.7",
    ),
    "ifHCInMulticastPkts": (
        "IF-MIB::ifHCInMulticastPkts",
        "1.3.6.1.2.1.31.1.1.1.8",
    ),
    "ifHCInBroadcastPkts": (
        "IF-MIB::ifHCInBroadcastPkts",
        "1.3.6.1.2.1.31.1.1.1.9",
    ),
    "ifHCOutOctets": ("IF-MIB::ifHCOutOctets", "1.3.6.1.2.1.31.1.1.1.10"),
    "ifHCOutUcastPkts": (
        "IF-MIB::ifHCOutUcastPkts",
        "1.3.6.1.2.1.31.1.1.1.11",
    ),
    "ifHCOutMulticastPkts": (
        "IF-MIB::ifHCOutMulticastPkts",
        "1.3.6.1.2.1.31.1.1.1.12",
    ),
    "ifHCOutBroadcastPkts": (
        "IF-MIB::ifHCOutBroadcastPkts",
        "1.3.6.1.2.1.31.1.1.1.13",
    ),
    "ifHighSpeed": ("IF-MIB::ifHighSpeed", "1.3.6.1.2.1.31.1.1.1.15"),
    "ifAlias": ("IF-MIB::ifAlias", "1.3.6.1.2.1.31.1.1.1.18"),
}

IP_ADDRESS_TABLE_OIDS = {
    "ipAddressIfIndex": ("IP-MIB::ipAddressIfIndex", "1.3.6.1.2.1.4.34.1.3"),
    "ipAddressPrefix": ("IP-MIB::ipAddressPrefix", "1.3.6.1.2.1.4.34.1.5"),
}

IP_AD_ENT_OIDS = {
    "ipAdEntAddr": ("IP-MIB::ipAdEntAddr", "1.3.6.1.2.1.4.20.1.1"),
    "ipAdEntIfIndex": ("IP-MIB::ipAdEntIfIndex", "1.3.6.1.2.1.4.20.1.2"),
    "ipAdEntNetMask": ("IP-MIB::ipAdEntNetMask", "1.3.6.1.2.1.4.20.1.3"),
}

CDP_CACHE_OIDS = {
    "cdpCacheDeviceId": (
        "CISCO-CDP-MIB::cdpCacheDeviceId",
        "1.3.6.1.4.1.9.9.23.1.2.1.1.6",
    ),
    "cdpCacheDevicePort": (
        "CISCO-CDP-MIB::cdpCacheDevicePort",
        "1.3.6.1.4.1.9.9.23.1.2.1.1.7",
    ),
    "cdpCachePlatform": (
        "CISCO-CDP-MIB::cdpCachePlatform",
        "1.3.6.1.4.1.9.9.23.1.2.1.1.8",
    ),
    "cdpCacheCapabilities": (
        "CISCO-CDP-MIB::cdpCacheCapabilities",
        "1.3.6.1.4.1.9.9.23.1.2.1.1.9",
    ),
}

CIDR_ROUTE_OIDS = {
    "ipCidrRouteDest": (
        "IP-FORWARD-MIB::ipCidrRouteDest",
        "1.3.6.1.2.1.4.24.4.1.1",
    ),
    "ipCidrRouteMask": (
        "IP-FORWARD-MIB::ipCidrRouteMask",
        "1.3.6.1.2.1.4.24.4.1.2",
    ),
    "ipCidrRouteNextHop": (
        "IP-FORWARD-MIB::ipCidrRouteNextHop",
        "1.3.6.1.2.1.4.24.4.1.4",
    ),
    "ipCidrRouteIfIndex": (
        "IP-FORWARD-MIB::ipCidrRouteIfIndex",
        "1.3.6.1.2.1.4.24.4.1.5",
    ),
    "ipCidrRouteProto": (
        "IP-FORWARD-MIB::ipCidrRouteProto",
        "1.3.6.1.2.1.4.24.4.1.7",
    ),
}

IP_ROUTE_OIDS = {
    "ipRouteDest": ("IP-MIB::ipRouteDest", "1.3.6.1.2.1.4.21.1.1"),
    "ipRouteIfIndex": ("IP-MIB::ipRouteIfIndex", "1.3.6.1.2.1.4.21.1.2"),
    "ipRouteNextHop": ("IP-MIB::ipRouteNextHop", "1.3.6.1.2.1.4.21.1.7"),
    "ipRouteProto": ("IP-MIB::ipRouteProto", "1.3.6.1.2.1.4.21.1.9"),
    "ipRouteMask": ("IP-MIB::ipRouteMask", "1.3.6.1.2.1.4.21.1.11"),
}


IF_STATUS_TEXT = {
    1: "up",
    2: "down",
    3: "testing",
    4: "unknown",
    5: "dormant",
    6: "notPresent",
    7: "lowerLayerDown",
}

INET_ADDRESS_TYPES = {
    1: "ipv4",
    2: "ipv6",
    3: "ipv4z",
    4: "ipv6z",
}


@dataclass
class InterfaceCounters:
    """Interface packet and error counters from IF-MIB/IF-MIB::ifXTable."""
    in_octets: int | None = None
    out_octets: int | None = None
    in_ucast_pkts: int | None = None
    out_ucast_pkts: int | None = None
    in_mcast_pkts: int | None = None
    out_mcast_pkts: int | None = None
    in_bcast_pkts: int | None = None
    out_bcast_pkts: int | None = None
    in_errors: int | None = None
    out_errors: int | None = None
    in_discards: int | None = None
    out_discards: int | None = None
    hc_in_octets: int | None = None
    hc_out_octets: int | None = None
    hc_in_ucast_pkts: int | None = None
    hc_out_ucast_pkts: int | None = None
    hc_in_mcast_pkts: int | None = None
    hc_out_mcast_pkts: int | None = None
    hc_in_bcast_pkts: int | None = None
    hc_out_bcast_pkts: int | None = None


@dataclass
class InterfaceAddress:
    """An IP address assigned to an interface."""
    ip: str
    prefix_length: int | None = None
    netmask: str | None = None
    family: str | None = None


@dataclass
class NeighborInfo:
    """A neighbor entry discovered via CDP (LLDP-ready)."""
    local_ifindex: int
    local_if_name: str | None
    remote_device_id: str | None
    remote_port: str | None
    platform: str | None = None
    capabilities: str | None = None
    protocol: str = "cdp"


@dataclass
class InterfaceInfo:
    """Interface inventory details keyed by ifIndex."""
    if_index: int
    name: str | None
    descr: str | None
    alias: str | None
    admin_status: int | None
    oper_status: int | None
    if_type: int | None
    mtu: int | None
    speed_bps: int | None
    high_speed_mbps: int | None
    counters: InterfaceCounters = field(default_factory=InterfaceCounters)
    addresses: list[InterfaceAddress] = field(default_factory=list)
    neighbors: list[NeighborInfo] = field(default_factory=list)


@dataclass
class RouteInfo:
    """A single IPv4 route entry from IP-FORWARD-MIB/IP-MIB."""
    destination: str | None
    mask: str | None
    prefix_length: int | None
    next_hop: str | None
    if_index: int | None
    protocol: str | None


def _resolve_oid_map(
    oid_map: dict[str, tuple[str, str]],
    mib_dir,
    mib_modules,
) -> dict[str, str]:
    names = [entry[0] for entry in oid_map.values()]
    resolved = resolve_mib_oids(names, mib_dir, mib_modules)
    output: dict[str, str] = {}
    for key, (name, fallback) in oid_map.items():
        output[key] = resolved.get(name, fallback)
    return output


def _to_int(value: str | None) -> int | None:
    if value is None:
        return None
    text = str(value).strip()
    if not text:
        return None
    try:
        return int(float(text))
    except ValueError:
        return None


def _suffix_to_parts(suffix: str) -> list[int]:
    if not suffix:
        return []
    parts: list[int] = []
    for item in suffix.split("."):
        if not item:
            continue
        try:
            parts.append(int(item))
        except ValueError:
            return []
    return parts


def _map_by_index(walk_data: dict[str, str], base_oid: str) -> dict[int, str]:
    prefix = f"{base_oid}."
    values: dict[int, str] = {}
    for oid, value in walk_data.items():
        if not oid.startswith(prefix):
            continue
        suffix = oid[len(prefix):]
        if not suffix or "." in suffix:
            continue
        try:
            index = int(suffix)
        except ValueError:
            continue
        values[index] = value
    return values


def _map_by_suffix(walk_data: dict[str, str], base_oid: str) -> dict[str, str]:
    prefix = f"{base_oid}."
    values: dict[str, str] = {}
    for oid, value in walk_data.items():
        if not oid.startswith(prefix):
            continue
        suffix = oid[len(prefix):]
        if not suffix:
            continue
        values[suffix] = value
    return values


def _decode_if_status(value: int | None) -> str | None:
    if value is None:
        return None
    return IF_STATUS_TEXT.get(value)


def _pick_interface_name(if_name: str | None, if_descr: str | None) -> str | None:
    if if_name:
        cleaned = str(if_name).strip()
        if cleaned:
            return cleaned
    if if_descr:
        cleaned = str(if_descr).strip()
        if cleaned:
            return cleaned
    return None


def _parse_inet_address(parts: list[int]) -> tuple[int, str] | None:
    if not parts:
        return None
    addr_type = parts[0]
    base_len = 4 if addr_type in (1, 3) else 16 if addr_type in (2, 4) else 0
    if base_len == 0:
        return None

    addr_bytes: bytes | None = None
    if len(parts) >= 2:
        length = parts[1]
        if length in (base_len, base_len + 4) and len(parts) >= 2 + length:
            raw = parts[2 : 2 + length]
            if addr_type in (3, 4) and length > base_len:
                raw = raw[:base_len]
            addr_bytes = bytes(raw)
    if addr_bytes is None and len(parts) >= 1 + base_len:
        addr_bytes = bytes(parts[1 : 1 + base_len])

    if addr_bytes is None:
        return None
    try:
        address = str(ipaddress.ip_address(addr_bytes))
    except ValueError:
        return None
    return addr_type, address


def _netmask_to_prefix(mask: str | None) -> int | None:
    if not mask:
        return None
    try:
        return ipaddress.IPv4Network(f"0.0.0.0/{mask}").prefixlen
    except (ipaddress.AddressValueError, ValueError):
        return None


def _prefix_to_netmask(prefix: int | None) -> str | None:
    if prefix is None:
        return None
    try:
        return str(ipaddress.IPv4Network(f"0.0.0.0/{prefix}").netmask)
    except (ipaddress.AddressValueError, ValueError):
        return None


def _parse_prefix_pointer(value: str | None) -> int | None:
    if not value:
        return None
    text = str(value).strip()
    if not text or not text[0].isdigit():
        return None
    parts = _suffix_to_parts(text.strip("."))
    if not parts:
        return None
    return parts[-1]


def build_interface_map(
    walk_data: dict[str, str],
    if_oids: dict[str, str],
    ifx_oids: dict[str, str],
) -> dict[int, InterfaceInfo]:
    """Build InterfaceInfo objects keyed by ifIndex from walk data."""
    index_values = _map_by_index(walk_data, if_oids["ifIndex"])
    descr_values = _map_by_index(walk_data, if_oids["ifDescr"])
    name_values = _map_by_index(walk_data, ifx_oids["ifName"])
    alias_values = _map_by_index(walk_data, ifx_oids["ifAlias"])
    admin_values = _map_by_index(walk_data, if_oids["ifAdminStatus"])
    oper_values = _map_by_index(walk_data, if_oids["ifOperStatus"])
    mtu_values = _map_by_index(walk_data, if_oids["ifMtu"])
    speed_values = _map_by_index(walk_data, if_oids["ifSpeed"])
    type_values = _map_by_index(walk_data, if_oids["ifType"])
    high_speed_values = _map_by_index(walk_data, ifx_oids["ifHighSpeed"])

    counters = {
        "ifInOctets": _map_by_index(walk_data, if_oids["ifInOctets"]),
        "ifOutOctets": _map_by_index(walk_data, if_oids["ifOutOctets"]),
        "ifInUcastPkts": _map_by_index(walk_data, if_oids["ifInUcastPkts"]),
        "ifOutUcastPkts": _map_by_index(walk_data, if_oids["ifOutUcastPkts"]),
        "ifInDiscards": _map_by_index(walk_data, if_oids["ifInDiscards"]),
        "ifOutDiscards": _map_by_index(walk_data, if_oids["ifOutDiscards"]),
        "ifInErrors": _map_by_index(walk_data, if_oids["ifInErrors"]),
        "ifOutErrors": _map_by_index(walk_data, if_oids["ifOutErrors"]),
        "ifInMulticastPkts": _map_by_index(walk_data, ifx_oids["ifInMulticastPkts"]),
        "ifOutMulticastPkts": _map_by_index(walk_data, ifx_oids["ifOutMulticastPkts"]),
        "ifInBroadcastPkts": _map_by_index(walk_data, ifx_oids["ifInBroadcastPkts"]),
        "ifOutBroadcastPkts": _map_by_index(walk_data, ifx_oids["ifOutBroadcastPkts"]),
        "ifHCInOctets": _map_by_index(walk_data, ifx_oids["ifHCInOctets"]),
        "ifHCOutOctets": _map_by_index(walk_data, ifx_oids["ifHCOutOctets"]),
        "ifHCInUcastPkts": _map_by_index(walk_data, ifx_oids["ifHCInUcastPkts"]),
        "ifHCOutUcastPkts": _map_by_index(walk_data, ifx_oids["ifHCOutUcastPkts"]),
        "ifHCInMulticastPkts": _map_by_index(
            walk_data, ifx_oids["ifHCInMulticastPkts"]
        ),
        "ifHCOutMulticastPkts": _map_by_index(
            walk_data, ifx_oids["ifHCOutMulticastPkts"]
        ),
        "ifHCInBroadcastPkts": _map_by_index(
            walk_data, ifx_oids["ifHCInBroadcastPkts"]
        ),
        "ifHCOutBroadcastPkts": _map_by_index(
            walk_data, ifx_oids["ifHCOutBroadcastPkts"]
        ),
    }

    all_indexes = set(index_values.keys())
    for mapping in (
        descr_values,
        name_values,
        alias_values,
        admin_values,
        oper_values,
        mtu_values,
        speed_values,
        type_values,
        high_speed_values,
        *counters.values(),
    ):
        all_indexes.update(mapping.keys())

    interfaces: dict[int, InterfaceInfo] = {}
    for index in sorted(all_indexes):
        if_index = _to_int(index_values.get(index)) or index
        if_descr = descr_values.get(index)
        if_name = name_values.get(index)
        if_alias = alias_values.get(index)
        admin_status = _to_int(admin_values.get(index))
        oper_status = _to_int(oper_values.get(index))
        mtu = _to_int(mtu_values.get(index))
        if_type = _to_int(type_values.get(index))
        if_speed = _to_int(speed_values.get(index))
        if_high_speed = _to_int(high_speed_values.get(index))
        speed_bps = None
        if if_high_speed:
            speed_bps = if_high_speed * 1_000_000
        elif if_speed:
            speed_bps = if_speed

        interface_counters = InterfaceCounters(
            in_octets=_to_int(counters["ifInOctets"].get(index)),
            out_octets=_to_int(counters["ifOutOctets"].get(index)),
            in_ucast_pkts=_to_int(counters["ifInUcastPkts"].get(index)),
            out_ucast_pkts=_to_int(counters["ifOutUcastPkts"].get(index)),
            in_mcast_pkts=_to_int(counters["ifInMulticastPkts"].get(index)),
            out_mcast_pkts=_to_int(counters["ifOutMulticastPkts"].get(index)),
            in_bcast_pkts=_to_int(counters["ifInBroadcastPkts"].get(index)),
            out_bcast_pkts=_to_int(counters["ifOutBroadcastPkts"].get(index)),
            in_errors=_to_int(counters["ifInErrors"].get(index)),
            out_errors=_to_int(counters["ifOutErrors"].get(index)),
            in_discards=_to_int(counters["ifInDiscards"].get(index)),
            out_discards=_to_int(counters["ifOutDiscards"].get(index)),
            hc_in_octets=_to_int(counters["ifHCInOctets"].get(index)),
            hc_out_octets=_to_int(counters["ifHCOutOctets"].get(index)),
            hc_in_ucast_pkts=_to_int(counters["ifHCInUcastPkts"].get(index)),
            hc_out_ucast_pkts=_to_int(counters["ifHCOutUcastPkts"].get(index)),
            hc_in_mcast_pkts=_to_int(counters["ifHCInMulticastPkts"].get(index)),
            hc_out_mcast_pkts=_to_int(counters["ifHCOutMulticastPkts"].get(index)),
            hc_in_bcast_pkts=_to_int(counters["ifHCInBroadcastPkts"].get(index)),
            hc_out_bcast_pkts=_to_int(counters["ifHCOutBroadcastPkts"].get(index)),
        )

        interfaces[index] = InterfaceInfo(
            if_index=if_index,
            name=_pick_interface_name(if_name, if_descr),
            descr=if_descr,
            alias=if_alias,
            admin_status=admin_status,
            oper_status=oper_status,
            if_type=if_type,
            mtu=mtu,
            speed_bps=speed_bps,
            high_speed_mbps=if_high_speed,
            counters=interface_counters,
        )
    return interfaces


def build_ip_address_map(
    walk_data: dict[str, str],
    ip_oids: dict[str, str],
) -> tuple[dict[int, list[InterfaceAddress]], bool]:
    """Map ipAddressTable entries to interfaces, returning (map, used_table)."""
    ifindex_values = _map_by_suffix(walk_data, ip_oids["ipAddressIfIndex"])
    if not ifindex_values:
        return {}, False

    prefix_values = _map_by_suffix(walk_data, ip_oids["ipAddressPrefix"])
    addresses: dict[int, list[InterfaceAddress]] = {}
    prefix_by_key: dict[tuple[int, str], int | None] = {}

    for suffix, value in prefix_values.items():
        parts = _suffix_to_parts(suffix)
        parsed = _parse_inet_address(parts)
        if not parsed:
            continue
        addr_type, addr = parsed
        prefix_by_key[(addr_type, addr)] = _parse_prefix_pointer(value)

    for suffix, value in ifindex_values.items():
        parts = _suffix_to_parts(suffix)
        parsed = _parse_inet_address(parts)
        if not parsed:
            continue
        addr_type, addr = parsed
        if_index = _to_int(value)
        if if_index is None:
            continue
        prefix_len = prefix_by_key.get((addr_type, addr))
        family = INET_ADDRESS_TYPES.get(addr_type)
        netmask = _prefix_to_netmask(prefix_len) if family == "ipv4" else None
        entry = InterfaceAddress(
            ip=addr,
            prefix_length=prefix_len,
            netmask=netmask,
            family=family,
        )
        addresses.setdefault(if_index, []).append(entry)
    return addresses, True


def build_ip_address_map_legacy(
    walk_data: dict[str, str],
    ip_oids: dict[str, str],
) -> dict[int, list[InterfaceAddress]]:
    """Map legacy ipAddrTable entries to interfaces (IPv4 only)."""
    ifindex_values = _map_by_suffix(walk_data, ip_oids["ipAdEntIfIndex"])
    mask_values = _map_by_suffix(walk_data, ip_oids["ipAdEntNetMask"])
    addresses: dict[int, list[InterfaceAddress]] = {}

    for suffix, value in ifindex_values.items():
        parts = _suffix_to_parts(suffix)
        if len(parts) != 4:
            continue
        ip = ".".join(str(part) for part in parts)
        if_index = _to_int(value)
        if if_index is None:
            continue
        mask = mask_values.get(suffix)
        prefix_len = _netmask_to_prefix(mask)
        entry = InterfaceAddress(
            ip=ip,
            prefix_length=prefix_len,
            netmask=mask,
            family="ipv4",
        )
        addresses.setdefault(if_index, []).append(entry)
    return addresses


def build_cdp_neighbors(
    walk_data: dict[str, str],
    cdp_oids: dict[str, str],
    interface_map: dict[int, InterfaceInfo],
) -> dict[int, list[NeighborInfo]]:
    """Build a neighbor map keyed by local ifIndex from CDP cache data."""
    device_ids = _map_by_suffix(walk_data, cdp_oids["cdpCacheDeviceId"])
    device_ports = _map_by_suffix(walk_data, cdp_oids["cdpCacheDevicePort"])
    platforms = _map_by_suffix(walk_data, cdp_oids["cdpCachePlatform"])
    capabilities = _map_by_suffix(walk_data, cdp_oids["cdpCacheCapabilities"])

    neighbors: dict[int, list[NeighborInfo]] = {}
    for suffix, device_id in device_ids.items():
        parts = _suffix_to_parts(suffix)
        if not parts:
            continue
        local_ifindex = parts[0]
        local_ifname = None
        interface = interface_map.get(local_ifindex)
        if interface:
            local_ifname = interface.name or interface.descr
        neighbor = NeighborInfo(
            local_ifindex=local_ifindex,
            local_if_name=local_ifname,
            remote_device_id=device_id,
            remote_port=device_ports.get(suffix),
            platform=platforms.get(suffix),
            capabilities=capabilities.get(suffix),
        )
        neighbors.setdefault(local_ifindex, []).append(neighbor)
    return neighbors


def build_routes(
    walk_data: dict[str, str],
    route_oids: dict[str, str],
) -> list[RouteInfo]:
    """Build routes from ipCidrRouteTable data."""
    dest_values = _map_by_suffix(walk_data, route_oids["ipCidrRouteDest"])
    if not dest_values:
        return []
    mask_values = _map_by_suffix(walk_data, route_oids["ipCidrRouteMask"])
    next_hop_values = _map_by_suffix(walk_data, route_oids["ipCidrRouteNextHop"])
    ifindex_values = _map_by_suffix(walk_data, route_oids["ipCidrRouteIfIndex"])
    proto_values = _map_by_suffix(walk_data, route_oids["ipCidrRouteProto"])

    routes: list[RouteInfo] = []
    for suffix, dest in dest_values.items():
        mask = mask_values.get(suffix)
        prefix_len = _netmask_to_prefix(mask)
        routes.append(
            RouteInfo(
                destination=dest,
                mask=mask,
                prefix_length=prefix_len,
                next_hop=next_hop_values.get(suffix),
                if_index=_to_int(ifindex_values.get(suffix)),
                protocol=proto_values.get(suffix),
            )
        )
    return routes


def build_routes_legacy(
    walk_data: dict[str, str],
    route_oids: dict[str, str],
) -> list[RouteInfo]:
    """Build routes from legacy ipRouteTable data."""
    dest_values = _map_by_suffix(walk_data, route_oids["ipRouteDest"])
    if not dest_values:
        return []
    mask_values = _map_by_suffix(walk_data, route_oids["ipRouteMask"])
    next_hop_values = _map_by_suffix(walk_data, route_oids["ipRouteNextHop"])
    ifindex_values = _map_by_suffix(walk_data, route_oids["ipRouteIfIndex"])
    proto_values = _map_by_suffix(walk_data, route_oids["ipRouteProto"])

    routes: list[RouteInfo] = []
    for suffix, dest in dest_values.items():
        mask = mask_values.get(suffix)
        prefix_len = _netmask_to_prefix(mask)
        routes.append(
            RouteInfo(
                destination=dest,
                mask=mask,
                prefix_length=prefix_len,
                next_hop=next_hop_values.get(suffix),
                if_index=_to_int(ifindex_values.get(suffix)),
                protocol=proto_values.get(suffix),
            )
        )
    return routes


def discover_interfaces(
    host: str,
    community: str | None,
    port: int,
    timeout: int,
    retries: int,
    mib_dir,
    snmp_version: str | None = None,
    v3_user: str | None = None,
    v3_auth_key: str | None = None,
    v3_auth_protocol: str | None = None,
    v3_priv_key: str | None = None,
    v3_priv_protocol: str | None = None,
) -> tuple[bool, dict[int, InterfaceInfo], dict[int, list[InterfaceAddress]], dict[int, list[NeighborInfo]], str | None]:
    """Walk interface, address, and CDP tables to populate interface inventory."""
    if_oids = _resolve_oid_map(IF_TABLE_OIDS, mib_dir, REQUIRED_MIBS)
    ifx_oids = _resolve_oid_map(IFX_TABLE_OIDS, mib_dir, REQUIRED_MIBS)
    roots = list(if_oids.values()) + list(ifx_oids.values())
    success, data, error, _display = walk_snmp_data(
        host,
        community,
        roots=roots,
        port=port,
        timeout=timeout,
        retries=retries,
        snmp_version=snmp_version,
        v3_user=v3_user,
        v3_auth_key=v3_auth_key,
        v3_auth_protocol=v3_auth_protocol,
        v3_priv_key=v3_priv_key,
        v3_priv_protocol=v3_priv_protocol,
    )
    if not success:
        return False, {}, {}, {}, error

    interfaces = build_interface_map(data, if_oids, ifx_oids)

    ip_oids = _resolve_oid_map(IP_ADDRESS_TABLE_OIDS, mib_dir, REQUIRED_MIBS)
    ip_success, ip_data, _ip_error, _ip_display = walk_snmp_data(
        host,
        community,
        roots=list(ip_oids.values()),
        port=port,
        timeout=timeout,
        retries=retries,
        snmp_version=snmp_version,
        v3_user=v3_user,
        v3_auth_key=v3_auth_key,
        v3_auth_protocol=v3_auth_protocol,
        v3_priv_key=v3_priv_key,
        v3_priv_protocol=v3_priv_protocol,
    )
    address_map, used_ip_table = (
        build_ip_address_map(ip_data, ip_oids) if ip_success else ({}, False)
    )
    if not used_ip_table:
        legacy_oids = _resolve_oid_map(IP_AD_ENT_OIDS, mib_dir, REQUIRED_MIBS)
        legacy_success, legacy_data, _legacy_error, _legacy_display = walk_snmp_data(
            host,
            community,
            roots=list(legacy_oids.values()),
            port=port,
            timeout=timeout,
            retries=retries,
            snmp_version=snmp_version,
            v3_user=v3_user,
            v3_auth_key=v3_auth_key,
            v3_auth_protocol=v3_auth_protocol,
            v3_priv_key=v3_priv_key,
            v3_priv_protocol=v3_priv_protocol,
        )
        if legacy_success:
            address_map = build_ip_address_map_legacy(legacy_data, legacy_oids)

    cdp_oids = _resolve_oid_map(CDP_CACHE_OIDS, mib_dir, REQUIRED_MIBS)
    cdp_success, cdp_data, _cdp_error, _cdp_display = walk_snmp_data(
        host,
        community,
        roots=list(cdp_oids.values()),
        port=port,
        timeout=timeout,
        retries=retries,
        snmp_version=snmp_version,
        v3_user=v3_user,
        v3_auth_key=v3_auth_key,
        v3_auth_protocol=v3_auth_protocol,
        v3_priv_key=v3_priv_key,
        v3_priv_protocol=v3_priv_protocol,
    )
    neighbor_map: dict[int, list[NeighborInfo]] = {}
    if cdp_success:
        neighbor_map = build_cdp_neighbors(cdp_data, cdp_oids, interfaces)

    for if_index, interface in interfaces.items():
        interface.addresses = address_map.get(if_index, [])
        interface.neighbors = neighbor_map.get(if_index, [])

    return True, interfaces, address_map, neighbor_map, None


def discover_routes(
    host: str,
    community: str | None,
    port: int,
    timeout: int,
    retries: int,
    mib_dir,
    snmp_version: str | None = None,
    v3_user: str | None = None,
    v3_auth_key: str | None = None,
    v3_auth_protocol: str | None = None,
    v3_priv_key: str | None = None,
    v3_priv_protocol: str | None = None,
) -> tuple[bool, list[RouteInfo], str | None]:
    """Discover IPv4 routes, preferring ipCidrRouteTable when available."""
    cidr_oids = _resolve_oid_map(CIDR_ROUTE_OIDS, mib_dir, REQUIRED_MIBS)
    success, data, error, display_data = walk_snmp_data(
        host,
        community,
        roots=list(cidr_oids.values()),
        port=port,
        timeout=timeout,
        retries=retries,
        mib_dir=mib_dir,
        mib_modules=REQUIRED_MIBS,
        include_display=True,
        snmp_version=snmp_version,
        v3_user=v3_user,
        v3_auth_key=v3_auth_key,
        v3_auth_protocol=v3_auth_protocol,
        v3_priv_key=v3_priv_key,
        v3_priv_protocol=v3_priv_protocol,
    )
    if success:
        route_data = display_data or data
        routes = build_routes(route_data, cidr_oids)
        if routes:
            return True, routes, None

    legacy_oids = _resolve_oid_map(IP_ROUTE_OIDS, mib_dir, REQUIRED_MIBS)
    legacy_success, legacy_data, legacy_error, legacy_display = walk_snmp_data(
        host,
        community,
        roots=list(legacy_oids.values()),
        port=port,
        timeout=timeout,
        retries=retries,
        mib_dir=mib_dir,
        mib_modules=REQUIRED_MIBS,
        include_display=True,
        snmp_version=snmp_version,
        v3_user=v3_user,
        v3_auth_key=v3_auth_key,
        v3_auth_protocol=v3_auth_protocol,
        v3_priv_key=v3_priv_key,
        v3_priv_protocol=v3_priv_protocol,
    )
    if not legacy_success:
        return False, [], legacy_error
    legacy_route_data = legacy_display or legacy_data
    routes = build_routes_legacy(legacy_route_data, legacy_oids)
    return True, routes, None


def pick_default_gateway(routes: list[RouteInfo]) -> str | None:
    """Return the next hop for the default route, if present."""
    for route in routes:
        if not route.destination:
            continue
        if route.destination == "0.0.0.0":
            if route.mask in (None, "0.0.0.0") or route.prefix_length == 0:
                if route.next_hop and route.next_hop != "0.0.0.0":
                    return route.next_hop
    return None
