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
from yaar.models import Device, Script, ScriptVersion, User, UserNotification
from yaar.routes import bp
from yaar.snmp_scraper import get_polling_status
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


def _empty_approval_state() -> dict[str, object]:
    """Return default approval metadata for script comments payloads."""
    return {
        "state": "draft",
        "requested_at": None,
        "requested_by_id": None,
        "requested_reviewer_id": None,
        "request_message": None,
        "reviewed_at": None,
        "reviewed_by_id": None,
        "review_message": None,
    }


def _normalize_approval_state(raw: object) -> dict[str, object]:
    """Normalize approval metadata shape from script comments JSON."""
    base = _empty_approval_state()
    if not isinstance(raw, dict):
        return base
    normalized = dict(base)
    state = str(raw.get("state") or "draft").strip().lower()
    if state not in {"draft", "pending", "approved", "rejected"}:
        state = "draft"
    normalized["state"] = state
    normalized["requested_at"] = raw.get("requested_at")
    normalized["requested_by_id"] = raw.get("requested_by_id")
    normalized["requested_reviewer_id"] = raw.get("requested_reviewer_id")
    normalized["request_message"] = raw.get("request_message")
    normalized["reviewed_at"] = raw.get("reviewed_at")
    normalized["reviewed_by_id"] = raw.get("reviewed_by_id")
    normalized["review_message"] = raw.get("review_message")
    return normalized


def _require_admin_json() -> ResponseReturnValue | None:
    """Return an admin-required denial response for JSON API requests."""
    return require_admin(response_mode="json")


def _require_script_editor_json(script: Script) -> ResponseReturnValue | None:
    """Require script owner or admin for mutable script operations."""
    if current_user.is_authenticated and (
        current_user.is_admin or script.creator_id == current_user.id
    ):
        return None
    return jsonify({"ok": False, "error": "You do not have permission to edit this script."}), 403


def _script_summary(script: Script) -> dict[str, object]:
    creator_user = script.creator
    creator_profile_image = (
        resolve_profile_image_path(creator_user.profile_image)
        if creator_user
        else None
    )
    comments = _normalize_comments(script.comments)
    approval = _approval_payload(script, comments)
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
        "approval": approval,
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
    approval = _approval_payload(script, comments)
    return {
        **_script_summary(script),
        "commands": script.commands,
        "comments": _serialize_comments(comments),
        "dynamic_values": comments.get("dynamic_values", []),
        "approval": approval,
        "created_at": script.created_at.isoformat() if script.created_at else None,
        "reviewed_at": script.reviewed_at.isoformat() if script.reviewed_at else None,
        "reviewed_by": script.reviewed_by.username if script.reviewed_by else None,
        "reviewed_by_id": script.reviewed_by_id,
        "versions": versions,
    }


def _normalize_comments(raw: object) -> dict[str, object]:
    if not isinstance(raw, dict):
        return {"items": [], "dynamic_values": [], "approval": _empty_approval_state()}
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
    approval = _normalize_approval_state(raw.get("approval"))
    return {"items": items, "dynamic_values": dynamic_values, "approval": approval}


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
        "approval": comments.get("approval", _empty_approval_state()),
    }


def _approval_payload(
    script: Script,
    comments: dict[str, object] | None = None,
) -> dict[str, object]:
    """Build approval payload for script APIs from comments + review fields."""
    normalized_comments = comments or _normalize_comments(script.comments)
    approval = _normalize_approval_state(normalized_comments.get("approval"))
    reviewer_id = approval.get("requested_reviewer_id")
    reviewer_name = None
    if isinstance(reviewer_id, int):
        reviewer = User.query.get(reviewer_id)
        if reviewer:
            reviewer_name = reviewer.username
    requested_by_id = approval.get("requested_by_id")
    requested_by_name = None
    if isinstance(requested_by_id, int):
        requester = User.query.get(requested_by_id)
        if requester:
            requested_by_name = requester.username
    reviewed_by_name = script.reviewed_by.username if script.reviewed_by else None
    return {
        "state": approval.get("state"),
        "requested_at": approval.get("requested_at"),
        "requested_by_id": requested_by_id,
        "requested_by": requested_by_name,
        "requested_reviewer_id": reviewer_id,
        "requested_reviewer": reviewer_name,
        "request_message": approval.get("request_message"),
        "reviewed_at": approval.get("reviewed_at") or (script.reviewed_at.isoformat() if script.reviewed_at else None),
        "reviewed_by_id": approval.get("reviewed_by_id") or script.reviewed_by_id,
        "reviewed_by": reviewed_by_name,
        "review_message": approval.get("review_message"),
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
        can_manage=current_user.is_authenticated,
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
        can_manage=current_user.is_authenticated,
        is_admin=current_user.is_authenticated and current_user.is_admin,
        script_statuses=_SCRIPT_STATUS_OPTIONS,
        review_statuses=_SCRIPT_REVIEW_OPTIONS,
    )


@bp.route("/script_manager/api/scripts", methods=["POST"])
def create_script():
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
    initial_review_status = "approved" if current_user.is_admin and str(payload.get("review_status") or "").strip().lower() == "approved" else "draft"
    approval_state = _empty_approval_state()
    if initial_review_status == "approved":
        approval_state.update(
            {
                "state": "approved",
                "reviewed_at": datetime.utcnow().isoformat(),
                "reviewed_by_id": current_user.id,
                "review_message": "Directly approved by administrator.",
            }
        )
    script = Script(
        name=name,
        description=(payload.get("description") or "").strip() or None,
        category=(payload.get("category") or "").strip() or None,
        status=(payload.get("status") or "enabled").strip().lower(),
        review_status=initial_review_status,
        commands=commands,
        creator_id=current_user.id,
        last_modified_by_id=current_user.id,
        reviewed_at=datetime.utcnow() if initial_review_status == "approved" else None,
        reviewed_by_id=current_user.id if initial_review_status == "approved" else None,
        comments={"items": [], "dynamic_values": dynamic_values, "approval": approval_state},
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


@bp.route("/script_manager/api/approvers", methods=["GET"])
def list_script_approvers():
    query_text = (request.args.get("q") or "").strip().lower()
    users = User.query.filter_by(is_admin=True).order_by(User.username.asc()).all()
    payload: list[dict[str, object]] = []
    for user in users:
        search_haystack = " ".join(
            [
                str(user.username or ""),
                str(user.email or ""),
                str(user.first_name or ""),
                str(user.last_name or ""),
            ]
        ).lower()
        if query_text and query_text not in search_haystack:
            continue
        payload.append(
            {
                "id": user.id,
                "username": user.username,
                "email": user.email,
                "display_name": (
                    f"{(user.first_name or '').strip()} {(user.last_name or '').strip()}".strip()
                    or user.username
                ),
            }
        )
    return jsonify({"ok": True, "approvers": payload[:25]})


@bp.route("/script_manager/api/scripts/<int:script_id>/request_approval", methods=["POST"])
def request_script_approval(script_id: int):
    script = Script.query.get_or_404(script_id)
    if _get_doc_type(script) == "config":
        return jsonify({"ok": False, "error": "Script not found."}), 404
    denial_response = _require_script_editor_json(script)
    if denial_response:
        return denial_response
    payload = request.get_json(silent=True) or {}
    comments = _normalize_comments(script.comments)
    approval = _normalize_approval_state(comments.get("approval"))
    request_message = str(payload.get("message") or "").strip() or None

    direct_approve = bool(payload.get("direct_approve"))
    reviewer_id_raw = payload.get("reviewer_id")
    reviewer: User | None = None
    if reviewer_id_raw is not None:
        try:
            reviewer_id = int(reviewer_id_raw)
        except (TypeError, ValueError):
            return jsonify({"ok": False, "error": "reviewer_id must be an integer."}), 400
        reviewer = User.query.filter_by(id=reviewer_id, is_admin=True).first()
        if not reviewer:
            return jsonify({"ok": False, "error": "Selected reviewer is not an administrator."}), 400

    now = datetime.utcnow()
    if direct_approve:
        if not current_user.is_admin:
            return jsonify({"ok": False, "error": "Only administrators can directly approve scripts."}), 403
        script.review_status = "approved"
        script.reviewed_at = now
        script.reviewed_by_id = current_user.id
        approval.update(
            {
                "state": "approved",
                "requested_at": now.isoformat(),
                "requested_by_id": current_user.id,
                "requested_reviewer_id": current_user.id,
                "request_message": request_message,
                "reviewed_at": now.isoformat(),
                "reviewed_by_id": current_user.id,
                "review_message": request_message or "Directly approved by administrator.",
            }
        )
        comments["approval"] = approval
        script.comments = comments
        script.last_modified_by_id = current_user.id
        script.updated_at = now
        db.session.add(script)
        if script.creator_id and script.creator_id != current_user.id:
            _create_notification(
                script.creator_id,
                "script_approval_decision",
                script,
                {
                    "script_name": script.name,
                    "decision": "approved",
                    "reviewer": current_user.username,
                    "message": approval.get("review_message"),
                    "doc_type": "script",
                },
            )
        db.session.commit()
        record_audit_event(
            actor_id=current_user.id,
            event_type="script_approval_direct",
            entity_type="script",
            entity_id=script.id,
            details={"decision": "approved"},
            ip_address=get_client_ip(),
        )
        return jsonify({"ok": True, "script": _script_summary(script)})

    if not reviewer:
        return jsonify({"ok": False, "error": "Select an administrator reviewer."}), 400

    script.review_status = "in_review"
    script.reviewed_at = None
    script.reviewed_by_id = None
    approval.update(
        {
            "state": "pending",
            "requested_at": now.isoformat(),
            "requested_by_id": current_user.id,
            "requested_reviewer_id": reviewer.id,
            "request_message": request_message,
            "reviewed_at": None,
            "reviewed_by_id": None,
            "review_message": None,
        }
    )
    comments["approval"] = approval
    script.comments = comments
    script.last_modified_by_id = current_user.id
    script.updated_at = now
    db.session.add(script)
    _create_notification(
        reviewer.id,
        "script_approval_request",
        script,
        {
            "script_name": script.name,
            "requester": current_user.username,
            "requester_id": current_user.id,
            "reviewer": reviewer.username,
            "message": request_message,
            "doc_type": "script",
        },
    )
    db.session.commit()
    record_audit_event(
        actor_id=current_user.id,
        event_type="script_approval_requested",
        entity_type="script",
        entity_id=script.id,
        details={"reviewer_id": reviewer.id},
        ip_address=get_client_ip(),
    )
    return jsonify({"ok": True, "script": _script_summary(script)})


@bp.route("/script_manager/api/scripts/<int:script_id>/approval_decision", methods=["POST"])
def decide_script_approval(script_id: int):
    if not current_user.is_admin:
        return jsonify({"ok": False, "error": "Administrator approval required."}), 403
    script = Script.query.get_or_404(script_id)
    if _get_doc_type(script) == "config":
        return jsonify({"ok": False, "error": "Script not found."}), 404
    payload = request.get_json(silent=True) or {}
    action = str(payload.get("action") or "").strip().lower()
    if action not in {"approve", "reject"}:
        return jsonify({"ok": False, "error": "action must be 'approve' or 'reject'."}), 400
    review_message = str(payload.get("message") or "").strip() or None

    comments = _normalize_comments(script.comments)
    approval = _normalize_approval_state(comments.get("approval"))
    now = datetime.utcnow()
    if action == "approve":
        script.review_status = "approved"
        script.reviewed_at = now
        script.reviewed_by_id = current_user.id
        approval_state = "approved"
    else:
        script.review_status = "draft"
        script.reviewed_at = None
        script.reviewed_by_id = None
        approval_state = "rejected"

    approval.update(
        {
            "state": approval_state,
            "reviewed_at": now.isoformat(),
            "reviewed_by_id": current_user.id,
            "review_message": review_message,
        }
    )
    comments["approval"] = approval
    script.comments = comments
    script.last_modified_by_id = current_user.id
    script.updated_at = now
    db.session.add(script)

    recipient_ids: set[int] = set()
    if isinstance(script.creator_id, int):
        recipient_ids.add(script.creator_id)
    requested_by_id = approval.get("requested_by_id")
    if isinstance(requested_by_id, int):
        recipient_ids.add(requested_by_id)
    for recipient_id in recipient_ids:
        if recipient_id == current_user.id:
            continue
        _create_notification(
            recipient_id,
            "script_approval_decision",
            script,
            {
                "script_name": script.name,
                "decision": approval_state,
                "reviewer": current_user.username,
                "message": review_message,
                "doc_type": "script",
            },
        )

    db.session.commit()
    record_audit_event(
        actor_id=current_user.id,
        event_type="script_approval_decision",
        entity_type="script",
        entity_id=script.id,
        details={"decision": approval_state},
        ip_address=get_client_ip(),
    )
    return jsonify({"ok": True, "script": _script_summary(script)})


@bp.route("/script_manager/api/scripts/<int:script_id>", methods=["POST"])
def update_script(script_id: int):
    script = Script.query.get_or_404(script_id)
    if _get_doc_type(script) == "config":
        return jsonify({"ok": False, "error": "Script not found."}), 404
    denial_response = _require_script_editor_json(script)
    if denial_response:
        return denial_response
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
    script.commands = commands
    script.last_modified_by_id = current_user.id
    script.updated_at = datetime.utcnow()

    dynamic_values = payload.get("dynamic_values")
    if dynamic_values is not None:
        comments = _normalize_comments(script.comments)
        comments["dynamic_values"] = _normalize_dynamic_values(dynamic_values)
        script.comments = comments
    comments = _normalize_comments(script.comments)

    approval = _normalize_approval_state(comments.get("approval"))
    has_substantive_change = any(
        key in changes for key in ("name", "description", "category", "status", "commands")
    ) or dynamic_values is not None
    if has_substantive_change:
        script.review_status = "draft"
        script.reviewed_at = None
        script.reviewed_by_id = None
        approval.update(
            {
                "state": "draft",
                "requested_at": None,
                "requested_by_id": None,
                "requested_reviewer_id": None,
                "request_message": None,
                "reviewed_at": None,
                "reviewed_by_id": None,
                "review_message": None,
            }
        )
        comments["approval"] = approval
        script.comments = comments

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
    script = Script.query.get_or_404(script_id)
    if _get_doc_type(script) == "config":
        return jsonify({"ok": False, "error": "Script not found."}), 404
    denial_response = _require_script_editor_json(script)
    if denial_response:
        return denial_response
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


def _format_age_seconds(raw_seconds: object) -> str:
    try:
        seconds = max(0, int(raw_seconds))
    except (TypeError, ValueError):
        return "unknown"
    if seconds < 60:
        return f"{seconds}s"
    minutes, rem_seconds = divmod(seconds, 60)
    if minutes < 60:
        return f"{minutes}m {rem_seconds}s"
    hours, rem_minutes = divmod(minutes, 60)
    if hours < 24:
        return f"{hours}h {rem_minutes}m"
    days, rem_hours = divmod(hours, 24)
    return f"{days}d {rem_hours}h"


def _build_system_errors() -> list[dict[str, object]]:
    now_utc = datetime.utcnow()
    try:
        from yaar.routes.settings import _build_poller_status

        poller_status = _build_poller_status()
        scraper_status = get_polling_status()
    except Exception as exc:
        return [
            {
                "event_type": "system_error",
                "title": "System Error: Poller Status Unavailable",
                "summary": "Unable to read poller runtime state.",
                "details": [f"Status query failed: {exc}"],
                "created_at": now_utc,
            }
        ]

    runtime_status = str(poller_status.get("poller_runtime_status") or "Unknown")
    runtime_detail = str(poller_status.get("poller_runtime_status_detail") or "").strip()
    ping_loop_running = bool(scraper_status.get("ping_loop_running"))
    snmp_loop_running = bool(scraper_status.get("snmp_loop_running"))
    queued_jobs_raw = scraper_status.get("queued_jobs")
    oldest_queue_age_raw = scraper_status.get("queued_oldest_age_seconds")

    try:
        queued_jobs = int(queued_jobs_raw) if queued_jobs_raw is not None else None
    except (TypeError, ValueError):
        queued_jobs = None
    try:
        oldest_queue_age_seconds = (
            int(oldest_queue_age_raw) if oldest_queue_age_raw is not None else None
        )
    except (TypeError, ValueError):
        oldest_queue_age_seconds = None

    snmp_device_count = Device.query.filter(
        Device.alive_check_method.in_(["snmpv2", "snmpv3"])
    ).count()
    if runtime_status != "Offline":
        return []

    details = []
    if runtime_detail:
        details.append(runtime_detail)
    details.append(f"Ping loop running: {'Yes' if ping_loop_running else 'No'}")
    details.append(f"SNMP loop running: {'Yes' if snmp_loop_running else 'No'}")
    details.append(f"SNMP-managed devices: {int(snmp_device_count)}")
    if queued_jobs is not None:
        details.append(f"Queued poll jobs: {queued_jobs}")
    if oldest_queue_age_seconds is not None:
        details.append(
            "Oldest queued job age: "
            f"{_format_age_seconds(oldest_queue_age_seconds)} "
            f"({oldest_queue_age_seconds}s)"
        )

    return [
        {
            "event_type": "system_error",
            "title": "System Error: Poller Offline",
            "summary": "Realtime device health confidence is degraded until poller heartbeats recover.",
            "details": details,
            "created_at": now_utc,
        }
    ]


@bp.route("/notifications", methods=["GET"])
def notifications():
    system_errors = _build_system_errors()
    items = (
        UserNotification.query.filter_by(user_id=current_user.id)
        .order_by(UserNotification.created_at.desc())
        .limit(200)
        .all()
    )
    return render_template(
        "notifications.html",
        system_errors=system_errors,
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
