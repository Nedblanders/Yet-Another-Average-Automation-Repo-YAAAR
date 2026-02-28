from __future__ import annotations

from flask import (
    flash,
    jsonify,
    redirect,
    render_template,
    request,
    url_for,
)

from yaar.extensions import db
from yaar.models import Device, Site, SiteElement
from yaar.routes import bp


ELEMENT_PARENT_TYPES = {
    "sublocation": None,
    "room": "sublocation",
    "rack": "room",
    "rack_unit": "rack",
}

_ELEMENT_NAME_PREFIXES = {
    "sublocation": "Building",
    "room": "Room",
    "rack": "Rack",
    "rack_unit": "RackUnit",
}


def _parse_int(value: str | None) -> int | None:
    if not value:
        return None
    try:
        return int(value)
    except ValueError:
        return None


def _collect_element_ids(element: SiteElement) -> list[int]:
    ids = [element.id]
    for child in element.children:
        ids.extend(_collect_element_ids(child))
    return ids


def _update_site_for_tree(element: SiteElement, site_id: int) -> None:
    element.site_id = site_id
    for child in element.children:
        _update_site_for_tree(child, site_id)


def _build_element_path(element: SiteElement) -> str:
    names = []
    cursor = element
    while cursor:
        names.append(cursor.name)
        cursor = cursor.parent
    return " / ".join(reversed(names))


def _generate_element_name(site_id: int, element_type: str) -> str:
    prefix = _ELEMENT_NAME_PREFIXES.get(element_type, "Element")
    existing = (
        SiteElement.query.filter_by(site_id=site_id, element_type=element_type)
        .with_entities(SiteElement.name)
        .all()
    )
    used = set()
    max_index = 0
    for (name,) in existing:
        used.add(name)
        if not name or not name.startswith(prefix):
            continue
        suffix = name[len(prefix):]
        if suffix.isdigit():
            max_index = max(max_index, int(suffix))
    candidate_index = max_index + 1
    candidate = f"{prefix}{candidate_index}"
    while candidate in used:
        candidate_index += 1
        candidate = f"{prefix}{candidate_index}"
    return candidate


def _build_site_views(
    sites: list[Site],
    elements: list[SiteElement],
    devices_by_element: dict[int, list[Device]],
    unassigned_by_site: dict[int, list[Device]],
) -> list[dict]:
    elements_by_site: dict[int, list[SiteElement]] = {}
    for element in elements:
        elements_by_site.setdefault(element.site_id, []).append(element)

    site_views: list[dict] = []
    for site in sites:
        site_elements = elements_by_site.get(site.id, [])
        children_by_parent: dict[int, list[SiteElement]] = {}
        for element in site_elements:
            if element.parent_id:
                children_by_parent.setdefault(element.parent_id, []).append(element)
        buildings_count = sum(
            1 for el in site_elements if el.element_type == "sublocation"
        )
        rooms_count = sum(1 for el in site_elements if el.element_type == "room")
        racks_count = sum(1 for el in site_elements if el.element_type == "rack")
        devices_count = len(unassigned_by_site.get(site.id, []))
        for element in site_elements:
            devices_count += len(devices_by_element.get(element.id, []))
        sublocations = [
            el for el in site_elements if el.element_type == "sublocation"
        ]
        unlinked_rooms = [
            el
            for el in site_elements
            if el.element_type == "room" and el.parent_id is None
        ]
        unlinked_racks = [
            el
            for el in site_elements
            if el.element_type == "rack" and el.parent_id is None
        ]
        unlinked_units = [
            el
            for el in site_elements
            if el.element_type == "rack_unit" and el.parent_id is None
        ]
        rooms_by_sublocation: dict[int, list[SiteElement]] = {}
        racks_by_room: dict[int, list[SiteElement]] = {}
        units_by_rack: dict[int, list[SiteElement]] = {}
        for element in site_elements:
            if element.element_type == "room" and element.parent_id:
                rooms_by_sublocation.setdefault(element.parent_id, []).append(element)
            elif element.element_type == "rack" and element.parent_id:
                racks_by_room.setdefault(element.parent_id, []).append(element)
            elif element.element_type == "rack_unit" and element.parent_id:
                units_by_rack.setdefault(element.parent_id, []).append(element)

        sublocations.sort(key=lambda el: el.name.lower())
        unlinked_rooms.sort(key=lambda el: el.name.lower())
        unlinked_racks.sort(key=lambda el: el.name.lower())
        unlinked_units.sort(key=lambda el: el.name.lower())
        for listing in rooms_by_sublocation.values():
            listing.sort(key=lambda el: el.name.lower())
        for listing in racks_by_room.values():
            listing.sort(key=lambda el: el.name.lower())
        for listing in units_by_rack.values():
            listing.sort(key=lambda el: el.name.lower())

        direct_device_counts = {
            element.id: len(devices_by_element.get(element.id, []))
            for element in site_elements
        }
        subtree_device_counts: dict[int, int] = {}

        def compute_subtree_devices(element_id: int) -> int:
            if element_id in subtree_device_counts:
                return subtree_device_counts[element_id]
            total = direct_device_counts.get(element_id, 0)
            for child in children_by_parent.get(element_id, []):
                total += compute_subtree_devices(child.id)
            subtree_device_counts[element_id] = total
            return total

        element_summaries: dict[int, dict[str, object]] = {}
        for element in site_elements:
            child_label = None
            child_icon = None
            child_count = None
            if element.element_type == "sublocation":
                child_label = "Rooms"
                child_icon = "bi-door-closed"
                child_count = len(rooms_by_sublocation.get(element.id, []))
            elif element.element_type == "room":
                child_label = "Racks"
                child_icon = "bi-server"
                child_count = len(racks_by_room.get(element.id, []))
            elif element.element_type == "rack":
                child_label = "Rack units"
                child_icon = "bi-hdd-stack"
                child_count = len(units_by_rack.get(element.id, []))

            element_summaries[element.id] = {
                "child_label": child_label,
                "child_icon": child_icon,
                "child_count": child_count,
                "device_count": compute_subtree_devices(element.id),
            }

        site_views.append(
            {
                "site": site,
                "summary_counts": {
                    "buildings": buildings_count,
                    "rooms": rooms_count,
                    "racks": racks_count,
                    "devices": devices_count,
                },
                "sublocations": sublocations,
                "element_summaries": element_summaries,
                "unlinked_rooms": unlinked_rooms,
                "unlinked_racks": unlinked_racks,
                "unlinked_units": unlinked_units,
                "rooms_by_sublocation": rooms_by_sublocation,
                "racks_by_room": racks_by_room,
                "units_by_rack": units_by_rack,
            }
        )
    return site_views


@bp.route("/site_manager", methods=["GET"])
def site_manager():
    sites = Site.query.order_by(Site.name).all()
    elements = SiteElement.query.order_by(SiteElement.name).all()
    devices = Device.query.order_by(Device.hostname).all()

    devices_by_element: dict[int, list[Device]] = {}
    unassigned_by_site: dict[int, list[Device]] = {}
    device_location_labels: dict[int, str] = {}
    for device in devices:
        if device.site_element_id:
            devices_by_element.setdefault(device.site_element_id, []).append(device)
            if device.site_element:
                device_location_labels[device.id] = _build_element_path(
                    device.site_element
                )
        elif device.site_id:
            unassigned_by_site.setdefault(device.site_id, []).append(device)
            if device.site:
                device_location_labels[device.id] = device.site.name
        else:
            device_location_labels[device.id] = "Unassigned"

    for listing in devices_by_element.values():
        listing.sort(key=lambda dev: dev.hostname.lower())
    for listing in unassigned_by_site.values():
        listing.sort(key=lambda dev: dev.hostname.lower())

    site_views = _build_site_views(
        sites,
        elements,
        devices_by_element,
        unassigned_by_site,
    )
    unassigned_devices = [
        device
        for device in devices
        if not device.site_id and not device.site_element_id
    ]
    unassigned_devices.sort(key=lambda dev: dev.hostname.lower())

    return render_template(
        "site_manager.html",
        sites=sites,
        site_views=site_views,
        elements=elements,
        devices=devices,
        unassigned_devices=unassigned_devices,
        devices_by_element=devices_by_element,
        unassigned_by_site=unassigned_by_site,
        device_location_labels=device_location_labels,
        element_parent_types=ELEMENT_PARENT_TYPES,
    )


@bp.route("/site_manager/add", methods=["POST"])
def add_site_element():
    element_type = (request.form.get("element_type") or "").strip().lower()
    name = (request.form.get("name") or "").strip()
    description = (request.form.get("description") or "").strip() or None
    if not name:
        flash("Name is required.", "warning")
        return redirect(url_for("main.site_manager"))

    if element_type == "site":
        if Site.query.filter_by(name=name).first():
            flash("Site name already exists.", "warning")
            return redirect(url_for("main.site_manager"))
        location = (request.form.get("location") or "").strip() or "Unspecified"
        site = Site(
            name=name,
            location=location,
            address=(request.form.get("address") or "").strip() or None,
            contact_name=(request.form.get("contact_name") or "").strip() or None,
            contact_email=(request.form.get("contact_email") or "").strip() or None,
            contact_phone=(request.form.get("contact_phone") or "").strip() or None,
            description=description,
        )
        db.session.add(site)
        db.session.commit()
        flash("Site created.", "success")
        return redirect(url_for("main.site_manager"))

    if element_type not in ELEMENT_PARENT_TYPES:
        flash("Select a valid element type.", "warning")
        return redirect(url_for("main.site_manager"))

    site_id = _parse_int(request.form.get("site_id"))
    parent_id = _parse_int(request.form.get("parent_id"))
    required_parent_type = ELEMENT_PARENT_TYPES[element_type]
    parent = None
    if parent_id:
        parent = SiteElement.query.get(parent_id)
        if not parent:
            flash("Invalid parent selection.", "warning")
            return redirect(url_for("main.site_manager"))
        if required_parent_type and parent.element_type != required_parent_type:
            flash("Invalid parent selection.", "warning")
            return redirect(url_for("main.site_manager"))
        if required_parent_type is None:
            flash("Parent selection is not supported for this element.", "warning")
            return redirect(url_for("main.site_manager"))
        site_id = parent.site_id

    site_id = site_id or _parse_int(request.form.get("site_id"))
    if not site_id:
        flash("Select a site for this element.", "warning")
        return redirect(url_for("main.site_manager"))

    element = SiteElement(
        site_id=site_id,
        parent_id=parent.id if parent else None,
        name=name,
        element_type=element_type,
        description=description,
    )
    db.session.add(element)
    db.session.commit()
    flash("Site element added.", "success")
    return redirect(url_for("main.site_manager"))


@bp.route("/site_manager/element/<int:element_id>/move", methods=["POST"])
def move_site_element(element_id: int):
    payload = request.get_json(silent=True) or {}
    element = SiteElement.query.get_or_404(element_id)
    element_type = element.element_type
    required_parent_type = ELEMENT_PARENT_TYPES.get(element_type)

    parent_id = _parse_int(payload.get("parent_id"))
    site_id = _parse_int(payload.get("site_id"))

    parent = None
    if parent_id:
        parent = SiteElement.query.get(parent_id)
        if not parent:
            return jsonify({"ok": False, "error": "Invalid parent."}), 400
        if required_parent_type and parent.element_type != required_parent_type:
            return jsonify({"ok": False, "error": "Invalid parent."}), 400
        if required_parent_type is None:
            return jsonify({"ok": False, "error": "Invalid parent."}), 400
        cursor = parent
        while cursor:
            if cursor.id == element.id:
                return jsonify({"ok": False, "error": "Invalid move."}), 400
            cursor = cursor.parent
        site_id = parent.site_id
    else:
        if not site_id:
            site_id = element.site_id
        if required_parent_type is None and not site_id:
            return jsonify({"ok": False, "error": "Site required."}), 400

    element.parent_id = parent.id if parent else None
    if site_id and element.site_id != site_id:
        _update_site_for_tree(element, site_id)
        element_ids = _collect_element_ids(element)
        Device.query.filter(Device.site_element_id.in_(element_ids)).update(
            {"site_id": site_id},
            synchronize_session=False,
        )

    db.session.commit()
    return jsonify({"ok": True})


@bp.route("/site_manager/element/<int:element_id>/update", methods=["POST"])
def update_site_element(element_id: int):
    element = SiteElement.query.get_or_404(element_id)
    payload = request.get_json(silent=True)
    if payload is None:
        name = (request.form.get("name") or "").strip()
        description = (request.form.get("description") or "").strip() or None
    else:
        name = (payload.get("name") or "").strip()
        description = (payload.get("description") or "").strip() or None

    if not name:
        if request.is_json:
            return jsonify({"ok": False, "error": "Name required."}), 400
        flash("Name is required.", "warning")
        return redirect(url_for("main.site_manager"))

    element.name = name
    element.description = description
    db.session.commit()

    if request.is_json:
        return jsonify({"ok": True})
    flash("Site element updated.", "success")
    return redirect(url_for("main.site_manager"))


@bp.route("/site_manager/site/<int:site_id>/update", methods=["POST"])
def update_site(site_id: int):
    site = Site.query.get_or_404(site_id)
    payload = request.get_json(silent=True) or {}
    name = (payload.get("name") or "").strip()
    if not name:
        return jsonify({"ok": False, "error": "Name is required."}), 400
    existing = (
        Site.query.filter(Site.name == name, Site.id != site.id).first()
    )
    if existing:
        return jsonify({"ok": False, "error": "Site name already exists."}), 400

    site.name = name
    site.location = (payload.get("location") or "").strip() or None
    site.address = (payload.get("address") or "").strip() or None
    site.contact_name = (payload.get("contact_name") or "").strip() or None
    site.contact_email = (payload.get("contact_email") or "").strip() or None
    site.contact_phone = (payload.get("contact_phone") or "").strip() or None
    site.description = (payload.get("description") or "").strip() or None
    db.session.commit()
    return jsonify({"ok": True})


@bp.route("/site_manager/site/<int:site_id>/delete", methods=["POST"])
def delete_site(site_id: int):
    site = Site.query.get_or_404(site_id)
    element_ids = [element.id for element in site.elements]
    Device.query.filter(Device.site_id == site.id).update(
        {"site_id": None, "site_element_id": None},
        synchronize_session=False,
    )
    if element_ids:
        Device.query.filter(Device.site_element_id.in_(element_ids)).update(
            {"site_id": None, "site_element_id": None},
            synchronize_session=False,
        )
    db.session.delete(site)
    db.session.commit()
    return jsonify({"ok": True})


@bp.route("/site_manager/element/create", methods=["POST"])
def create_site_element():
    payload = request.get_json(silent=True) or {}
    element_type = (payload.get("element_type") or "").strip().lower()
    if element_type not in ELEMENT_PARENT_TYPES:
        return jsonify({"ok": False, "error": "Invalid element type."}), 400

    site_id = _parse_int(payload.get("site_id"))
    parent_id = _parse_int(payload.get("parent_id"))
    required_parent_type = ELEMENT_PARENT_TYPES.get(element_type)
    parent = None
    if parent_id:
        parent = SiteElement.query.get(parent_id)
        if not parent:
            return jsonify({"ok": False, "error": "Invalid parent."}), 400
        if required_parent_type and parent.element_type != required_parent_type:
            return jsonify({"ok": False, "error": "Invalid parent."}), 400
        if required_parent_type is None:
            return jsonify({"ok": False, "error": "Invalid parent."}), 400
        site_id = parent.site_id

    if not site_id:
        return jsonify({"ok": False, "error": "Site required."}), 400
    if not Site.query.get(site_id):
        return jsonify({"ok": False, "error": "Invalid site."}), 400

    name = _generate_element_name(site_id, element_type)
    element = SiteElement(
        site_id=site_id,
        parent_id=parent.id if parent else None,
        name=name,
        element_type=element_type,
        description=None,
    )
    db.session.add(element)
    db.session.commit()
    return jsonify({"ok": True, "id": element.id, "name": element.name})


@bp.route("/site_manager/elements/bulk_update", methods=["POST"])
def bulk_update_site_elements():
    payload = request.get_json(silent=True) or {}
    entries = payload.get("elements") or []
    if not isinstance(entries, list) or not entries:
        return jsonify({"ok": False, "error": "No updates provided."}), 400

    updated = []
    for entry in entries:
        element_id = entry.get("id")
        if not element_id:
            continue
        element = SiteElement.query.get(element_id)
        if not element:
            continue
        name = (entry.get("name") or "").strip()
        if not name:
            return jsonify({"ok": False, "error": "Name is required."}), 400
        description = (entry.get("description") or "").strip() or None
        element.name = name
        element.description = description
        updated.append(element.id)

    db.session.commit()
    return jsonify({"ok": True, "updated": updated})


@bp.route("/site_manager/element/<int:element_id>/delete", methods=["POST"])
def delete_site_element(element_id: int):
    element = SiteElement.query.get_or_404(element_id)
    element_ids = _collect_element_ids(element)
    if element_ids:
        Device.query.filter(Device.site_element_id.in_(element_ids)).update(
            {"site_element_id": None},
            synchronize_session=False,
        )
    db.session.delete(element)
    db.session.commit()
    return jsonify({"ok": True})


@bp.route("/site_manager/device/<int:device_id>/assign", methods=["POST"])
def assign_device_to_element(device_id: int):
    payload = request.get_json(silent=True) or {}
    device = Device.query.get_or_404(device_id)
    element_id = _parse_int(payload.get("element_id"))
    site_id = _parse_int(payload.get("site_id"))

    if element_id:
        element = SiteElement.query.get(element_id)
        if not element:
            return jsonify({"ok": False, "error": "Invalid element."}), 400
        device.site_element_id = element.id
        device.site_id = element.site_id
        db.session.commit()
        return jsonify({"ok": True, "site_id": element.site_id})

    if site_id:
        site = Site.query.get(site_id)
        if not site:
            return jsonify({"ok": False, "error": "Invalid site."}), 400
        device.site_id = site.id
        device.site_element_id = None
        db.session.commit()
        return jsonify({"ok": True, "site_id": site.id})

    device.site_id = None
    device.site_element_id = None
    db.session.commit()
    return jsonify({"ok": True, "site_id": None})
