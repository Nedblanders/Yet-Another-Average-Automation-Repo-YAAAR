from __future__ import annotations

from datetime import datetime
import io
import ipaddress
import csv
import re

from flask import (
    Response,
    current_app,
    jsonify,
    render_template,
    request,
)
from flask.typing import ResponseReturnValue
from flask_login import current_user
from sqlalchemy.exc import IntegrityError, OperationalError

from yaar.access_control import require_admin
from yaar.device_types import DEVICE_TYPE_OTHER
from yaar.extensions import db
from yaar.ipam_service import (
    bulk_update_ip_rows,
    IpamValidationError,
    apply_scan_results,
    build_network_tree_payload,
    create_network,
    delete_ip_row,
    ensure_single_default_gateway,
    network_ip_page,
    network_row_payload,
    quick_reserve,
    reserve_dhcp_range,
    scan_network_hosts,
    update_network_metadata,
    upsert_ip_row,
)
from yaar.models import (
    Device,
    IpamAddress,
    IpamAddressHistory,
    IpamCollection,
    IpamNetwork,
    PollerState,
    Site,
    User,
)
from yaar.routes import bp
from yaar.snmp_scraper import enqueue_poll_job


def _require_admin_json() -> ResponseReturnValue | None:
    """Return an admin-required denial response for JSON API requests."""
    return require_admin(response_mode="json")


def _to_int(value: object, default: int | None = None) -> int | None:
    try:
        return int(value)  # type: ignore[arg-type]
    except (TypeError, ValueError):
        return default


def _to_bool(value: object) -> bool:
    if isinstance(value, bool):
        return value
    if isinstance(value, str):
        return value.strip().lower() in {"1", "true", "yes", "on"}
    if isinstance(value, (int, float)):
        return bool(value)
    return False


def _status_display(status: str | None) -> str | None:
    if status == "in_use":
        return "In Use"
    if status == "released":
        return "Released"
    if status == "free":
        return "Free"
    if status == "warning":
        return "Warning"
    return None


def _history_event_label(event_type: str | None) -> str:
    key = (event_type or "").strip().lower()
    mapping = {
        "allocated": "Allocated",
        "released": "Released",
        "freed": "Freed",
        "warning": "Warning",
        "updated": "Updated",
        "cleared": "Cleared",
        "dhcp_reserved": "DHCP Reserved",
    }
    return mapping.get(key, "Updated")


_HOSTNAME_SANITIZE_RE = re.compile(r"[^A-Za-z0-9._-]+")


def _sanitize_hostname(value: str | None) -> str | None:
    text = (value or "").strip()
    if not text:
        return None
    text = _HOSTNAME_SANITIZE_RE.sub("-", text).strip("-.")
    if not text:
        return None
    return text[:64]


def _normalize_ipv4_text(value: str | None) -> str | None:
    text = (value or "").strip()
    if not text:
        return None
    try:
        parsed = ipaddress.ip_address(text)
    except ValueError:
        return None
    if parsed.version != 4:
        return None
    return str(parsed)


def _hostname_exists(hostname: str) -> bool:
    return Device.query.filter(Device.hostname == hostname).first() is not None


def _build_ipam_hostname(preferred: str | None, ip_address: str) -> str:
    preferred_name = _sanitize_hostname(preferred)
    ip_name = _sanitize_hostname(f"ip-{ip_address.replace('.', '-')}")
    fallback_name = _sanitize_hostname(f"ipam-{ip_address.replace('.', '-')}")
    candidates = [preferred_name, ip_name, fallback_name]
    for candidate in candidates:
        if not candidate:
            continue
        if not _hostname_exists(candidate):
            return candidate
        base = candidate[:59]
        for suffix in range(2, 1000):
            numbered = f"{base}-{suffix}"[:64]
            if not _hostname_exists(numbered):
                return numbered
    fallback_base = "ipam-auto"
    for suffix in range(2, 1000):
        numbered = f"{fallback_base}-{suffix}"[:64]
        if not _hostname_exists(numbered):
            return numbered
    return f"{fallback_base}-{datetime.utcnow().strftime('%H%M%S%f')}"[:64]


def _build_existing_device_ipv4_index() -> dict[str, int]:
    index: dict[str, int] = {}
    devices = Device.query.with_entities(Device.id, Device.ip_address).all()
    for device_id, ip_address in devices:
        normalized_ip = _normalize_ipv4_text(ip_address)
        if not normalized_ip:
            continue
        index[normalized_ip] = int(device_id)
    return index


def _auto_enroll_ipam_rows(
    network: IpamNetwork,
    rows: list[IpamAddress],
) -> tuple[list[int], int]:
    created_device_ids: list[int] = []
    existing_count = 0
    if not rows:
        return created_device_ids, existing_count
    existing_ipv4_index = _build_existing_device_ipv4_index()
    now = datetime.utcnow()
    for row in rows:
        if row is None:
            continue
        if row.status != "in_use":
            continue
        if not bool(row.auto_enroll_ping):
            continue
        if bool(row.is_dhcp):
            continue
        normalized_ip = _normalize_ipv4_text(row.ip_address)
        if not normalized_ip:
            continue
        if normalized_ip in existing_ipv4_index:
            existing_count += 1
            continue
        hostname = _build_ipam_hostname(row.hostname, normalized_ip)
        device = Device(
            hostname=hostname,
            ip_address=normalized_ip,
            device_type=DEVICE_TYPE_OTHER,
            serial_number=None,
            firmware_version=None,
            management_vlan=None,
            managament_ip=normalized_ip,
            managagement_subnet=network.subnet_mask or None,
            management_default_gateway=None,
            model=None,
            manufacturer=None,
            status="Unknown",
            alive_check_method="ping",
            snmp_port=161,
            site_id=network.site_id,
            created_at=now,
            last_updated=now,
            enrollment_source="ipam",
            enrollment_completed=False,
        )
        db.session.add(device)
        db.session.flush()
        if device.id is not None:
            created_device_ids.append(int(device.id))
            existing_ipv4_index[normalized_ip] = int(device.id)
    return created_device_ids, existing_count


def _queue_ipam_ping_jobs(device_ids: list[int]) -> int:
    queued = 0
    app = current_app._get_current_object()
    for device_id in sorted(set(int(device_id) for device_id in device_ids if device_id)):
        try:
            if enqueue_poll_job(
                app,
                device_id,
                "ping",
                "ipam_auto_enroll_ping",
                scheduled_for=datetime.utcnow(),
                priority=90,
            ):
                queued += 1
        except Exception as exc:
            current_app.logger.warning(
                "Failed to queue IPAM auto-enroll ping for device %s: %s",
                device_id,
                exc,
            )
    return queued


def _all_network_rows(network: IpamNetwork) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    parent_network = ipaddress.ip_network(network.cidr, strict=False)
    expanded_child_ids = {
        candidate.id
        for candidate in IpamNetwork.query.filter_by(vrf_key=network.vrf_key).all()
        if candidate.id != network.id
        and ipaddress.ip_network(candidate.cidr, strict=False).subnet_of(parent_network)
    }
    page = 1
    while True:
        payload = network_ip_page(
            network,
            page=page,
            page_size=255,
            query="",
            allocation_filter="all",
            expanded_child_ids=expanded_child_ids,
        )
        rows.extend(payload["rows"])
        if page >= payload["page_count"]:
            break
        page += 1
    return rows


def _collection_payload(collection: IpamCollection) -> dict[str, object]:
    networks = sorted(
        collection.networks,
        key=lambda item: (ipaddress.ip_network(item.cidr, strict=False).network_address, item.prefix_length),
    )
    return {
        "id": collection.id,
        "name": collection.name,
        "description": collection.description,
        "network_count": len(networks),
        "networks": [network_row_payload(network) for network in networks],
    }


def _collections_payload() -> list[dict[str, object]]:
    collections = IpamCollection.query.order_by(IpamCollection.name_key.asc()).all()
    return [_collection_payload(collection) for collection in collections]


def _descendant_network_rows(parent: IpamNetwork) -> list[IpamNetwork]:
    parent_network = ipaddress.ip_network(parent.cidr, strict=False)
    descendants: list[tuple[IpamNetwork, ipaddress.IPv4Network]] = []
    for candidate in IpamNetwork.query.filter_by(vrf_key=parent.vrf_key).all():
        if candidate.id == parent.id:
            continue
        candidate_network = ipaddress.ip_network(candidate.cidr, strict=False)
        if (
            candidate_network.subnet_of(parent_network)
            and candidate_network.prefixlen > parent_network.prefixlen
        ):
            descendants.append((candidate, candidate_network))
    descendants.sort(
        key=lambda item: (
            int(item[1].network_address),
            item[1].prefixlen,
            item[0].id,
        )
    )
    return [item[0] for item in descendants]


@bp.route("/ipam", methods=["GET"])
def ipam_manager():
    networks = IpamNetwork.query.order_by(IpamNetwork.network_address.asc()).all()
    sites = Site.query.order_by(Site.name.asc()).all()
    collections_payload = _collections_payload()
    selected_network_id = _to_int(request.args.get("network"), None)
    if selected_network_id is None and networks:
        selected_network_id = networks[0].id
    return render_template(
        "ipam_manager.html",
        networks=[network_row_payload(network) for network in networks],
        network_tree=build_network_tree_payload(networks),
        collections=collections_payload,
        sites=[{"id": site.id, "name": site.name} for site in sites],
        selected_network_id=selected_network_id,
        can_manage=bool(current_user.is_authenticated and current_user.is_admin),
    )


@bp.route("/ipam/api/networks", methods=["GET"])
def ipam_networks():
    query = (request.args.get("q") or "").strip().lower()
    networks = IpamNetwork.query.order_by(IpamNetwork.network_address.asc()).all()
    payload = []
    for network in networks:
        row = network_row_payload(network)
        if query:
            haystack = " ".join(
                [
                    str(row.get("cidr") or ""),
                    str(row.get("vrf") or ""),
                    str(row.get("site_name") or ""),
                    str(row.get("description") or ""),
                    str(row.get("network_address") or ""),
                ]
            ).lower()
            if query not in haystack:
                continue
        payload.append(row)
    return jsonify(
        {
            "ok": True,
            "networks": payload,
            "tree": build_network_tree_payload(networks),
            "collections": _collections_payload(),
        }
    )


@bp.route("/ipam/api/networks", methods=["POST"])
def ipam_create_network():
    redirect_response = _require_admin_json()
    if redirect_response:
        return redirect_response
    payload = request.get_json(silent=True) or {}
    network_address = str(payload.get("network_address") or "").strip()
    subnet_mask = str(payload.get("subnet_mask") or "").strip()
    vlan = _to_int(payload.get("vlan"), None)
    description = str(payload.get("description") or "").strip() or None
    vrf = str(payload.get("vrf") or "").strip() or None
    site_id = _to_int(payload.get("site_id"), None)
    parent_network_id = _to_int(payload.get("parent_network_id"), None)
    if site_id and not Site.query.get(site_id):
        return jsonify({"ok": False, "error": "Selected site was not found."}), 400
    try:
        network = create_network(
            network_address=network_address,
            subnet_mask=subnet_mask,
            vlan=vlan,
            description=description,
            vrf=vrf,
            site_id=site_id,
            parent_network_id=parent_network_id,
        )
        db.session.add(network)
        db.session.commit()
    except IpamValidationError as exc:
        db.session.rollback()
        return jsonify({"ok": False, "error": str(exc)}), 400
    except IntegrityError:
        db.session.rollback()
        return jsonify(
            {
                "ok": False,
                "error": "Network already exists in the selected VRF.",
            }
        ), 400
    except OperationalError:
        db.session.rollback()
        return jsonify(
            {"ok": False, "error": "Database is busy. Please retry shortly."}
        ), 503
    return jsonify({"ok": True, "network": network_row_payload(network)})


@bp.route("/ipam/api/collections", methods=["POST"])
def ipam_create_collection():
    redirect_response = _require_admin_json()
    if redirect_response:
        return redirect_response
    payload = request.get_json(silent=True) or {}
    name = str(payload.get("name") or "").strip()
    description = str(payload.get("description") or "").strip() or None
    if not name:
        return jsonify({"ok": False, "error": "Collection name is required."}), 400
    name_key = name.lower()
    existing = IpamCollection.query.filter_by(name_key=name_key).first()
    if existing:
        return jsonify({"ok": False, "error": "Collection name already exists."}), 400
    collection = IpamCollection(
        name=name,
        name_key=name_key,
        description=description,
    )
    db.session.add(collection)
    try:
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        return jsonify({"ok": False, "error": "Collection name already exists."}), 400
    except OperationalError:
        db.session.rollback()
        return jsonify(
            {"ok": False, "error": "Database is busy. Please retry shortly."}
        ), 503
    return jsonify({"ok": True, "collection": _collection_payload(collection)})


@bp.route("/ipam/api/collections/<int:collection_id>/networks", methods=["POST"])
def ipam_add_collection_network(collection_id: int):
    redirect_response = _require_admin_json()
    if redirect_response:
        return redirect_response
    collection = IpamCollection.query.get_or_404(collection_id)
    payload = request.get_json(silent=True) or {}
    network_id = _to_int(payload.get("network_id"), None)
    if not network_id:
        return jsonify({"ok": False, "error": "Network ID is required."}), 400
    network = IpamNetwork.query.get(network_id)
    if not network:
        return jsonify({"ok": False, "error": "Network not found."}), 404
    candidates = [network, *_descendant_network_rows(network)]
    existing_ids = {item.id for item in collection.networks}
    added_count = 0
    for candidate in candidates:
        if candidate.id in existing_ids:
            continue
        collection.networks.append(candidate)
        existing_ids.add(candidate.id)
        added_count += 1
    try:
        db.session.commit()
    except OperationalError:
        db.session.rollback()
        return jsonify(
            {"ok": False, "error": "Database is busy. Please retry shortly."}
        ), 503
    return jsonify(
        {
            "ok": True,
            "collection": _collection_payload(collection),
            "added_count": added_count,
        }
    )


@bp.route("/ipam/api/collections/<int:collection_id>", methods=["PATCH"])
def ipam_update_collection(collection_id: int):
    redirect_response = _require_admin_json()
    if redirect_response:
        return redirect_response
    collection = IpamCollection.query.get_or_404(collection_id)
    payload = request.get_json(silent=True) or {}

    name = str(payload.get("name") or collection.name).strip()
    if not name:
        return jsonify({"ok": False, "error": "Collection name is required."}), 400
    name_key = name.lower()
    existing = IpamCollection.query.filter(
        IpamCollection.name_key == name_key,
        IpamCollection.id != collection.id,
    ).first()
    if existing:
        return jsonify({"ok": False, "error": "Collection name already exists."}), 400

    collection.name = name
    collection.name_key = name_key
    if "description" in payload:
        collection.description = str(payload.get("description") or "").strip() or None

    try:
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        return jsonify({"ok": False, "error": "Collection name already exists."}), 400
    except OperationalError:
        db.session.rollback()
        return jsonify(
            {"ok": False, "error": "Database is busy. Please retry shortly."}
        ), 503
    return jsonify({"ok": True, "collection": _collection_payload(collection)})


@bp.route(
    "/ipam/api/collections/<int:collection_id>/networks/<int:network_id>",
    methods=["DELETE"],
)
def ipam_remove_collection_network(collection_id: int, network_id: int):
    redirect_response = _require_admin_json()
    if redirect_response:
        return redirect_response
    collection = IpamCollection.query.get_or_404(collection_id)
    network = IpamNetwork.query.get_or_404(network_id)
    if network in collection.networks:
        collection.networks.remove(network)
    try:
        db.session.commit()
    except OperationalError:
        db.session.rollback()
        return jsonify(
            {"ok": False, "error": "Database is busy. Please retry shortly."}
        ), 503
    return jsonify({"ok": True, "collection": _collection_payload(collection)})


@bp.route("/ipam/api/networks/<int:network_id>", methods=["DELETE"])
def ipam_delete_network(network_id: int):
    redirect_response = _require_admin_json()
    if redirect_response:
        return redirect_response
    network = IpamNetwork.query.get_or_404(network_id)
    if network.child_networks:
        return jsonify(
            {
                "ok": False,
                "error": "Delete child subnetworks first.",
            }
        ), 400
    if network.collections:
        network.collections.clear()
    db.session.delete(network)
    try:
        db.session.commit()
    except OperationalError:
        db.session.rollback()
        return jsonify(
            {"ok": False, "error": "Database is busy. Please retry shortly."}
        ), 503
    return jsonify({"ok": True})


@bp.route("/ipam/api/networks/<int:network_id>", methods=["PATCH"])
def ipam_update_network(network_id: int):
    redirect_response = _require_admin_json()
    if redirect_response:
        return redirect_response
    network = IpamNetwork.query.get_or_404(network_id)
    payload = request.get_json(silent=True) or {}

    vlan = network.vlan
    if "vlan" in payload:
        raw_vlan = payload.get("vlan")
        if isinstance(raw_vlan, str):
            raw_vlan = raw_vlan.strip()
        if raw_vlan in (None, ""):
            vlan = None
        else:
            parsed_vlan = _to_int(raw_vlan, None)
            if parsed_vlan is None:
                return jsonify({"ok": False, "error": "VLAN must be a number."}), 400
            vlan = parsed_vlan

    description = network.description
    if "description" in payload:
        description = str(payload.get("description") or "").strip() or None

    vrf = network.vrf
    if "vrf" in payload:
        vrf = str(payload.get("vrf") or "").strip() or None

    site_id = network.site_id
    if "site_id" in payload:
        raw_site = payload.get("site_id")
        if isinstance(raw_site, str):
            raw_site = raw_site.strip()
        if raw_site in (None, ""):
            site_id = None
        else:
            parsed_site = _to_int(raw_site, None)
            if parsed_site is None:
                return jsonify({"ok": False, "error": "Site must be a number."}), 400
            if not Site.query.get(parsed_site):
                return jsonify({"ok": False, "error": "Selected site was not found."}), 400
            site_id = parsed_site

    try:
        update_network_metadata(
            network,
            vlan=vlan,
            description=description,
            vrf=vrf,
            site_id=site_id,
        )
        db.session.add(network)
        db.session.commit()
    except IpamValidationError as exc:
        db.session.rollback()
        return jsonify({"ok": False, "error": str(exc)}), 400
    except IntegrityError:
        db.session.rollback()
        return jsonify(
            {"ok": False, "error": "Network already exists in the selected VRF."}
        ), 400
    except OperationalError:
        db.session.rollback()
        return jsonify(
            {"ok": False, "error": "Database is busy. Please retry shortly."}
        ), 503
    return jsonify({"ok": True, "network": network_row_payload(network)})


@bp.route("/ipam/api/networks/<int:network_id>/addresses", methods=["GET"])
def ipam_network_addresses(network_id: int):
    network = IpamNetwork.query.get_or_404(network_id)
    page = _to_int(request.args.get("page"), 1) or 1
    page_size = _to_int(request.args.get("page_size"), 25) or 25
    query = (request.args.get("q") or "").strip()
    allocation_filter = (request.args.get("filter") or "all").strip().lower()
    expanded_children_raw = (request.args.get("expanded_children") or "").strip()
    expanded_child_ids: set[int] = set()
    if expanded_children_raw:
        for token in expanded_children_raw.split(","):
            parsed = _to_int(token.strip(), None)
            if parsed and parsed > 0:
                expanded_child_ids.add(parsed)
    payload = network_ip_page(
        network,
        page=page,
        page_size=page_size,
        query=query,
        allocation_filter=allocation_filter,
        expanded_child_ids=expanded_child_ids,
    )
    return jsonify(
        {
            "ok": True,
            "network": network_row_payload(network),
            **payload,
        }
    )


@bp.route("/ipam/api/networks/<int:network_id>/address/history", methods=["GET"])
def ipam_address_history(network_id: int):
    network = IpamNetwork.query.get_or_404(network_id)
    ip_value = str(request.args.get("ip_address") or "").strip()
    if not ip_value:
        return jsonify({"ok": False, "error": "ip_address is required."}), 400
    try:
        parsed_ip = ipaddress.ip_address(ip_value)
    except ValueError:
        return jsonify({"ok": False, "error": "Invalid IPv4 address."}), 400
    if parsed_ip.version != 4:
        return jsonify({"ok": False, "error": "Only IPv4 addresses are supported."}), 400
    network_obj = ipaddress.ip_network(network.cidr, strict=False)
    if parsed_ip not in network_obj:
        return jsonify({"ok": False, "error": "IP address is outside the selected network."}), 400
    ip_text = str(parsed_ip)
    history_rows = (
        IpamAddressHistory.query.filter_by(network_id=network.id, ip_address=ip_text)
        .order_by(IpamAddressHistory.created_at.desc(), IpamAddressHistory.id.desc())
        .limit(400)
        .all()
    )
    user_ids = {
        int(row.changed_by_user_id)
        for row in history_rows
        if row.changed_by_user_id is not None
    }
    users_by_id: dict[int, str] = {}
    if user_ids:
        user_rows = User.query.filter(User.id.in_(list(user_ids))).all()
        users_by_id = {
            int(user.id): (user.username or user.email or f"User {user.id}")
            for user in user_rows
        }
    current_row = IpamAddress.query.filter_by(network_id=network.id, ip_address=ip_text).first()
    history_payload: list[dict[str, object]] = []
    for row in history_rows:
        changed_by_user_id = int(row.changed_by_user_id) if row.changed_by_user_id is not None else None
        history_payload.append(
            {
                "id": row.id,
                "event_type": row.event_type,
                "event_label": _history_event_label(row.event_type),
                "old_status": row.old_status,
                "old_status_label": _status_display(row.old_status),
                "new_status": row.new_status,
                "new_status_label": _status_display(row.new_status),
                "hostname": row.hostname,
                "comments": row.comments,
                "is_default_gateway": bool(row.is_default_gateway),
                "is_dhcp": bool(row.is_dhcp),
                "message": row.message,
                "changed_by_user_id": changed_by_user_id,
                "changed_by_username": (
                    users_by_id.get(changed_by_user_id)
                    if changed_by_user_id is not None
                    else None
                ),
                "created_at": row.created_at.isoformat() if row.created_at else None,
                "last_ping_checked_at": (
                    row.last_ping_checked_at.isoformat()
                    if row.last_ping_checked_at
                    else None
                ),
                "last_ping_response_at": (
                    row.last_ping_response_at.isoformat()
                    if row.last_ping_response_at
                    else None
                ),
                "last_ping_latency_ms": row.last_ping_latency_ms,
                "last_ping_error": row.last_ping_error,
            }
        )
    return jsonify(
        {
            "ok": True,
            "ip_address": ip_text,
            "network_id": network.id,
            "network_cidr": network.cidr,
            "current_last_ping_checked_at": (
                current_row.last_ping_checked_at.isoformat()
                if current_row and current_row.last_ping_checked_at
                else None
            ),
            "current_last_ping_response_at": (
                current_row.last_ping_response_at.isoformat()
                if current_row and current_row.last_ping_response_at
                else None
            ),
            "history": history_payload,
        }
    )


@bp.route("/ipam/api/networks/<int:network_id>/quick_reserve", methods=["POST"])
def ipam_quick_reserve(network_id: int):
    redirect_response = _require_admin_json()
    if redirect_response:
        return redirect_response
    network = IpamNetwork.query.get_or_404(network_id)
    payload = request.get_json(silent=True) or {}
    count = _to_int(payload.get("count"), 0) or 0
    start_address = str(payload.get("start_address") or "").strip() or None
    auto_enroll_ping = _to_bool(payload.get("auto_enroll_ping"))
    created_device_ids: list[int] = []
    existing_enrolled_count = 0
    queued_count = 0
    try:
        rows = quick_reserve(
            network,
            count=count,
            start_address=start_address,
            auto_enroll_ping=auto_enroll_ping,
            changed_by_user_id=current_user.id if current_user.is_authenticated else None,
        )
        for row in rows:
            db.session.add(row)
        created_device_ids, existing_enrolled_count = _auto_enroll_ipam_rows(network, rows)
        db.session.commit()
        if created_device_ids:
            queued_count = _queue_ipam_ping_jobs(created_device_ids)
    except IpamValidationError as exc:
        db.session.rollback()
        return jsonify({"ok": False, "error": str(exc)}), 400
    except IntegrityError:
        db.session.rollback()
        return jsonify(
            {
                "ok": False,
                "error": "A device with one of the selected IP addresses already exists.",
            }
        ), 400
    except OperationalError:
        db.session.rollback()
        return jsonify(
            {"ok": False, "error": "Database is busy. Please retry shortly."}
        ), 503
    return jsonify(
        {
            "ok": True,
            "reserved_count": len(rows),
            "reserved": [row.ip_address for row in rows],
            "auto_enrolled_count": len(created_device_ids),
            "auto_enroll_existing": existing_enrolled_count,
            "auto_enroll_queued": queued_count,
        }
    )


@bp.route("/ipam/api/networks/<int:network_id>/dhcp_range", methods=["POST"])
def ipam_set_dhcp_range(network_id: int):
    redirect_response = _require_admin_json()
    if redirect_response:
        return redirect_response
    network = IpamNetwork.query.get_or_404(network_id)
    payload = request.get_json(silent=True) or {}
    start_address = str(payload.get("start_address") or "").strip()
    end_address = str(payload.get("end_address") or "").strip()
    comments = str(payload.get("comments") or "").strip() or None
    try:
        rows = reserve_dhcp_range(
            network,
            start_address=start_address,
            end_address=end_address,
            comments=comments,
            changed_by_user_id=current_user.id if current_user.is_authenticated else None,
        )
        for row in rows:
            db.session.add(row)
        db.session.commit()
    except IpamValidationError as exc:
        db.session.rollback()
        return jsonify({"ok": False, "error": str(exc)}), 400
    except OperationalError:
        db.session.rollback()
        return jsonify(
            {"ok": False, "error": "Database is busy. Please retry shortly."}
        ), 503
    return jsonify({"ok": True, "updated_count": len(rows)})


@bp.route("/ipam/api/networks/<int:network_id>/address", methods=["POST"])
def ipam_upsert_address(network_id: int):
    redirect_response = _require_admin_json()
    if redirect_response:
        return redirect_response
    network = IpamNetwork.query.get_or_404(network_id)
    payload = request.get_json(silent=True) or {}
    ip_address = str(payload.get("ip_address") or "").strip()
    status = str(payload.get("status") or "").strip().lower()
    hostname = str(payload.get("hostname") or "").strip() or None
    comments = str(payload.get("comments") or "").strip() or None
    is_default_gateway = _to_bool(payload.get("is_default_gateway"))
    is_dhcp = _to_bool(payload.get("is_dhcp"))
    auto_enroll_ping = None
    if "auto_enroll_ping" in payload:
        auto_enroll_ping = _to_bool(payload.get("auto_enroll_ping"))
    created_device_ids: list[int] = []
    existing_enrolled_count = 0
    queued_count = 0
    try:
        row = upsert_ip_row(
            network,
            ip_address=ip_address,
            status=status,
            hostname=hostname,
            comments=comments,
            is_default_gateway=is_default_gateway,
            is_dhcp=is_dhcp,
            auto_enroll_ping=auto_enroll_ping,
            changed_by_user_id=current_user.id if current_user.is_authenticated else None,
        )
        db.session.add(row)
        if row.is_default_gateway:
            db.session.flush()
            ensure_single_default_gateway(network.id, row.id)
        created_device_ids, existing_enrolled_count = _auto_enroll_ipam_rows(network, [row])
        db.session.commit()
        if created_device_ids:
            queued_count = _queue_ipam_ping_jobs(created_device_ids)
    except IpamValidationError as exc:
        db.session.rollback()
        return jsonify({"ok": False, "error": str(exc)}), 400
    except IntegrityError:
        db.session.rollback()
        return jsonify(
            {
                "ok": False,
                "error": "A device with this IP address already exists.",
            }
        ), 400
    except OperationalError:
        db.session.rollback()
        return jsonify(
            {"ok": False, "error": "Database is busy. Please retry shortly."}
        ), 503
    return jsonify(
        {
            "ok": True,
            "auto_enrolled_count": len(created_device_ids),
            "auto_enroll_existing": existing_enrolled_count,
            "auto_enroll_queued": queued_count,
        }
    )


@bp.route("/ipam/api/networks/<int:network_id>/address/delete", methods=["POST"])
def ipam_delete_address(network_id: int):
    redirect_response = _require_admin_json()
    if redirect_response:
        return redirect_response
    network = IpamNetwork.query.get_or_404(network_id)
    payload = request.get_json(silent=True) or {}
    ip_address = str(payload.get("ip_address") or "").strip()
    try:
        deleted = delete_ip_row(
            network,
            ip_address,
            changed_by_user_id=current_user.id if current_user.is_authenticated else None,
        )
        if deleted:
            db.session.commit()
        else:
            db.session.rollback()
    except IpamValidationError as exc:
        db.session.rollback()
        return jsonify({"ok": False, "error": str(exc)}), 400
    except OperationalError:
        db.session.rollback()
        return jsonify(
            {"ok": False, "error": "Database is busy. Please retry shortly."}
        ), 503
    return jsonify({"ok": True, "deleted": deleted})


@bp.route("/ipam/api/networks/<int:network_id>/addresses/bulk", methods=["POST"])
def ipam_bulk_update_addresses(network_id: int):
    redirect_response = _require_admin_json()
    if redirect_response:
        return redirect_response
    network = IpamNetwork.query.get_or_404(network_id)
    payload = request.get_json(silent=True) or {}
    action = str(payload.get("action") or "").strip().lower()
    raw_ips = payload.get("ip_addresses")
    if not isinstance(raw_ips, list):
        return jsonify({"ok": False, "error": "ip_addresses must be a list."}), 400
    ip_addresses = [str(item or "").strip() for item in raw_ips if str(item or "").strip()]
    try:
        summary = bulk_update_ip_rows(
            network,
            ip_addresses=ip_addresses,
            action=action,
            changed_by_user_id=current_user.id if current_user.is_authenticated else None,
        )
        db.session.commit()
    except IpamValidationError as exc:
        db.session.rollback()
        return jsonify({"ok": False, "error": str(exc)}), 400
    except OperationalError:
        db.session.rollback()
        return jsonify(
            {"ok": False, "error": "Database is busy. Please retry shortly."}
        ), 503
    return jsonify({"ok": True, **summary, "action": action})


@bp.route("/ipam/api/networks/<int:network_id>/scan", methods=["POST"])
def ipam_scan_network(network_id: int):
    redirect_response = _require_admin_json()
    if redirect_response:
        return redirect_response
    network = IpamNetwork.query.get_or_404(network_id)
    timeout_seconds = max(
        2.0,
        float(current_app.config.get("IPAM_PING_TIMEOUT_SECONDS", 2.0) or 2.0),
    )
    max_workers = max(
        1,
        int(current_app.config.get("IPAM_SCAN_MAX_WORKERS", 64) or 64),
    )
    ping_attempts = max(
        1,
        int(current_app.config.get("IPAM_PING_ATTEMPTS", 2) or 2),
    )
    success_threshold = max(
        1,
        int(
            current_app.config.get(
                "IPAM_PING_SUCCESS_THRESHOLD",
                ping_attempts,
            )
            or ping_attempts
        ),
    )
    retry_delay_seconds = max(
        0.0,
        float(current_app.config.get("IPAM_PING_RETRY_DELAY_SECONDS", 0.35) or 0.35),
    )
    results = scan_network_hosts(
        network,
        timeout_seconds=timeout_seconds,
        max_workers=max_workers,
        ping_attempts=ping_attempts,
        success_threshold=success_threshold,
        retry_delay_seconds=retry_delay_seconds,
    )
    summary = apply_scan_results(
        network,
        results,
        now=datetime.utcnow(),
        changed_by_user_id=current_user.id if current_user.is_authenticated else None,
    )
    state = PollerState.query.get(1)
    if not state:
        state = PollerState(id=1)
        db.session.add(state)
    state.last_ipam_scan_at = datetime.utcnow()
    state.updated_at = datetime.utcnow()
    try:
        db.session.commit()
    except OperationalError:
        db.session.rollback()
        return jsonify(
            {"ok": False, "error": "Database is busy. Please retry shortly."}
        ), 503
    return jsonify(
        {
            "ok": True,
            "hosts_scanned": len(results),
            **summary,
        }
    )


@bp.route("/ipam/api/search", methods=["GET"])
def ipam_search():
    query = (request.args.get("q") or "").strip()
    if not query:
        return jsonify({"ok": True, "network_ids": [], "ip_matches": []})
    network_ids: set[int] = set()
    ip_matches: list[dict[str, object]] = []
    networks = IpamNetwork.query.all()
    query_lower = query.lower()
    for network in networks:
        haystack = " ".join(
            [
                network.cidr or "",
                network.network_address or "",
                network.subnet_mask or "",
                network.description or "",
                network.vrf or "",
                network.site.name if network.site else "",
            ]
        ).lower()
        if query_lower in haystack:
            network_ids.add(network.id)
    try:
        parsed = ipaddress.ip_address(query)
    except ValueError:
        parsed = None
    if parsed and parsed.version == 4:
        ip_text = str(parsed)
        for network in networks:
            network_obj = ipaddress.ip_network(network.cidr, strict=False)
            if parsed in network_obj:
                network_ids.add(network.id)
                ip_matches.append(
                    {
                        "network_id": network.id,
                        "cidr": network.cidr,
                        "ip_address": ip_text,
                    }
                )
    rows = (
        db.session.query(IpamAddress, IpamNetwork)
        .join(IpamNetwork, IpamAddress.network_id == IpamNetwork.id)
        .filter(IpamAddress.ip_address.like(f"%{query}%"))
        .limit(200)
        .all()
    )
    for row, network in rows:
        network_ids.add(network.id)
        ip_matches.append(
            {
                "network_id": network.id,
                "cidr": network.cidr,
                "ip_address": row.ip_address,
                "status": row.status,
            }
        )
    return jsonify(
        {
            "ok": True,
            "network_ids": sorted(network_ids),
            "ip_matches": ip_matches,
        }
    )


@bp.route("/ipam/export/networks.csv", methods=["GET"])
def ipam_export_networks_csv():
    networks = IpamNetwork.query.order_by(IpamNetwork.network_address.asc()).all()
    stream = io.StringIO()
    writer = csv.writer(stream)
    writer.writerow(
        [
            "Network",
            "Network Address",
            "Subnet Mask",
            "Prefix Length",
            "VLAN",
            "VRF",
            "Site",
            "Description",
            "Parent Network",
        ]
    )
    for network in networks:
        parent = network.parent_network.cidr if network.parent_network else ""
        writer.writerow(
            [
                network.cidr,
                network.network_address,
                network.subnet_mask,
                network.prefix_length,
                network.vlan or "",
                network.vrf or "",
                network.site.name if network.site else "",
                network.description or "",
                parent,
            ]
        )
    filename = "ipam_networks.csv"
    return Response(
        stream.getvalue(),
        mimetype="text/csv",
        headers={"Content-Disposition": f"attachment; filename={filename}"},
    )


@bp.route("/ipam/export/network/<int:network_id>/addresses.csv", methods=["GET"])
def ipam_export_network_addresses_csv(network_id: int):
    network = IpamNetwork.query.get_or_404(network_id)
    rows = _all_network_rows(network)
    stream = io.StringIO()
    writer = csv.writer(stream)
    writer.writerow(
        [
            "Network",
            "IP Address",
            "Status",
            "Hostname",
            "Comments",
            "Is Default Gateway",
            "Is DHCP",
            "Auto Enroll Ping",
            "Updated At",
            "Last Ping Checked",
            "Last Ping Response",
            "Last Ping Latency (ms)",
            "Last Ping Error",
        ]
    )
    for row in rows:
        writer.writerow(
            [
                network.cidr,
                row.get("ip_address", ""),
                row.get("status_label", ""),
                row.get("hostname") or "",
                row.get("comments") or "",
                "Yes" if row.get("is_default_gateway") else "No",
                "Yes" if row.get("is_dhcp") else "No",
                "Yes" if row.get("auto_enroll_ping") else "No",
                row.get("updated_at") or "",
                row.get("last_ping_checked_at") or "",
                row.get("last_ping_response_at") or "",
                row.get("last_ping_latency_ms") or "",
                row.get("last_ping_error") or "",
            ]
        )
    safe_cidr = network.cidr.replace("/", "_")
    filename = f"ipam_{safe_cidr}_addresses.csv"
    return Response(
        stream.getvalue(),
        mimetype="text/csv",
        headers={"Content-Disposition": f"attachment; filename={filename}"},
    )
