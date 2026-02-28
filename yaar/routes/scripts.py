from __future__ import annotations

from copy import deepcopy
from datetime import datetime
import re
from uuid import uuid4

from flask import flash, jsonify, redirect, render_template, request, url_for
from flask.typing import ResponseReturnValue
from flask_login import current_user

from yaar.access_control import get_client_ip, require_admin
from yaar.extensions import db
from yaar.audit import record_audit_event
from yaar.models import Script, ScriptVersion, User, UserNotification
from yaar.routes import bp
from yaar.utils import profile_image_url, resolve_profile_image_path


_SCRIPT_STATUS_OPTIONS = ("enabled", "paused", "disabled")
_SCRIPT_REVIEW_OPTIONS = ("draft", "in_review", "approved")
_CONFIG_TYPE_OPTIONS = ("full", "partial")
_CONFIG_VENDOR_OPTIONS = ("cisco",)
_SECTION_PLACEHOLDER_LINE_RE = re.compile(
    r"^\s*\{\{\s*section:(\d+)(?:\|[\w.-]+)?\s*\}\}\s*$",
    re.IGNORECASE,
)
_MAX_LINKED_SECTION_DEPTH = 12


def _require_admin_json() -> ResponseReturnValue | None:
    """Return an admin-required denial response for JSON API requests."""
    return require_admin(response_mode="json")


def _script_summary(script: Script) -> dict[str, object]:
    creator_user = script.creator
    creator_profile_image = (
        resolve_profile_image_path(creator_user.profile_image)
        if creator_user
        else None
    )
    return {
        "id": script.id,
        "name": script.name,
        "description": script.description,
        "category": script.category,
        "status": script.status,
        "review_status": script.review_status,
        "version": script.version,
        "updated_at": script.updated_at.isoformat() if script.updated_at else None,
        "updated_at_display": script.updated_at.strftime("%Y-%m-%d %H:%M")
        if script.updated_at
        else None,
        "creator": creator_user.username if creator_user else None,
        "creator_id": script.creator_id,
        "creator_initials": _user_initials(creator_user) if creator_user else None,
        "creator_profile_image": creator_profile_image,
        "creator_profile_image_url": (
            profile_image_url(creator_profile_image)
            if creator_profile_image
            else None
        ),
        "last_modified_by": script.last_modified_by.username
        if script.last_modified_by
        else None,
        "last_modified_by_id": script.last_modified_by_id,
    }


def _script_detail(script: Script) -> dict[str, object]:
    versions = []
    for entry in script.versions:
        versions.append(
            {
                "id": entry.id,
                "version": entry.version,
                "created_at": entry.created_at.isoformat(),
                "created_by": entry.created_by.username if entry.created_by else None,
                "created_by_id": entry.created_by_id,
            }
        )
    comments = _normalize_comments(script.comments)
    return {
        **_script_summary(script),
        "commands": script.commands,
        "comments": _serialize_comments(comments),
        "dynamic_values": comments.get("dynamic_values", []),
        "created_at": script.created_at.isoformat() if script.created_at else None,
        "reviewed_at": script.reviewed_at.isoformat() if script.reviewed_at else None,
        "reviewed_by": script.reviewed_by.username if script.reviewed_by else None,
        "reviewed_by_id": script.reviewed_by_id,
        "versions": versions,
    }


def _normalize_comments(raw: object) -> dict[str, object]:
    if not isinstance(raw, dict):
        return {"items": [], "dynamic_values": []}
    items = raw.get("items")
    if not isinstance(items, list):
        items = []
    else:
        items = deepcopy(items)
    dynamic_values = raw.get("dynamic_values")
    if not isinstance(dynamic_values, list):
        dynamic_values = []
    else:
        dynamic_values = deepcopy(dynamic_values)
    return {"items": items, "dynamic_values": dynamic_values}


def _normalize_dynamic_values(raw: object) -> list[dict[str, str]]:
    if not isinstance(raw, list):
        return []
    normalized = []
    for entry in raw:
        if not isinstance(entry, dict):
            continue
        name = str(entry.get("name") or "").strip()
        if not name:
            continue
        item = {
            "id": str(entry.get("id") or uuid4().hex),
            "name": name,
            "description": str(entry.get("description") or "").strip(),
            "sample_value": str(entry.get("sample_value") or "").strip(),
        }
        normalized.append(item)
    return normalized


def _serialize_comments(comments: dict[str, object]) -> dict[str, object]:
    items = []
    for entry in comments.get("items", []):
        if not isinstance(entry, dict):
            continue
        serialized = dict(entry)
        serialized["profile_image_url"] = profile_image_url(
            entry.get("profile_image")
        )
        items.append(serialized)
    return {
        "items": items,
        "dynamic_values": comments.get("dynamic_values", []),
    }


def _get_doc_type(script: Script) -> str | None:
    comments = script.comments
    if not isinstance(comments, dict):
        return None
    doc_type = comments.get("doc_type")
    if not isinstance(doc_type, str):
        return None
    doc_type = doc_type.strip().lower()
    return doc_type or None


def _normalize_config_meta(raw: object) -> dict[str, str]:
    if not isinstance(raw, dict):
        raw = {}
    vendor = str(raw.get("vendor") or "").strip().lower()
    if vendor not in _CONFIG_VENDOR_OPTIONS:
        vendor = _CONFIG_VENDOR_OPTIONS[0]
    applicability = str(raw.get("applicability") or "").strip()
    target_model = str(raw.get("target_model") or "").strip()
    config_type = str(raw.get("config_type") or "").strip().lower()
    if config_type not in _CONFIG_TYPE_OPTIONS:
        config_type = _CONFIG_TYPE_OPTIONS[0]
    return {
        "vendor": vendor,
        "applicability": applicability,
        "target_model": target_model,
        "config_type": config_type,
    }


def _normalize_config_comments(raw: object) -> dict[str, object]:
    comments = _normalize_comments(raw)
    config_meta = {}
    doc_type = "config"
    if isinstance(raw, dict):
        config_meta = _normalize_config_meta(raw.get("config_meta"))
        doc_type = str(raw.get("doc_type") or doc_type).strip().lower() or "config"
    return {
        "items": comments.get("items", []),
        "dynamic_values": comments.get("dynamic_values", []),
        "config_meta": config_meta,
        "doc_type": doc_type,
    }


def _merge_dynamic_value_lists(
    primary: list[dict[str, str]] | None,
    secondary: list[dict[str, str]] | None,
) -> list[dict[str, str]]:
    merged: list[dict[str, str]] = []
    by_name: dict[str, dict[str, str]] = {}
    for source in (primary or [], secondary or []):
        if not isinstance(source, list):
            continue
        for entry in source:
            if not isinstance(entry, dict):
                continue
            name = str(entry.get("name") or "").strip()
            if not name:
                continue
            description = str(entry.get("description") or "").strip()
            sample_value = str(entry.get("sample_value") or "").strip()
            existing = by_name.get(name)
            if existing is None:
                normalized = {
                    "id": str(entry.get("id") or uuid4().hex),
                    "name": name,
                    "description": description,
                    "sample_value": sample_value,
                }
                by_name[name] = normalized
                merged.append(normalized)
                continue
            if not existing.get("description") and description:
                existing["description"] = description
            if not existing.get("sample_value") and sample_value:
                existing["sample_value"] = sample_value
    return merged


def _dedupe_messages(messages: list[str]) -> list[str]:
    deduped: list[str] = []
    seen: set[str] = set()
    for message in messages:
        text = str(message or "").strip()
        if not text or text in seen:
            continue
        seen.add(text)
        deduped.append(text)
    return deduped


def _get_linked_section_detail(
    section_id: int, cache: dict[int, dict[str, object]]
) -> dict[str, object]:
    cached = cache.get(section_id)
    if cached is not None:
        return cached

    section = Script.query.get(section_id)
    if not section or _get_doc_type(section) != "config":
        cached = {
            "id": section_id,
            "error": f"Linked section {section_id} not found.",
        }
        cache[section_id] = cached
        return cached

    comments = _normalize_config_comments(section.comments)
    config_meta = comments.get("config_meta") or {}
    config_type = str(config_meta.get("config_type") or _CONFIG_TYPE_OPTIONS[0]).strip().lower()
    if config_type not in _CONFIG_TYPE_OPTIONS:
        config_type = _CONFIG_TYPE_OPTIONS[0]
    cached = {
        "id": section_id,
        "commands": section.commands or "",
        "dynamic_values": _normalize_dynamic_values(comments.get("dynamic_values")),
        "config_type": config_type,
    }
    cache[section_id] = cached
    return cached


def _expand_linked_section_commands(
    commands: str,
    *,
    visited_ids: set[int] | None = None,
    cache: dict[int, dict[str, object]] | None = None,
    depth: int = 0,
) -> tuple[str, list[dict[str, str]], list[str]]:
    text = str(commands or "").replace("\r\n", "\n").replace("\r", "\n")
    if not text:
        return "", [], []

    if depth >= _MAX_LINKED_SECTION_DEPTH:
        return text, [], ["Maximum linked section depth reached while expanding linked sections."]

    if visited_ids is None:
        visited_ids = set()
    if cache is None:
        cache = {}

    output_lines: list[str] = []
    merged_dynamic_values: list[dict[str, str]] = []
    warnings: list[str] = []
    for line in text.split("\n"):
        match = _SECTION_PLACEHOLDER_LINE_RE.match(line)
        if not match:
            output_lines.append(line)
            continue

        section_id = int(match.group(1))
        if section_id in visited_ids:
            warnings.append(
                f"Circular linked section reference detected for section {section_id}."
            )
            output_lines.append(line)
            continue

        linked = _get_linked_section_detail(section_id, cache)
        error = linked.get("error")
        if isinstance(error, str) and error.strip():
            warnings.append(error)
            output_lines.append(line)
            continue

        if linked.get("config_type") != "partial":
            warnings.append(
                f"Linked section {section_id} is not marked as partial."
            )

        nested_commands, nested_dynamic_values, nested_warnings = _expand_linked_section_commands(
            str(linked.get("commands") or ""),
            visited_ids={*visited_ids, section_id},
            cache=cache,
            depth=depth + 1,
        )
        warnings.extend(nested_warnings)
        merged_dynamic_values = _merge_dynamic_value_lists(
            merged_dynamic_values,
            linked.get("dynamic_values") if isinstance(linked.get("dynamic_values"), list) else [],
        )
        merged_dynamic_values = _merge_dynamic_value_lists(
            merged_dynamic_values,
            nested_dynamic_values,
        )
        if nested_commands:
            output_lines.extend(nested_commands.split("\n"))

    return (
        "\n".join(output_lines),
        merged_dynamic_values,
        _dedupe_messages(warnings),
    )


def _config_summary(script: Script) -> dict[str, object]:
    summary = _script_summary(script)
    comments = script.comments if isinstance(script.comments, dict) else {}
    config_meta = _normalize_config_meta(comments.get("config_meta"))
    summary.update(config_meta)
    return summary


def _config_detail(script: Script) -> dict[str, object]:
    versions = []
    for entry in script.versions:
        versions.append(
            {
                "id": entry.id,
                "version": entry.version,
                "created_at": entry.created_at.isoformat(),
                "created_by": entry.created_by.username if entry.created_by else None,
                "created_by_id": entry.created_by_id,
            }
        )
    comments = _normalize_config_comments(script.comments)
    config_meta = comments.get("config_meta") or {}
    linked_cache: dict[int, dict[str, object]] = {}
    resolved_commands, linked_dynamic_values, linked_section_warnings = (
        _expand_linked_section_commands(
            script.commands or "",
            visited_ids={script.id},
            cache=linked_cache,
        )
    )
    resolved_dynamic_values = _merge_dynamic_value_lists(
        comments.get("dynamic_values"),
        linked_dynamic_values,
    )
    return {
        **_script_summary(script),
        "commands": script.commands,
        "resolved_commands": resolved_commands,
        "comments": _serialize_comments(comments),
        "dynamic_values": comments.get("dynamic_values", []),
        "resolved_dynamic_values": resolved_dynamic_values,
        "linked_section_warnings": linked_section_warnings,
        "config_meta": config_meta,
        "vendor": config_meta.get("vendor"),
        "applicability": config_meta.get("applicability"),
        "target_model": config_meta.get("target_model"),
        "config_type": config_meta.get("config_type"),
        "created_at": script.created_at.isoformat() if script.created_at else None,
        "reviewed_at": script.reviewed_at.isoformat() if script.reviewed_at else None,
        "reviewed_by": script.reviewed_by.username if script.reviewed_by else None,
        "reviewed_by_id": script.reviewed_by_id,
        "versions": versions,
    }


def _user_initials(user: User) -> str:
    if user.first_name or user.last_name:
        return f"{(user.first_name or '')[:1]}{(user.last_name or '')[:1]}".upper()
    if user.username:
        parts = user.username.strip().split()
        if len(parts) >= 2:
            return f"{parts[0][:1]}{parts[1][:1]}".upper()
        return user.username[:2].upper()
    return "?"


def _create_version_snapshot(script: Script, actor_id: int | None) -> None:
    snapshot = ScriptVersion(
        script_id=script.id,
        version=script.version,
        name=script.name,
        description=script.description,
        category=script.category,
        commands=script.commands,
        status=script.status,
        review_status=script.review_status,
        created_by_id=actor_id,
    )
    db.session.add(snapshot)


def _notification_doc_type(script: Script) -> str:
    if _get_doc_type(script) == "config":
        return "config"
    return "script"


def _thread_for_line(comments: dict[str, object], line: int) -> str | None:
    items = comments.get("items", [])
    if not isinstance(items, list):
        return None
    for entry in items:
        if not isinstance(entry, dict):
            continue
        try:
            entry_line = int(entry.get("line"))
        except (TypeError, ValueError):
            continue
        if entry_line != line:
            continue
        thread_id = entry.get("thread_id") or entry.get("id")
        if isinstance(thread_id, str) and thread_id.strip():
            return thread_id
    return None


def _coalesce_line_threads(
    comments: dict[str, object],
    line: int,
    canonical_thread_id: str,
) -> None:
    items = comments.get("items", [])
    if not isinstance(items, list):
        return
    for entry in items:
        if not isinstance(entry, dict):
            continue
        try:
            entry_line = int(entry.get("line"))
        except (TypeError, ValueError):
            continue
        if entry_line != line:
            continue
        current_thread = entry.get("thread_id") or entry.get("id")
        if current_thread != canonical_thread_id:
            entry["thread_id"] = canonical_thread_id


def _create_notification(
    user_id: int,
    event_type: str,
    script: Script,
    payload: dict[str, object],
) -> None:
    note = UserNotification(
        user_id=user_id,
        script_id=script.id,
        event_type=event_type,
        payload=payload,
    )
    db.session.add(note)


def _notify_script_update(
    script: Script,
    actor_id: int,
    changes: dict[str, dict[str, str | None]],
) -> None:
    if not script.creator_id or script.creator_id == actor_id:
        return
    payload = {
        "script_name": script.name,
        "changes": changes,
        "doc_type": _notification_doc_type(script),
    }
    _create_notification(
        script.creator_id,
        "script_updated",
        script,
        payload,
    )


def _notify_comment_thread(
    script: Script,
    actor_id: int,
    comment: dict[str, object],
    comments: dict[str, object],
) -> None:
    line_value = comment.get("line")
    try:
        line = int(line_value)
    except (TypeError, ValueError):
        line = None
    thread_id = comment.get("thread_id")
    if line is None and not thread_id:
        return
    recipients: set[int] = set()
    if isinstance(script.creator_id, int) and script.creator_id != actor_id:
        recipients.add(script.creator_id)
    items = comments.get("items", [])
    if isinstance(items, list):
        for entry in items:
            if not isinstance(entry, dict):
                continue
            if line is not None:
                try:
                    entry_line = int(entry.get("line"))
                except (TypeError, ValueError):
                    continue
                if entry_line != line:
                    continue
            elif entry.get("thread_id") != thread_id:
                continue
            author_id = entry.get("author_id")
            if isinstance(author_id, int) and author_id != actor_id:
                recipients.add(author_id)
    if not recipients:
        return
    payload = {
        "script_name": script.name,
        "line": comment.get("line"),
        "message": comment.get("message"),
        "doc_type": _notification_doc_type(script),
    }
    for user_id in recipients:
        _create_notification(user_id, "script_comment", script, payload)


@bp.route("/script_manager")
def script_manager():
    scripts = Script.query.order_by(Script.updated_at.desc()).all()
    scripts = [
        script for script in scripts if _get_doc_type(script) != "config"
    ]
    summaries = [_script_summary(script) for script in scripts]
    return render_template(
        "script_manager.html",
        scripts=summaries,
        can_manage=current_user.is_authenticated and current_user.is_admin,
    )


@bp.route("/configuration_manager")
def configuration_manager():
    configs = Script.query.order_by(Script.updated_at.desc()).all()
    configs = [script for script in configs if _get_doc_type(script) == "config"]
    summaries = [_config_summary(config) for config in configs]
    return render_template(
        "configuration_manager.html",
        configurations=summaries,
        can_manage=current_user.is_authenticated and current_user.is_admin,
        config_types=_CONFIG_TYPE_OPTIONS,
    )


@bp.route("/configuration_workspace")
def configuration_workspace():
    return render_template(
        "configuration_workspace.html",
        can_manage=current_user.is_authenticated and current_user.is_admin,
        script_statuses=_SCRIPT_STATUS_OPTIONS,
        review_statuses=_SCRIPT_REVIEW_OPTIONS,
        config_types=_CONFIG_TYPE_OPTIONS,
        config_vendors=_CONFIG_VENDOR_OPTIONS,
    )


@bp.route("/script_generator")
def script_generator():
    configs = Script.query.order_by(Script.updated_at.desc()).all()
    configs = [script for script in configs if _get_doc_type(script) == "config"]
    summaries = [_config_summary(config) for config in configs]
    return render_template(
        "script_generator.html",
        configurations=summaries,
    )


@bp.route("/script_workspace")
def script_workspace():
    return render_template(
        "script_workspace.html",
        can_manage=current_user.is_authenticated and current_user.is_admin,
        script_statuses=_SCRIPT_STATUS_OPTIONS,
        review_statuses=_SCRIPT_REVIEW_OPTIONS,
    )


@bp.route("/script_manager/api/scripts", methods=["POST"])
def create_script():
    redirect_response = _require_admin_json()
    if redirect_response:
        return redirect_response
    payload = request.get_json(silent=True) or {}
    name = (payload.get("name") or "").strip()
    commands = (payload.get("commands") or "").strip()
    if not name:
        return jsonify({"ok": False, "error": "Script name is required."}), 400
    if not commands:
        return jsonify({"ok": False, "error": "Script commands are required."}), 400
    if Script.query.filter_by(name=name).first():
        return jsonify({"ok": False, "error": "Script name already exists."}), 400

    dynamic_values = _normalize_dynamic_values(payload.get("dynamic_values"))
    script = Script(
        name=name,
        description=(payload.get("description") or "").strip() or None,
        category=(payload.get("category") or "").strip() or None,
        status=(payload.get("status") or "enabled").strip().lower(),
        review_status=(payload.get("review_status") or "draft").strip().lower(),
        commands=commands,
        creator_id=current_user.id,
        last_modified_by_id=current_user.id,
        comments={"items": [], "dynamic_values": dynamic_values},
    )
    db.session.add(script)
    db.session.flush()
    _create_version_snapshot(script, current_user.id)
    db.session.commit()
    record_audit_event(
        actor_id=current_user.id,
        event_type="script_create",
        entity_type="script",
        entity_id=script.id,
        details={"name": script.name},
        ip_address=get_client_ip(),
    )
    return jsonify({"ok": True, "script": _script_summary(script)})


@bp.route("/script_manager/api/scripts/<int:script_id>", methods=["GET"])
def get_script(script_id: int):
    script = Script.query.get_or_404(script_id)
    if _get_doc_type(script) == "config":
        return jsonify({"ok": False, "error": "Script not found."}), 404
    return jsonify({"ok": True, "script": _script_detail(script)})


@bp.route("/script_manager/api/scripts/<int:script_id>", methods=["POST"])
def update_script(script_id: int):
    redirect_response = _require_admin_json()
    if redirect_response:
        return redirect_response
    script = Script.query.get_or_404(script_id)
    if _get_doc_type(script) == "config":
        return jsonify({"ok": False, "error": "Script not found."}), 404
    payload = request.get_json(silent=True) or {}

    name = (payload.get("name") or "").strip()
    if not name:
        return jsonify({"ok": False, "error": "Script name is required."}), 400
    if name != script.name and Script.query.filter_by(name=name).first():
        return jsonify({"ok": False, "error": "Script name already exists."}), 400

    changes: dict[str, dict[str, str | None]] = {}
    def _record_change(key: str, before: str | None, after: str | None) -> None:
        if before != after:
            changes[key] = {"from": before, "to": after}

    _record_change("name", script.name, name)
    _record_change(
        "description",
        script.description,
        (payload.get("description") or "").strip() or None,
    )
    _record_change(
        "category",
        script.category,
        (payload.get("category") or "").strip() or None,
    )
    status = (payload.get("status") or script.status or "").strip().lower()
    _record_change("status", script.status, status)
    review_status = (
        (payload.get("review_status") or script.review_status or "")
        .strip()
        .lower()
    )
    _record_change("review_status", script.review_status, review_status)
    commands = payload.get("commands")
    if commands is None:
        commands = script.commands
    commands = str(commands)
    _record_change("commands", script.commands, commands)

    if not changes:
        return jsonify({"ok": True, "script": _script_summary(script)})

    script.name = name
    script.description = (payload.get("description") or "").strip() or None
    script.category = (payload.get("category") or "").strip() or None
    script.status = status or None
    script.review_status = review_status or "draft"
    script.commands = commands
    script.last_modified_by_id = current_user.id
    script.updated_at = datetime.utcnow()

    dynamic_values = payload.get("dynamic_values")
    if dynamic_values is not None:
        comments = _normalize_comments(script.comments)
        comments["dynamic_values"] = _normalize_dynamic_values(dynamic_values)
        script.comments = comments

    if "review_status" in changes:
        if script.review_status == "approved":
            script.reviewed_at = datetime.utcnow()
            script.reviewed_by_id = current_user.id
        elif script.review_status == "draft":
            script.reviewed_at = None
            script.reviewed_by_id = None

    script.version = (script.version or 0) + 1
    _create_version_snapshot(script, current_user.id)
    _notify_script_update(script, current_user.id, changes)
    db.session.commit()
    record_audit_event(
        actor_id=current_user.id,
        event_type="script_update",
        entity_type="script",
        entity_id=script.id,
        details={"changes": changes},
        ip_address=get_client_ip(),
    )

    return jsonify({"ok": True, "script": _script_summary(script)})


@bp.route("/script_manager/api/scripts/<int:script_id>/delete", methods=["POST"])
def delete_script(script_id: int):
    redirect_response = _require_admin_json()
    if redirect_response:
        return redirect_response
    script = Script.query.get_or_404(script_id)
    if _get_doc_type(script) == "config":
        return jsonify({"ok": False, "error": "Script not found."}), 404
    db.session.delete(script)
    db.session.commit()
    record_audit_event(
        actor_id=current_user.id,
        event_type="script_delete",
        entity_type="script",
        entity_id=script_id,
        details={"name": script.name},
        ip_address=get_client_ip(),
    )
    return jsonify({"ok": True})


@bp.route("/script_manager/api/scripts/<int:script_id>/comment", methods=["POST"])
def add_script_comment(script_id: int):
    script = Script.query.get_or_404(script_id)
    if _get_doc_type(script) == "config":
        return jsonify({"ok": False, "error": "Script not found."}), 404
    payload = request.get_json(silent=True) or {}
    message = (payload.get("message") or "").strip()
    if not message:
        return jsonify({"ok": False, "error": "Comment message is required."}), 400
    try:
        line = int(payload.get("line"))
    except (TypeError, ValueError):
        return jsonify({"ok": False, "error": "Valid line number required."}), 400
    parent_id = (payload.get("parent_id") or "").strip() or None

    comments = _normalize_comments(script.comments)
    thread_id = None
    if parent_id:
        parent_line = None
        for entry in comments["items"]:
            if entry.get("id") == parent_id:
                thread_id = entry.get("thread_id") or parent_id
                try:
                    parent_line = int(entry.get("line"))
                except (TypeError, ValueError):
                    parent_line = None
                break
        if thread_id is None:
            return jsonify({"ok": False, "error": "Parent comment not found."}), 404
        if parent_line is not None:
            line = parent_line
        canonical = _thread_for_line(comments, line)
        if canonical:
            thread_id = canonical
    else:
        thread_id = _thread_for_line(comments, line)

    comment_id = uuid4().hex
    if thread_id is None:
        thread_id = comment_id
    _coalesce_line_threads(comments, line, thread_id)
    comment = {
        "id": comment_id,
        "thread_id": thread_id,
        "parent_id": parent_id,
        "line": line,
        "author_id": current_user.id,
        "author": current_user.username,
        "initials": _user_initials(current_user),
        "profile_image": resolve_profile_image_path(current_user.profile_image),
        "message": message,
        "created_at": datetime.utcnow().isoformat() + "Z",
    }
    comments["items"].append(comment)
    script.comments = comments
    db.session.add(script)
    _notify_comment_thread(script, current_user.id, comment, comments)
    db.session.commit()
    serialized = _serialize_comments(comments)
    comment_payload = next(
        (entry for entry in serialized["items"] if entry.get("id") == comment_id),
        comment,
    )
    return jsonify({"ok": True, "comment": comment_payload, "comments": serialized})


@bp.route(
    "/script_manager/api/scripts/<int:script_id>/comment/<comment_id>/delete",
    methods=["POST"],
)
def delete_script_comment(script_id: int, comment_id: str):
    redirect_response = _require_admin_json()
    if redirect_response:
        return redirect_response
    script = Script.query.get_or_404(script_id)
    if _get_doc_type(script) == "config":
        return jsonify({"ok": False, "error": "Script not found."}), 404
    comments = _normalize_comments(script.comments)
    remaining = []
    deleted = False
    for entry in comments["items"]:
        if entry.get("id") == comment_id:
            deleted = True
            continue
        if entry.get("parent_id") == comment_id:
            deleted = True
            continue
        remaining.append(entry)
    if not deleted:
        return jsonify({"ok": False, "error": "Comment not found."}), 404
    comments["items"] = remaining
    script.comments = comments
    db.session.add(script)
    db.session.commit()
    return jsonify({"ok": True, "comments": _serialize_comments(comments)})


@bp.route(
    "/script_manager/api/scripts/<int:script_id>/versions/<int:version_id>",
    methods=["GET"],
)
def get_script_version(script_id: int, version_id: int):
    script = Script.query.get_or_404(script_id)
    if _get_doc_type(script) == "config":
        return jsonify({"ok": False, "error": "Script not found."}), 404
    version = ScriptVersion.query.filter_by(
        script_id=script.id, id=version_id
    ).first_or_404()
    payload = {
        "id": version.id,
        "version": version.version,
        "name": version.name,
        "description": version.description,
        "category": version.category,
        "commands": version.commands,
        "status": version.status,
        "review_status": version.review_status,
        "created_at": version.created_at.isoformat(),
        "created_by": version.created_by.username if version.created_by else None,
        "created_by_id": version.created_by_id,
    }
    return jsonify({"ok": True, "version": payload})


@bp.route("/configuration_manager/api/configurations", methods=["GET", "POST"])
def create_configuration():
    if request.method == "GET":
        configs = Script.query.order_by(Script.updated_at.desc()).all()
        configs = [
            script for script in configs if _get_doc_type(script) == "config"
        ]
        config_type = (request.args.get("type") or "").strip().lower()
        if config_type and config_type in _CONFIG_TYPE_OPTIONS:
            filtered = []
            for script in configs:
                comments = script.comments if isinstance(script.comments, dict) else {}
                config_meta = _normalize_config_meta(comments.get("config_meta"))
                if config_meta.get("config_type") == config_type:
                    filtered.append(script)
            configs = filtered
        summaries = [_config_summary(config) for config in configs]
        return jsonify({"ok": True, "configurations": summaries})

    redirect_response = _require_admin_json()
    if redirect_response:
        return redirect_response
    payload = request.get_json(silent=True) or {}
    name = (payload.get("name") or "").strip()
    commands = (payload.get("commands") or "").strip()
    if not name:
        return jsonify({"ok": False, "error": "Configuration name is required."}), 400
    if not commands:
        return jsonify({"ok": False, "error": "Configuration commands are required."}), 400
    if Script.query.filter_by(name=name).first():
        return jsonify({"ok": False, "error": "Configuration name already exists."}), 400

    dynamic_values = _normalize_dynamic_values(payload.get("dynamic_values"))
    config_meta = _normalize_config_meta(payload.get("config_meta"))
    comments = {
        "items": [],
        "dynamic_values": dynamic_values,
        "config_meta": config_meta,
        "doc_type": "config",
    }
    config = Script(
        name=name,
        description=(payload.get("description") or "").strip() or None,
        category=(payload.get("category") or "").strip() or None,
        status=(payload.get("status") or "enabled").strip().lower(),
        review_status=(payload.get("review_status") or "draft").strip().lower(),
        commands=commands,
        creator_id=current_user.id,
        last_modified_by_id=current_user.id,
        comments=comments,
    )
    db.session.add(config)
    db.session.flush()
    _create_version_snapshot(config, current_user.id)
    db.session.commit()
    return jsonify({"ok": True, "configuration": _config_summary(config)})


@bp.route("/configuration_manager/api/configurations/<int:config_id>", methods=["GET"])
def get_configuration(config_id: int):
    config = Script.query.get_or_404(config_id)
    if _get_doc_type(config) != "config":
        return jsonify({"ok": False, "error": "Configuration not found."}), 404
    return jsonify({"ok": True, "configuration": _config_detail(config)})


@bp.route("/configuration_manager/api/configurations/<int:config_id>", methods=["POST"])
def update_configuration(config_id: int):
    redirect_response = _require_admin_json()
    if redirect_response:
        return redirect_response
    config = Script.query.get_or_404(config_id)
    if _get_doc_type(config) != "config":
        return jsonify({"ok": False, "error": "Configuration not found."}), 404
    payload = request.get_json(silent=True) or {}

    name = (payload.get("name") or "").strip()
    if not name:
        return jsonify({"ok": False, "error": "Configuration name is required."}), 400
    if name != config.name and Script.query.filter_by(name=name).first():
        return jsonify({"ok": False, "error": "Configuration name already exists."}), 400

    changes: dict[str, dict[str, str | None]] = {}

    def _record_change(key: str, before: str | None, after: str | None) -> None:
        if before != after:
            changes[key] = {"from": before, "to": after}

    _record_change("name", config.name, name)
    _record_change(
        "description",
        config.description,
        (payload.get("description") or "").strip() or None,
    )
    _record_change(
        "category",
        config.category,
        (payload.get("category") or "").strip() or None,
    )
    status = (payload.get("status") or config.status or "").strip().lower()
    _record_change("status", config.status, status)
    review_status = (
        (payload.get("review_status") or config.review_status or "")
        .strip()
        .lower()
    )
    _record_change("review_status", config.review_status, review_status)
    commands = payload.get("commands")
    if commands is None:
        commands = config.commands
    commands = str(commands)
    _record_change("commands", config.commands, commands)

    config_meta = _normalize_config_meta(payload.get("config_meta"))
    existing_meta = _normalize_config_meta(
        config.comments.get("config_meta")
        if isinstance(config.comments, dict)
        else {}
    )
    if config_meta != existing_meta:
        _record_change("config_meta", str(existing_meta), str(config_meta))

    if not changes:
        return jsonify({"ok": True, "configuration": _config_summary(config)})

    config.name = name
    config.description = (payload.get("description") or "").strip() or None
    config.category = (payload.get("category") or "").strip() or None
    config.status = status or None
    config.review_status = review_status or "draft"
    config.commands = commands
    config.last_modified_by_id = current_user.id
    config.updated_at = datetime.utcnow()

    dynamic_values = payload.get("dynamic_values")
    if dynamic_values is not None:
        comments = _normalize_config_comments(config.comments)
        comments["dynamic_values"] = _normalize_dynamic_values(dynamic_values)
        comments["config_meta"] = config_meta
        comments["doc_type"] = "config"
        config.comments = comments
    else:
        comments = _normalize_config_comments(config.comments)
        comments["config_meta"] = config_meta
        comments["doc_type"] = "config"
        config.comments = comments

    if "review_status" in changes:
        if config.review_status == "approved":
            config.reviewed_at = datetime.utcnow()
            config.reviewed_by_id = current_user.id
        elif config.review_status == "draft":
            config.reviewed_at = None
            config.reviewed_by_id = None

    config.version = (config.version or 0) + 1
    _create_version_snapshot(config, current_user.id)
    _notify_script_update(config, current_user.id, changes)
    db.session.commit()

    return jsonify({"ok": True, "configuration": _config_summary(config)})


@bp.route(
    "/configuration_manager/api/configurations/<int:config_id>/delete",
    methods=["POST"],
)
def delete_configuration(config_id: int):
    redirect_response = _require_admin_json()
    if redirect_response:
        return redirect_response
    config = Script.query.get_or_404(config_id)
    if _get_doc_type(config) != "config":
        return jsonify({"ok": False, "error": "Configuration not found."}), 404
    db.session.delete(config)
    db.session.commit()
    return jsonify({"ok": True})


@bp.route(
    "/configuration_manager/api/configurations/<int:config_id>/comment",
    methods=["POST"],
)
def add_configuration_comment(config_id: int):
    config = Script.query.get_or_404(config_id)
    if _get_doc_type(config) != "config":
        return jsonify({"ok": False, "error": "Configuration not found."}), 404
    payload = request.get_json(silent=True) or {}
    message = (payload.get("message") or "").strip()
    if not message:
        return jsonify({"ok": False, "error": "Comment message is required."}), 400
    try:
        line = int(payload.get("line"))
    except (TypeError, ValueError):
        return jsonify({"ok": False, "error": "Valid line number required."}), 400
    parent_id = (payload.get("parent_id") or "").strip() or None

    comments = _normalize_config_comments(config.comments)
    thread_id = None
    if parent_id:
        parent_line = None
        for entry in comments["items"]:
            if entry.get("id") == parent_id:
                thread_id = entry.get("thread_id") or parent_id
                try:
                    parent_line = int(entry.get("line"))
                except (TypeError, ValueError):
                    parent_line = None
                break
        if thread_id is None:
            return jsonify({"ok": False, "error": "Parent comment not found."}), 404
        if parent_line is not None:
            line = parent_line
        canonical = _thread_for_line(comments, line)
        if canonical:
            thread_id = canonical
    else:
        thread_id = _thread_for_line(comments, line)

    comment_id = uuid4().hex
    if thread_id is None:
        thread_id = comment_id
    _coalesce_line_threads(comments, line, thread_id)
    comment = {
        "id": comment_id,
        "thread_id": thread_id,
        "parent_id": parent_id,
        "line": line,
        "author_id": current_user.id,
        "author": current_user.username,
        "initials": _user_initials(current_user),
        "profile_image": resolve_profile_image_path(current_user.profile_image),
        "message": message,
        "created_at": datetime.utcnow().isoformat() + "Z",
    }
    comments["items"].append(comment)
    config.comments = comments
    db.session.add(config)
    _notify_comment_thread(config, current_user.id, comment, comments)
    db.session.commit()
    serialized = _serialize_comments(comments)
    comment_payload = next(
        (entry for entry in serialized["items"] if entry.get("id") == comment_id),
        comment,
    )
    return jsonify({"ok": True, "comment": comment_payload, "comments": serialized})


@bp.route(
    "/configuration_manager/api/configurations/<int:config_id>/comment/<comment_id>/delete",
    methods=["POST"],
)
def delete_configuration_comment(config_id: int, comment_id: str):
    redirect_response = _require_admin_json()
    if redirect_response:
        return redirect_response
    config = Script.query.get_or_404(config_id)
    if _get_doc_type(config) != "config":
        return jsonify({"ok": False, "error": "Configuration not found."}), 404
    comments = _normalize_config_comments(config.comments)
    remaining = []
    deleted = False
    for entry in comments["items"]:
        if entry.get("id") == comment_id:
            deleted = True
            continue
        if entry.get("parent_id") == comment_id:
            deleted = True
            continue
        remaining.append(entry)
    if not deleted:
        return jsonify({"ok": False, "error": "Comment not found."}), 404
    comments["items"] = remaining
    config.comments = comments
    db.session.add(config)
    db.session.commit()
    return jsonify({"ok": True, "comments": _serialize_comments(comments)})


@bp.route(
    "/configuration_manager/api/configurations/<int:config_id>/versions/<int:version_id>",
    methods=["GET"],
)
def get_configuration_version(config_id: int, version_id: int):
    config = Script.query.get_or_404(config_id)
    if _get_doc_type(config) != "config":
        return jsonify({"ok": False, "error": "Configuration not found."}), 404
    version = ScriptVersion.query.filter_by(
        script_id=config.id, id=version_id
    ).first_or_404()
    payload = {
        "id": version.id,
        "version": version.version,
        "name": version.name,
        "description": version.description,
        "category": version.category,
        "commands": version.commands,
        "status": version.status,
        "review_status": version.review_status,
        "created_at": version.created_at.isoformat(),
        "created_by": version.created_by.username if version.created_by else None,
        "created_by_id": version.created_by_id,
    }
    return jsonify({"ok": True, "version": payload})


@bp.route("/notifications", methods=["GET"])
def notifications():
    items = (
        UserNotification.query.filter_by(user_id=current_user.id)
        .order_by(UserNotification.created_at.desc())
        .limit(200)
        .all()
    )
    return render_template(
        "notifications.html",
        notifications=items,
    )


@bp.route("/notifications/mark_read", methods=["POST"])
def mark_notifications_read():
    UserNotification.query.filter_by(
        user_id=current_user.id,
        read_at=None,
    ).update({"read_at": datetime.utcnow()})
    db.session.commit()
    flash("Notifications marked as read.", "success")
    return redirect(url_for("main.notifications"))


@bp.route("/notifications/<int:notification_id>/mark_read", methods=["POST"])
def mark_notification_read(notification_id: int):
    note = UserNotification.query.filter_by(
        id=notification_id,
        user_id=current_user.id,
    ).first_or_404()
    if note.read_at is None:
        note.read_at = datetime.utcnow()
        db.session.commit()
    return redirect(url_for("main.notifications"))
