from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass
from datetime import datetime, timedelta
import ipaddress
import time

from yaar.health_checks import ping_host
from yaar.models import Device, IpamAddress, IpamAddressHistory, IpamNetwork

STATUS_IN_USE = "in_use"
STATUS_RELEASED = "released"
STATUS_FREE = "free"
STATUS_WARNING = "warning"
IPAM_STATUSES = {STATUS_IN_USE, STATUS_RELEASED, STATUS_FREE, STATUS_WARNING}
DEFAULT_VRF_KEY = "__default__"
MAX_PREFIX_EXPANSION = 20


class IpamValidationError(ValueError):
    pass


@dataclass(frozen=True)
class PingResult:
    ip_address: str
    reachable: bool
    latency_ms: float | None
    attempts: int = 1
    successful_attempts: int = 0


def normalize_vrf(vrf: str | None) -> tuple[str | None, str]:
    normalized = (vrf or "").strip()
    if not normalized:
        return None, DEFAULT_VRF_KEY
    return normalized, normalized.lower()


def parse_network_input(network_address: str, subnet_mask: str) -> ipaddress.IPv4Network:
    cidr = f"{(network_address or '').strip()}/{(subnet_mask or '').strip()}"
    try:
        parsed = ipaddress.ip_network(cidr, strict=False)
    except ValueError as exc:
        raise IpamValidationError(f"Invalid network or subnet: {exc}") from exc
    if parsed.version != 4:
        raise IpamValidationError("Only IPv4 networks are supported.")
    network = ipaddress.IPv4Network(str(parsed))
    if network.prefixlen < MAX_PREFIX_EXPANSION:
        raise IpamValidationError(
            f"Networks larger than /{MAX_PREFIX_EXPANSION} are not allowed."
        )
    return network


def _network_sort_key(network: IpamNetwork) -> tuple[int, int]:
    parsed = ipaddress.ip_network(network.cidr, strict=False)
    return int(parsed.network_address), parsed.prefixlen


def _status_label(row: IpamAddress | None) -> str:
    if row is None:
        return "Unallocated"
    if row.is_dhcp:
        return "Dynamic"
    if row.status == STATUS_IN_USE:
        return "In Use"
    if row.status == STATUS_RELEASED:
        return "Released"
    if row.status == STATUS_WARNING:
        return "Warning"
    if row.status == STATUS_FREE:
        return "Free"
    return "Unknown"


def _status_color(row: IpamAddress | None) -> str:
    if row is not None and row.is_default_gateway:
        return "gateway"
    if row is not None and row.is_dhcp:
        return "dhcp"
    if row is not None and row.status in {STATUS_IN_USE, STATUS_RELEASED}:
        return "reserved"
    if row is not None and row.status == STATUS_WARNING:
        return "warning"
    return "free"


def _record_ip_history(
    *,
    network_id: int,
    ip_address: str,
    event_type: str,
    old_status: str | None,
    new_status: str | None,
    hostname: str | None,
    comments: str | None,
    is_default_gateway: bool,
    is_dhcp: bool,
    changed_by_user_id: int | None = None,
    message: str | None = None,
    last_ping_checked_at: datetime | None = None,
    last_ping_response_at: datetime | None = None,
    last_ping_latency_ms: float | None = None,
    last_ping_error: str | None = None,
    created_at: datetime | None = None,
) -> None:
    from yaar.extensions import db

    history = IpamAddressHistory(
        network_id=network_id,
        ip_address=ip_address,
        event_type=event_type,
        old_status=old_status,
        new_status=new_status,
        hostname=(hostname or "").strip() or None,
        comments=(comments or "").strip() or None,
        is_default_gateway=bool(is_default_gateway),
        is_dhcp=bool(is_dhcp),
        changed_by_user_id=changed_by_user_id,
        message=(message or "").strip() or None,
        last_ping_checked_at=last_ping_checked_at,
        last_ping_response_at=last_ping_response_at,
        last_ping_latency_ms=last_ping_latency_ms,
        last_ping_error=(last_ping_error or "").strip() or None,
        created_at=created_at or datetime.utcnow(),
    )
    db.session.add(history)


def _row_state(row: IpamAddress | None) -> dict[str, object] | None:
    if row is None:
        return None
    return {
        "status": row.status,
        "hostname": row.hostname,
        "comments": row.comments,
        "is_default_gateway": bool(row.is_default_gateway),
        "is_dhcp": bool(row.is_dhcp),
        "auto_enroll_ping": bool(row.auto_enroll_ping),
    }


def _event_type_for_status(
    old_status: str | None,
    new_status: str | None,
    *,
    is_dhcp: bool = False,
) -> str:
    if new_status is None:
        return "cleared"
    if is_dhcp and new_status == STATUS_IN_USE:
        return "dhcp_reserved"
    if old_status == new_status:
        return "updated"
    if new_status == STATUS_IN_USE:
        return "allocated"
    if new_status == STATUS_RELEASED:
        return "released"
    if new_status == STATUS_WARNING:
        return "warning"
    if new_status == STATUS_FREE:
        return "freed"
    return "updated"


def _parse_ipv4(ip_address: str) -> ipaddress.IPv4Address:
    try:
        parsed = ipaddress.ip_address((ip_address or "").strip())
    except ValueError as exc:
        raise IpamValidationError("Invalid IPv4 address.") from exc
    if parsed.version != 4:
        raise IpamValidationError("Only IPv4 addresses are supported.")
    return ipaddress.IPv4Address(str(parsed))


def _validate_usable_host(
    network: ipaddress.IPv4Network, ip_address: ipaddress.IPv4Address
) -> None:
    if ip_address not in network:
        raise IpamValidationError("IP address is outside the selected network.")
    if ip_address == network.network_address or ip_address == network.broadcast_address:
        raise IpamValidationError("Network and broadcast addresses cannot be reserved.")


def _descendant_networks(
    network: IpamNetwork,
) -> list[tuple[IpamNetwork, ipaddress.IPv4Network]]:
    parent_network = ipaddress.ip_network(network.cidr, strict=False)
    descendants: list[tuple[IpamNetwork, ipaddress.IPv4Network]] = []
    for candidate in IpamNetwork.query.filter_by(vrf_key=network.vrf_key).all():
        if candidate.id == network.id:
            continue
        candidate_network = ipaddress.ip_network(candidate.cidr, strict=False)
        if candidate_network.subnet_of(parent_network):
            descendants.append((candidate, candidate_network))
    descendants.sort(
        key=lambda item: (
            -item[1].prefixlen,
            int(item[1].network_address),
            item[0].id,
        )
    )
    return descendants


def _covering_child_subnet(
    ip_address: ipaddress.IPv4Address,
    descendants: list[tuple[IpamNetwork, ipaddress.IPv4Network]],
) -> tuple[IpamNetwork, ipaddress.IPv4Network] | None:
    for child, child_network in descendants:
        if ip_address in child_network:
            return child, child_network
    return None


def _reserved_host_ips_by_children(
    network: IpamNetwork,
    descendants: list[tuple[IpamNetwork, ipaddress.IPv4Network]],
) -> set[str]:
    parent_hosts = [str(host) for host in ipaddress.ip_network(network.cidr, strict=False).hosts()]
    if not parent_hosts or not descendants:
        return set()
    reserved: set[str] = set()
    for host in parent_hosts:
        host_ip = ipaddress.IPv4Address(host)
        if _covering_child_subnet(host_ip, descendants):
            reserved.add(host)
    return reserved


def _find_parent_candidate(
    candidate: ipaddress.IPv4Network,
    vrf_key: str,
    exclude_network_id: int | None = None,
) -> IpamNetwork | None:
    networks = IpamNetwork.query.filter_by(vrf_key=vrf_key).all()
    parent: IpamNetwork | None = None
    parent_prefix = -1
    for existing in networks:
        if exclude_network_id and existing.id == exclude_network_id:
            continue
        existing_network = ipaddress.ip_network(existing.cidr, strict=False)
        if existing_network == candidate:
            continue
        if candidate.subnet_of(existing_network) and candidate.prefixlen > existing_network.prefixlen:
            if existing_network.prefixlen > parent_prefix:
                parent = existing
                parent_prefix = existing_network.prefixlen
    return parent


def _validate_overlaps(
    candidate: ipaddress.IPv4Network,
    vrf_key: str,
    exclude_network_id: int | None = None,
) -> None:
    existing_networks = IpamNetwork.query.filter_by(vrf_key=vrf_key).all()
    for existing in existing_networks:
        if exclude_network_id and existing.id == exclude_network_id:
            continue
        existing_network = ipaddress.ip_network(existing.cidr, strict=False)
        if existing_network == candidate:
            raise IpamValidationError("Network already exists in the selected VRF.")
        if not candidate.overlaps(existing_network):
            continue
        if candidate.subnet_of(existing_network) or existing_network.subnet_of(candidate):
            continue
        raise IpamValidationError(
            f"Network overlaps with {existing.cidr} in VRF {existing.vrf or 'default'}."
        )


def create_network(
    network_address: str,
    subnet_mask: str,
    vlan: int | None = None,
    description: str | None = None,
    vrf: str | None = None,
    site_id: int | None = None,
    parent_network_id: int | None = None,
) -> IpamNetwork:
    network = parse_network_input(network_address, subnet_mask)
    if vlan is not None and (vlan < 1 or vlan > 4094):
        raise IpamValidationError("VLAN must be between 1 and 4094.")
    normalized_vrf, vrf_key = normalize_vrf(vrf)
    _validate_overlaps(network, vrf_key)

    selected_parent: IpamNetwork | None = None
    if parent_network_id:
        selected_parent = IpamNetwork.query.get(parent_network_id)
        if not selected_parent:
            raise IpamValidationError("Selected parent network was not found.")
        if selected_parent.vrf_key != vrf_key:
            raise IpamValidationError("Parent network must belong to the same VRF.")
        parent_network = ipaddress.ip_network(selected_parent.cidr, strict=False)
        if not network.subnet_of(parent_network) or network.prefixlen <= parent_network.prefixlen:
            raise IpamValidationError(
                "Child subnet must be smaller than and contained by the parent network."
            )
    else:
        selected_parent = _find_parent_candidate(network, vrf_key)

    record = IpamNetwork(
        cidr=network.with_prefixlen,
        network_address=str(network.network_address),
        subnet_mask=str(network.netmask),
        prefix_length=network.prefixlen,
        vlan=vlan,
        description=(description or "").strip() or None,
        vrf=normalized_vrf,
        vrf_key=vrf_key,
        site_id=site_id,
        parent_network_id=selected_parent.id if selected_parent else None,
    )
    return record


def update_network_metadata(
    network: IpamNetwork,
    *,
    vlan: int | None,
    description: str | None,
    vrf: str | None,
    site_id: int | None,
) -> IpamNetwork:
    if vlan is not None and (vlan < 1 or vlan > 4094):
        raise IpamValidationError("VLAN must be between 1 and 4094.")

    normalized_vrf, vrf_key = normalize_vrf(vrf)
    if network.child_networks and vrf_key != network.vrf_key:
        raise IpamValidationError(
            "Cannot change VRF while child subnetworks exist. Move or delete child subnetworks first."
        )

    candidate = ipaddress.ip_network(network.cidr, strict=False)
    _validate_overlaps(candidate, vrf_key, exclude_network_id=network.id)

    current_parent = network.parent_network
    selected_parent: IpamNetwork | None = None
    if current_parent and current_parent.vrf_key == vrf_key:
        parent_network = ipaddress.ip_network(current_parent.cidr, strict=False)
        if candidate.subnet_of(parent_network) and candidate.prefixlen > parent_network.prefixlen:
            selected_parent = current_parent
    if selected_parent is None:
        selected_parent = _find_parent_candidate(
            candidate,
            vrf_key,
            exclude_network_id=network.id,
        )

    network.vlan = vlan
    network.description = (description or "").strip() or None
    network.vrf = normalized_vrf
    network.vrf_key = vrf_key
    network.site_id = site_id
    network.parent_network_id = selected_parent.id if selected_parent else None
    return network


def network_host_count(network: IpamNetwork) -> int:
    parsed = ipaddress.ip_network(network.cidr, strict=False)
    return sum(1 for _ in parsed.hosts())


def build_network_tree_payload(networks: list[IpamNetwork]) -> list[dict[str, object]]:
    if not networks:
        return []
    rows: dict[int, dict[str, object]] = {}
    for network in sorted(networks, key=_network_sort_key):
        rows[network.id] = {
            "id": network.id,
            "cidr": network.cidr,
            "network_address": network.network_address,
            "subnet_mask": network.subnet_mask,
            "prefix_length": network.prefix_length,
            "vlan": network.vlan,
            "description": network.description,
            "vrf": network.vrf,
            "site_id": network.site_id,
            "site_name": network.site.name if network.site else None,
            "parent_network_id": network.parent_network_id,
            "host_count": network_host_count(network),
            "children": [],
        }
    roots: list[dict[str, object]] = []
    for network in sorted(networks, key=_network_sort_key):
        node = rows[network.id]
        if network.parent_network_id and network.parent_network_id in rows:
            rows[network.parent_network_id]["children"].append(node)
        else:
            roots.append(node)
    return roots


def _network_usage_summary(network: IpamNetwork) -> dict[str, int]:
    host_count = network_host_count(network)
    descendants = _descendant_networks(network)
    child_reserved_hosts = _reserved_host_ips_by_children(network, descendants)
    rows = IpamAddress.query.filter_by(network_id=network.id).all()
    rows_outside_child = [row for row in rows if row.ip_address not in child_reserved_hosts]
    non_free_outside_child = {
        row.ip_address for row in rows_outside_child if row.status != STATUS_FREE
    }
    occupied_hosts = non_free_outside_child | child_reserved_hosts
    in_use_count = sum(1 for row in rows_outside_child if row.status == STATUS_IN_USE)
    in_use_count += len(child_reserved_hosts)
    released_count = sum(1 for row in rows_outside_child if row.status == STATUS_RELEASED)
    warning_count = sum(1 for row in rows_outside_child if row.status == STATUS_WARNING)
    free_count = max(0, host_count - len(occupied_hosts))
    return {
        "hosts": host_count,
        "in_use": in_use_count,
        "released": released_count,
        "warning": warning_count,
        "free": free_count,
    }


def network_row_payload(network: IpamNetwork) -> dict[str, object]:
    usage = _network_usage_summary(network)
    return {
        "id": network.id,
        "cidr": network.cidr,
        "network_address": network.network_address,
        "subnet_mask": network.subnet_mask,
        "prefix_length": network.prefix_length,
        "vlan": network.vlan,
        "description": network.description,
        "vrf": network.vrf,
        "site_id": network.site_id,
        "site_name": network.site.name if network.site else None,
        "parent_network_id": network.parent_network_id,
        "host_count": usage["hosts"],
        "in_use_count": usage["in_use"],
        "released_count": usage["released"],
        "warning_count": usage["warning"],
        "free_count": usage["free"],
    }


def _row_matches_query(ip_address: str, row: IpamAddress | None, query: str) -> bool:
    if not query:
        return True
    needle = query.lower()
    if needle in ip_address.lower():
        return True
    if row is None:
        return False
    values = [
        row.hostname or "",
        row.comments or "",
        _status_label(row),
        "gateway" if row.is_default_gateway else "",
        "dhcp" if row.is_dhcp else "",
    ]
    return needle in " ".join(values).lower()


def _row_matches_filter(row: IpamAddress | None, allocation_filter: str) -> bool:
    status = row.status if row is not None else STATUS_FREE
    if allocation_filter == "free":
        return status == STATUS_FREE
    if allocation_filter == "not_free":
        return status != STATUS_FREE
    return True


def _serialize_row(
    ip_address: str,
    row: IpamAddress | None,
    **overrides: object,
) -> dict[str, object]:
    payload: dict[str, object] = {
        "id": row.id if row is not None else None,
        "ip_address": ip_address,
        "status": row.status if row is not None else STATUS_FREE,
        "status_label": _status_label(row),
        "status_color": _status_color(row),
        "hostname": row.hostname if row is not None else None,
        "comments": row.comments if row is not None else None,
        "is_default_gateway": bool(row.is_default_gateway) if row is not None else False,
        "is_dhcp": bool(row.is_dhcp) if row is not None else False,
        "auto_enroll_ping": bool(row.auto_enroll_ping) if row is not None else False,
        "updated_at": row.updated_at.isoformat() if row and row.updated_at else None,
        "last_ping_checked_at": (
            row.last_ping_checked_at.isoformat()
            if row and row.last_ping_checked_at
            else None
        ),
        "last_ping_response_at": (
            row.last_ping_response_at.isoformat()
            if row and row.last_ping_response_at
            else None
        ),
        "last_ping_latency_ms": row.last_ping_latency_ms if row is not None else None,
        "last_ping_error": row.last_ping_error if row is not None else None,
        "warning_muted_at": (
            row.warning_muted_at.isoformat()
            if row and row.warning_muted_at
            else None
        ),
        "warning_muted_by_id": row.warning_muted_by_id if row is not None else None,
        "is_unallocated": row is None,
        "has_device": False,
        "device_id": None,
        "is_enrolled": False,
        "enrollment_state": "not_enrolled",
        "enrollment_label": "Not Enrolled",
        "enrollment_source": None,
        "enrollment_completed": False,
        "read_only": False,
        "managed_by_child": False,
        "child_network_id": None,
        "child_network_cidr": None,
        "child_network_description": None,
        "child_address_role": None,
    }
    payload.update(overrides)
    return payload


def network_ip_page(
    network: IpamNetwork,
    page: int = 1,
    page_size: int = 25,
    query: str = "",
    allocation_filter: str = "all",
    expanded_child_ids: set[int] | None = None,
) -> dict[str, object]:
    valid_sizes = {25, 50, 100, 255}
    if page_size not in valid_sizes:
        page_size = 25
    if page < 1:
        page = 1
    if allocation_filter not in {"all", "free", "not_free"}:
        allocation_filter = "all"
    network_obj = ipaddress.ip_network(network.cidr, strict=False)
    descendants = _descendant_networks(network)
    expanded_ids = {int(value) for value in (expanded_child_ids or set())}
    descendant_ids = [child.id for child, _ in descendants]
    stored_rows = IpamAddress.query.filter_by(network_id=network.id).all()
    by_ip = {row.ip_address: row for row in stored_rows}

    descendant_rows_by_network: dict[int, dict[str, IpamAddress]] = {}
    if descendant_ids:
        child_rows = IpamAddress.query.filter(
            IpamAddress.network_id.in_(descendant_ids)
        ).all()
        for row in child_rows:
            descendant_rows_by_network.setdefault(row.network_id, {})[row.ip_address] = row

    hidden_by_collapsed: set[str] = set()
    summary_rows: list[dict[str, object]] = []
    for child, child_network in descendants:
        if child.id in expanded_ids:
            continue
        host_count = sum(1 for _ in child_network.hosts())
        summary_rows.append(
            _serialize_row(
                str(child_network.network_address),
                None,
                status=STATUS_IN_USE,
                status_label="Subnetwork",
                status_color="child",
                comments=f"{child.cidr} | {host_count} hosts",
                is_unallocated=False,
                read_only=True,
                managed_by_child=True,
                child_network_id=child.id,
                child_network_cidr=child.cidr,
                child_network_description=child.description,
                child_address_role="summary",
                updated_at=child.updated_at.isoformat() if child.updated_at else None,
                _sort_ip=str(child_network.network_address),
            )
        )
        for ip_value in child_network:
            hidden_by_collapsed.add(str(ip_value))

    candidate_ips = {str(host) for host in network_obj.hosts()}
    for child, child_network in descendants:
        if child.id not in expanded_ids:
            continue
        candidate_ips.add(str(child_network.network_address))
        candidate_ips.add(str(child_network.broadcast_address))
    candidate_ips = {ip for ip in candidate_ips if ip not in hidden_by_collapsed}

    query_text = (query or "").strip().lower()
    combined: list[dict[str, object]] = list(summary_rows)
    for ip_text in sorted(candidate_ips, key=lambda value: int(ipaddress.IPv4Address(value))):
        parsed_ip = ipaddress.IPv4Address(ip_text)
        child_match = _covering_child_subnet(parsed_ip, descendants)
        if child_match:
            child, child_network = child_match
            if child.id not in expanded_ids:
                continue
            child_row = descendant_rows_by_network.get(child.id, {}).get(ip_text)
            if parsed_ip == child_network.network_address:
                role = "network"
                comment = "Subnet network address"
                hostname = None
            elif parsed_ip == child_network.broadcast_address:
                role = "broadcast"
                comment = "Broadcast address"
                hostname = None
            else:
                role = "host"
                hostname = (
                    (child_row.hostname or "").strip()
                    if child_row is not None and child_row.hostname
                    else None
                )
                comment = hostname
            updated_at = None
            if child_row is not None and child_row.updated_at:
                updated_at = child_row.updated_at.isoformat()
            elif child.updated_at:
                updated_at = child.updated_at.isoformat()
            serialized = _serialize_row(
                ip_text,
                child_row,
                status=STATUS_IN_USE,
                status_label="Allocated (Child Subnet)",
                status_color="child",
                hostname=hostname,
                comments=comment,
                is_unallocated=False,
                read_only=True,
                managed_by_child=True,
                child_network_id=child.id,
                child_network_cidr=child.cidr,
                child_network_description=child.description,
                child_address_role=role,
                updated_at=updated_at,
                _sort_ip=ip_text,
            )
        else:
            serialized = _serialize_row(ip_text, by_ip.get(ip_text), _sort_ip=ip_text)
        combined.append(serialized)

    combined.sort(
        key=lambda row: (
            int(ipaddress.IPv4Address(str(row.get("_sort_ip") or row.get("ip_address") or "0.0.0.0"))),
            0 if row.get("child_address_role") == "summary" else 1,
            str(row.get("child_network_cidr") or ""),
        )
    )

    candidate_row_ips = {
        str(entry.get("ip_address") or "").strip()
        for entry in combined
        if str(entry.get("ip_address") or "").strip()
    }
    enrollment_by_ip: dict[str, dict[str, object]] = {}
    if candidate_row_ips:
        devices = Device.query.filter(Device.ip_address.in_(list(candidate_row_ips))).all()
        for device in devices:
            source = device.normalized_enrollment_source
            completed = bool(device.enrollment_completed)
            is_enrolled = source != "ipam" or completed
            enrollment_by_ip[device.ip_address] = {
                "device_id": device.id,
                "is_enrolled": is_enrolled,
                "enrollment_state": "enrolled" if is_enrolled else "pending",
                "enrollment_label": "Enrolled" if is_enrolled else "Pending Enrollment",
                "enrollment_source": source,
                "enrollment_completed": completed,
            }
    for entry in combined:
        ip_text = str(entry.get("ip_address") or "").strip()
        device_state = enrollment_by_ip.get(ip_text)
        if not device_state:
            continue
        entry["has_device"] = True
        entry["device_id"] = device_state["device_id"]
        entry["is_enrolled"] = bool(device_state["is_enrolled"])
        entry["enrollment_state"] = str(device_state["enrollment_state"])
        entry["enrollment_label"] = str(device_state["enrollment_label"])
        entry["enrollment_source"] = str(device_state["enrollment_source"])
        entry["enrollment_completed"] = bool(device_state["enrollment_completed"])

    filtered: list[dict[str, object]] = []
    for serialized in combined:
        status = str(serialized.get("status") or STATUS_FREE)
        if allocation_filter == "free" and status != STATUS_FREE:
            continue
        if allocation_filter == "not_free" and status == STATUS_FREE:
            continue
        if query_text:
            tokens = [
                str(serialized.get("ip_address") or ""),
                str(serialized.get("status_label") or ""),
                str(serialized.get("hostname") or ""),
                str(serialized.get("comments") or ""),
                str(serialized.get("child_network_cidr") or ""),
                str(serialized.get("child_network_description") or ""),
                str(serialized.get("child_address_role") or ""),
            ]
            if serialized.get("is_default_gateway"):
                tokens.append("gateway")
            if serialized.get("is_dhcp"):
                tokens.append("dhcp")
            if serialized.get("auto_enroll_ping"):
                tokens.append("auto enroll")
            if serialized.get("is_enrolled"):
                tokens.append("enrolled")
            if serialized.get("enrollment_state") == "pending":
                tokens.append("pending enrollment")
            if serialized.get("managed_by_child"):
                tokens.append("child subnet")
            if query_text not in " ".join(tokens).lower():
                continue
        serialized.pop("_sort_ip", None)
        filtered.append(serialized)
    total = len(filtered)
    page_count = max(1, (total + page_size - 1) // page_size)
    page = min(page, page_count)
    start = (page - 1) * page_size
    end = start + page_size
    return {
        "rows": filtered[start:end],
        "total": total,
        "page": page,
        "page_size": page_size,
        "page_count": page_count,
        "query": query,
        "allocation_filter": allocation_filter,
    }


def ensure_single_default_gateway(network_id: int, current_row_id: int | None) -> None:
    if current_row_id is None:
        IpamAddress.query.filter_by(network_id=network_id, is_default_gateway=True).update(
            {"is_default_gateway": False}
        )
        return
    IpamAddress.query.filter(
        IpamAddress.network_id == network_id,
        IpamAddress.is_default_gateway.is_(True),
        IpamAddress.id != current_row_id,
    ).update({"is_default_gateway": False}, synchronize_session=False)


def upsert_ip_row(
    network: IpamNetwork,
    ip_address: str,
    *,
    status: str,
    hostname: str | None,
    comments: str | None,
    is_default_gateway: bool,
    is_dhcp: bool,
    auto_enroll_ping: bool | None = None,
    changed_by_user_id: int | None = None,
) -> IpamAddress:
    if status not in IPAM_STATUSES:
        raise IpamValidationError("Invalid IP address status.")
    network_obj = ipaddress.ip_network(network.cidr, strict=False)
    parsed_ip = _parse_ipv4(ip_address)
    _validate_usable_host(network_obj, parsed_ip)
    child_match = _covering_child_subnet(parsed_ip, _descendant_networks(network))
    if child_match:
        child, _ = child_match
        raise IpamValidationError(
            f"IP address is allocated to child subnet {child.cidr}. Update that subnet instead."
        )
    row = IpamAddress.query.filter_by(
        network_id=network.id,
        ip_address=str(parsed_ip),
    ).first()
    previous_state = _row_state(row)
    if row is None:
        row = IpamAddress(network_id=network.id, ip_address=str(parsed_ip))
    if is_default_gateway:
        status = STATUS_IN_USE
    row.status = status
    row.hostname = (hostname or "").strip() or None
    row.comments = (comments or "").strip() or None
    row.is_default_gateway = bool(is_default_gateway)
    row.is_dhcp = bool(is_dhcp)
    if auto_enroll_ping is None:
        row.auto_enroll_ping = bool(row.auto_enroll_ping)
    else:
        row.auto_enroll_ping = bool(auto_enroll_ping)
    if row.is_dhcp:
        row.auto_enroll_ping = False
    row.updated_at = datetime.utcnow()
    if row.is_default_gateway:
        ensure_single_default_gateway(network.id, row.id)
    current_state = _row_state(row)
    if previous_state != current_state and current_state is not None:
        old_status = (
            str(previous_state.get("status"))
            if previous_state and previous_state.get("status")
            else None
        )
        new_status = str(current_state.get("status"))
        event_type = _event_type_for_status(
            old_status,
            new_status,
            is_dhcp=bool(current_state.get("is_dhcp")),
        )
        _record_ip_history(
            network_id=network.id,
            ip_address=row.ip_address,
            event_type=event_type,
            old_status=old_status,
            new_status=new_status,
            hostname=str(current_state.get("hostname") or "") or None,
            comments=str(current_state.get("comments") or "") or None,
            is_default_gateway=bool(current_state.get("is_default_gateway")),
            is_dhcp=bool(current_state.get("is_dhcp")),
            changed_by_user_id=changed_by_user_id,
            message="Updated by user action.",
        )
    return row


def delete_ip_row(
    network: IpamNetwork,
    ip_address: str,
    *,
    changed_by_user_id: int | None = None,
) -> bool:
    parsed_ip = _parse_ipv4(ip_address)
    child_match = _covering_child_subnet(parsed_ip, _descendant_networks(network))
    if child_match:
        child, _ = child_match
        raise IpamValidationError(
            f"IP address is allocated to child subnet {child.cidr}. Delete it from that subnet instead."
        )
    row = IpamAddress.query.filter_by(
        network_id=network.id,
        ip_address=str(parsed_ip),
    ).first()
    if not row:
        return False
    from yaar.extensions import db

    _record_ip_history(
        network_id=network.id,
        ip_address=row.ip_address,
        event_type="cleared",
        old_status=row.status,
        new_status=None,
        hostname=row.hostname,
        comments=row.comments,
        is_default_gateway=bool(row.is_default_gateway),
        is_dhcp=bool(row.is_dhcp),
        changed_by_user_id=changed_by_user_id,
        message="Address row removed.",
        last_ping_checked_at=row.last_ping_checked_at,
        last_ping_response_at=row.last_ping_response_at,
        last_ping_latency_ms=row.last_ping_latency_ms,
        last_ping_error=row.last_ping_error,
    )
    db.session.delete(row)
    return True


def bulk_update_ip_rows(
    network: IpamNetwork,
    ip_addresses: list[str],
    *,
    action: str,
    changed_by_user_id: int | None = None,
) -> dict[str, int]:
    normalized_action = (action or "").strip().lower()
    if normalized_action not in {"release", "clear"}:
        raise IpamValidationError("Invalid bulk action.")

    unique_ips: list[str] = []
    seen: set[str] = set()
    network_obj = ipaddress.ip_network(network.cidr, strict=False)
    descendants = _descendant_networks(network)
    for candidate in ip_addresses:
        parsed_ip = _parse_ipv4(str(candidate))
        _validate_usable_host(network_obj, parsed_ip)
        child_match = _covering_child_subnet(parsed_ip, descendants)
        if child_match:
            child, _ = child_match
            raise IpamValidationError(
                f"IP address {parsed_ip} belongs to child subnet {child.cidr} and cannot be changed from this network."
            )
        ip_text = str(parsed_ip)
        if ip_text in seen:
            continue
        seen.add(ip_text)
        unique_ips.append(ip_text)
    if not unique_ips:
        raise IpamValidationError("No valid IP addresses were selected.")

    rows = IpamAddress.query.filter_by(network_id=network.id).all()
    by_ip = {row.ip_address: row for row in rows}
    matched = 0
    changed = 0
    now = datetime.utcnow()
    from yaar.extensions import db

    if normalized_action == "release":
        for ip_text in unique_ips:
            row = by_ip.get(ip_text)
            if row is None:
                continue
            matched += 1
            should_update = (
                row.status != STATUS_RELEASED
                or row.is_default_gateway
                or row.is_dhcp
            )
            if not should_update:
                continue
            old_status = row.status
            row.status = STATUS_RELEASED
            row.is_default_gateway = False
            row.is_dhcp = False
            row.updated_at = now
            _record_ip_history(
                network_id=network.id,
                ip_address=row.ip_address,
                event_type="released",
                old_status=old_status,
                new_status=row.status,
                hostname=row.hostname,
                comments=row.comments,
                is_default_gateway=False,
                is_dhcp=False,
                changed_by_user_id=changed_by_user_id,
                message="Released by bulk action.",
                created_at=now,
            )
            changed += 1
    else:
        for ip_text in unique_ips:
            row = by_ip.get(ip_text)
            if row is None:
                continue
            matched += 1
            _record_ip_history(
                network_id=network.id,
                ip_address=row.ip_address,
                event_type="cleared",
                old_status=row.status,
                new_status=None,
                hostname=row.hostname,
                comments=row.comments,
                is_default_gateway=bool(row.is_default_gateway),
                is_dhcp=bool(row.is_dhcp),
                changed_by_user_id=changed_by_user_id,
                message="Cleared by bulk action.",
                last_ping_checked_at=row.last_ping_checked_at,
                last_ping_response_at=row.last_ping_response_at,
                last_ping_latency_ms=row.last_ping_latency_ms,
                last_ping_error=row.last_ping_error,
                created_at=now,
            )
            db.session.delete(row)
            changed += 1

    return {
        "selected": len(unique_ips),
        "matched": matched,
        "changed": changed,
    }


def quick_reserve(
    network: IpamNetwork,
    count: int,
    start_address: str | None,
    *,
    auto_enroll_ping: bool = False,
    changed_by_user_id: int | None = None,
) -> list[IpamAddress]:
    if count <= 0:
        raise IpamValidationError("Reserve count must be greater than zero.")
    network_obj = ipaddress.ip_network(network.cidr, strict=False)
    hosts = [str(host) for host in network_obj.hosts()]
    if not hosts:
        raise IpamValidationError("Network has no usable host addresses.")
    start_index = 0
    if start_address:
        parsed_start = _parse_ipv4(start_address)
        _validate_usable_host(network_obj, parsed_start)
        try:
            start_index = hosts.index(str(parsed_start))
        except ValueError as exc:
            raise IpamValidationError("Start address is not in usable host range.") from exc
    rows = IpamAddress.query.filter_by(network_id=network.id).all()
    by_ip = {row.ip_address: row for row in rows}
    descendants = _descendant_networks(network)
    selected_ips: list[str] = []
    for ip_text in hosts[start_index:]:
        if _covering_child_subnet(ipaddress.IPv4Address(ip_text), descendants):
            continue
        row = by_ip.get(ip_text)
        if row is not None and row.status != STATUS_FREE:
            continue
        selected_ips.append(ip_text)
        if len(selected_ips) >= count:
            break
    if len(selected_ips) < count:
        raise IpamValidationError(
            f"Only {len(selected_ips)} free addresses are available from the selected start."
        )
    reserved: list[IpamAddress] = []
    for ip_text in selected_ips:
        row = by_ip.get(ip_text)
        old_status = row.status if row is not None else None
        if row is None:
            row = IpamAddress(network_id=network.id, ip_address=ip_text)
        row.status = STATUS_IN_USE
        row.updated_at = datetime.utcnow()
        row.is_dhcp = False
        row.auto_enroll_ping = bool(auto_enroll_ping)
        _record_ip_history(
            network_id=network.id,
            ip_address=row.ip_address,
            event_type=_event_type_for_status(
                old_status,
                row.status,
                is_dhcp=False,
            ),
            old_status=old_status,
            new_status=row.status,
            hostname=row.hostname,
            comments=row.comments,
            is_default_gateway=bool(row.is_default_gateway),
            is_dhcp=False,
            changed_by_user_id=changed_by_user_id,
            message="Reserved by quick reserve.",
            created_at=row.updated_at,
        )
        reserved.append(row)
    return reserved


def reserve_dhcp_range(
    network: IpamNetwork,
    start_address: str,
    end_address: str,
    comments: str | None = None,
    *,
    changed_by_user_id: int | None = None,
) -> list[IpamAddress]:
    network_obj = ipaddress.ip_network(network.cidr, strict=False)
    start = _parse_ipv4(start_address)
    end = _parse_ipv4(end_address)
    _validate_usable_host(network_obj, start)
    _validate_usable_host(network_obj, end)
    if int(end) < int(start):
        raise IpamValidationError("DHCP range end must be greater than or equal to start.")
    rows = IpamAddress.query.filter_by(network_id=network.id).all()
    by_ip = {row.ip_address: row for row in rows}
    descendants = _descendant_networks(network)
    updated: list[IpamAddress] = []
    for current in range(int(start), int(end) + 1):
        current_ip = ipaddress.IPv4Address(current)
        ip_text = str(current_ip)
        if current_ip == network_obj.network_address:
            continue
        if current_ip == network_obj.broadcast_address:
            continue
        child_match = _covering_child_subnet(current_ip, descendants)
        if child_match:
            child, _ = child_match
            raise IpamValidationError(
                f"Address {ip_text} belongs to child subnet {child.cidr}. Adjust the DHCP range."
            )
        row = by_ip.get(ip_text)
        if row is None:
            row = IpamAddress(network_id=network.id, ip_address=ip_text)
        previous_state = _row_state(row)
        if row.is_default_gateway:
            continue
        row.status = STATUS_IN_USE
        row.is_dhcp = True
        row.auto_enroll_ping = False
        row.hostname = None
        row.comments = (comments or "").strip() or row.comments
        row.updated_at = datetime.utcnow()
        current_state = _row_state(row)
        if previous_state != current_state and current_state is not None:
            old_status = (
                str(previous_state.get("status"))
                if previous_state and previous_state.get("status")
                else None
            )
            _record_ip_history(
                network_id=network.id,
                ip_address=row.ip_address,
                event_type="dhcp_reserved",
                old_status=old_status,
                new_status=row.status,
                hostname=row.hostname,
                comments=row.comments,
                is_default_gateway=bool(row.is_default_gateway),
                is_dhcp=True,
                changed_by_user_id=changed_by_user_id,
                message="Reserved in DHCP range.",
                created_at=row.updated_at,
            )
        updated.append(row)
    return updated


def _ping_host_wrapper(
    ip_address: str,
    timeout_seconds: float,
    ping_attempts: int,
    success_threshold: int,
    retry_delay_seconds: float,
) -> PingResult:
    attempts = max(1, int(ping_attempts))
    threshold = max(1, min(int(success_threshold), attempts))
    successes = 0
    best_latency: float | None = None

    for attempt in range(attempts):
        reachable, latency = ping_host(ip_address, timeout=timeout_seconds)
        if reachable:
            successes += 1
            if isinstance(latency, (int, float)):
                latency_value = float(latency)
                best_latency = (
                    latency_value
                    if best_latency is None
                    else min(best_latency, latency_value)
                )
            if successes >= threshold:
                return PingResult(
                    ip_address=ip_address,
                    reachable=True,
                    latency_ms=best_latency,
                    attempts=attempts,
                    successful_attempts=successes,
                )
        if attempt < attempts - 1 and retry_delay_seconds > 0:
            time.sleep(retry_delay_seconds)

    return PingResult(
        ip_address=ip_address,
        reachable=False,
        latency_ms=best_latency,
        attempts=attempts,
        successful_attempts=successes,
    )


def scan_network_hosts(
    network: IpamNetwork | str,
    *,
    timeout_seconds: float = 2.0,
    max_workers: int = 64,
    ping_attempts: int = 2,
    success_threshold: int = 2,
    retry_delay_seconds: float = 0.35,
) -> list[PingResult]:
    cidr = network.cidr if isinstance(network, IpamNetwork) else str(network)
    network_obj = ipaddress.ip_network(cidr, strict=False)
    hosts = [str(host) for host in network_obj.hosts()]
    if not hosts:
        return []
    worker_count = max(1, min(max_workers, len(hosts)))
    attempts = max(1, int(ping_attempts))
    threshold = max(1, min(int(success_threshold), attempts))
    delay_seconds = max(0.0, float(retry_delay_seconds))
    results: list[PingResult] = []
    with ThreadPoolExecutor(max_workers=worker_count) as pool:
        futures = {
            pool.submit(
                _ping_host_wrapper,
                host,
                timeout_seconds,
                attempts,
                threshold,
                delay_seconds,
            ): host
            for host in hosts
        }
        for future in as_completed(futures):
            results.append(future.result())
    return results


def apply_scan_results(
    network: IpamNetwork,
    results: list[PingResult],
    *,
    now: datetime | None = None,
    changed_by_user_id: int | None = None,
) -> dict[str, int]:
    now = now or datetime.utcnow()
    from yaar.extensions import db

    release_cutoff = now - timedelta(days=7)
    descendants = _descendant_networks(network)
    rows = IpamAddress.query.filter_by(network_id=network.id).all()
    by_ip = {row.ip_address: row for row in rows}
    warnings = 0
    freed = 0
    new_warning_rows = 0
    touched = 0
    for result in results:
        parsed_ip = ipaddress.IPv4Address(result.ip_address)
        if _covering_child_subnet(parsed_ip, descendants):
            continue
        row = by_ip.get(result.ip_address)
        if row is None and not result.reachable:
            continue
        if row is None and result.reachable:
            row = IpamAddress(
                network_id=network.id,
                ip_address=result.ip_address,
                status=STATUS_WARNING,
                comments="Detected by ping scan while unallocated.",
                updated_at=now,
            )
            row.last_ping_checked_at = now
            row.last_ping_response_at = now
            row.last_ping_latency_ms = result.latency_ms
            row.last_ping_error = None
            db.session.add(row)
            by_ip[result.ip_address] = row
            _record_ip_history(
                network_id=network.id,
                ip_address=row.ip_address,
                event_type="warning",
                old_status=None,
                new_status=row.status,
                hostname=row.hostname,
                comments=row.comments,
                is_default_gateway=bool(row.is_default_gateway),
                is_dhcp=bool(row.is_dhcp),
                changed_by_user_id=changed_by_user_id,
                message="Ping responded on unallocated address.",
                last_ping_checked_at=row.last_ping_checked_at,
                last_ping_response_at=row.last_ping_response_at,
                last_ping_latency_ms=row.last_ping_latency_ms,
                last_ping_error=row.last_ping_error,
                created_at=now,
            )
            warnings += 1
            new_warning_rows += 1
            touched += 1
            continue
        if row is None:
            continue
        row.last_ping_checked_at = now
        touched += 1
        if result.reachable:
            row.last_ping_response_at = now
            row.last_ping_latency_ms = result.latency_ms
            row.last_ping_error = None
            if row.status in {STATUS_FREE, STATUS_RELEASED}:
                old_status = row.status
                row.status = STATUS_WARNING
                row.warning_muted_at = None
                row.warning_muted_by_id = None
                row.updated_at = now
                _record_ip_history(
                    network_id=network.id,
                    ip_address=row.ip_address,
                    event_type="warning",
                    old_status=old_status,
                    new_status=row.status,
                    hostname=row.hostname,
                    comments=row.comments,
                    is_default_gateway=bool(row.is_default_gateway),
                    is_dhcp=bool(row.is_dhcp),
                    changed_by_user_id=changed_by_user_id,
                    message="Ping responded while address was free/released.",
                    last_ping_checked_at=row.last_ping_checked_at,
                    last_ping_response_at=row.last_ping_response_at,
                    last_ping_latency_ms=row.last_ping_latency_ms,
                    last_ping_error=row.last_ping_error,
                    created_at=now,
                )
            if row.status == STATUS_WARNING:
                warnings += 1
            continue
        row.last_ping_latency_ms = None
        row.last_ping_error = "No response"
        if row.status == STATUS_RELEASED and (row.updated_at or now) <= release_cutoff:
            old_status = row.status
            row.status = STATUS_FREE
            row.updated_at = now
            _record_ip_history(
                network_id=network.id,
                ip_address=row.ip_address,
                event_type="freed",
                old_status=old_status,
                new_status=row.status,
                hostname=row.hostname,
                comments=row.comments,
                is_default_gateway=bool(row.is_default_gateway),
                is_dhcp=bool(row.is_dhcp),
                changed_by_user_id=changed_by_user_id,
                message="Released watch period elapsed with no ping response.",
                last_ping_checked_at=row.last_ping_checked_at,
                last_ping_response_at=row.last_ping_response_at,
                last_ping_latency_ms=row.last_ping_latency_ms,
                last_ping_error=row.last_ping_error,
                created_at=now,
            )
            freed += 1
        elif row.status == STATUS_WARNING and not row.is_default_gateway and not row.is_dhcp:
            old_status = row.status
            row.status = STATUS_FREE
            row.warning_muted_at = None
            row.warning_muted_by_id = None
            row.updated_at = now
            _record_ip_history(
                network_id=network.id,
                ip_address=row.ip_address,
                event_type="freed",
                old_status=old_status,
                new_status=row.status,
                hostname=row.hostname,
                comments=row.comments,
                is_default_gateway=bool(row.is_default_gateway),
                is_dhcp=bool(row.is_dhcp),
                changed_by_user_id=changed_by_user_id,
                message="Warning cleared after no ping response.",
                last_ping_checked_at=row.last_ping_checked_at,
                last_ping_response_at=row.last_ping_response_at,
                last_ping_latency_ms=row.last_ping_latency_ms,
                last_ping_error=row.last_ping_error,
                created_at=now,
            )
            freed += 1
    return {
        "warnings": warnings,
        "freed": freed,
        "new_warning_rows": new_warning_rows,
        "touched": touched,
    }


def find_best_network_for_ip(ip_address: str) -> IpamNetwork | None:
    parsed_ip = _parse_ipv4(ip_address)
    candidates: list[tuple[int, int, IpamNetwork]] = []
    for network in IpamNetwork.query.all():
        parsed_network = ipaddress.ip_network(network.cidr, strict=False)
        if parsed_ip in parsed_network:
            default_bias = 0 if network.vrf_key == DEFAULT_VRF_KEY else 1
            candidates.append((default_bias, -parsed_network.prefixlen, network))
    if not candidates:
        return None
    candidates.sort(key=lambda item: (item[0], item[1], item[2].id))
    return candidates[0][2]


def sync_device_ip_assignment(ip_address: str | None, hostname: str | None) -> None:
    if not ip_address:
        return
    try:
        parsed_ip = _parse_ipv4(ip_address)
    except IpamValidationError:
        return
    network = find_best_network_for_ip(str(parsed_ip))
    if not network:
        return
    row = IpamAddress.query.filter_by(
        network_id=network.id,
        ip_address=str(parsed_ip),
    ).first()
    previous_state = _row_state(row)
    if row is None:
        row = IpamAddress(network_id=network.id, ip_address=str(parsed_ip))
        from yaar.extensions import db

        db.session.add(row)
    row.status = STATUS_IN_USE
    row.hostname = (hostname or "").strip() or row.hostname
    row.updated_at = datetime.utcnow()
    current_state = _row_state(row)
    if previous_state != current_state and current_state is not None:
        old_status = (
            str(previous_state.get("status"))
            if previous_state and previous_state.get("status")
            else None
        )
        _record_ip_history(
            network_id=network.id,
            ip_address=row.ip_address,
            event_type=_event_type_for_status(old_status, row.status, is_dhcp=bool(row.is_dhcp)),
            old_status=old_status,
            new_status=row.status,
            hostname=row.hostname,
            comments=row.comments,
            is_default_gateway=bool(row.is_default_gateway),
            is_dhcp=bool(row.is_dhcp),
            changed_by_user_id=None,
            message="Updated from device enrollment.",
            created_at=row.updated_at,
        )


def release_device_ip(ip_address: str | None) -> None:
    if not ip_address:
        return
    try:
        parsed_ip = _parse_ipv4(ip_address)
    except IpamValidationError:
        return
    row = IpamAddress.query.filter_by(ip_address=str(parsed_ip)).first()
    if not row:
        return
    if row.status == STATUS_IN_USE:
        old_status = row.status
        row.status = STATUS_RELEASED
        row.updated_at = datetime.utcnow()
        _record_ip_history(
            network_id=row.network_id,
            ip_address=row.ip_address,
            event_type="released",
            old_status=old_status,
            new_status=row.status,
            hostname=row.hostname,
            comments=row.comments,
            is_default_gateway=bool(row.is_default_gateway),
            is_dhcp=bool(row.is_dhcp),
            changed_by_user_id=None,
            message="Released from device lifecycle.",
            created_at=row.updated_at,
        )
