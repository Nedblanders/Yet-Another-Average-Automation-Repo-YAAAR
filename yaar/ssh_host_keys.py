from __future__ import annotations

import base64
import hashlib
from datetime import datetime

from yaar.models import SshHostKey


def normalize_hostname(hostname: str) -> str:
    return (hostname or "").strip().lower()


def normalize_host_key_input(raw_key: str) -> tuple[str, str] | None:
    raw = (raw_key or "").strip()
    if not raw:
        return None
    parts = raw.split()
    if len(parts) < 2:
        return None
    key_type = parts[0].strip()
    key_data = parts[1].strip()
    if not key_type or not key_data:
        return None
    return key_type, key_data


def compute_sha256_fingerprint(key_data: str) -> str:
    key_data = (key_data or "").strip()
    if not key_data:
        raise ValueError("SSH public key data is required.")
    try:
        padding = "=" * ((4 - len(key_data) % 4) % 4)
        decoded = base64.b64decode(key_data + padding, validate=True)
    except Exception as exc:  # pragma: no cover - strict validation path
        raise ValueError("SSH key data must be valid base64.") from exc
    digest = hashlib.sha256(decoded).digest()
    encoded = base64.b64encode(digest).decode("ascii").rstrip("=")
    return f"SHA256:{encoded}"


def find_approved_host_key(hostname: str, port: int) -> SshHostKey | None:
    normalized_host = normalize_hostname(hostname)
    return (
        SshHostKey.query.filter_by(
            hostname=normalized_host,
            port=int(port),
            status="approved",
        )
        .order_by(SshHostKey.approved_at.desc(), SshHostKey.id.desc())
        .first()
    )


def enroll_host_key(
    *,
    hostname: str,
    port: int,
    key_type: str,
    key_data: str,
    source: str = "manual",
    comment: str | None = None,
) -> tuple[SshHostKey, bool]:
    normalized_host = normalize_hostname(hostname)
    normalized_port = int(port)
    fingerprint = compute_sha256_fingerprint(key_data)
    now = datetime.utcnow()

    existing = (
        SshHostKey.query.filter_by(
            hostname=normalized_host,
            port=normalized_port,
            fingerprint_sha256=fingerprint,
        )
        .order_by(SshHostKey.id.desc())
        .first()
    )
    if existing:
        existing.last_seen_at = now
        if existing.status == "rejected":
            existing.status = "pending"
            existing.rejected_at = None
            existing.rejected_by_id = None
        if comment:
            existing.comment = comment
        return existing, False

    host_key = SshHostKey(
        hostname=normalized_host,
        port=normalized_port,
        key_type=(key_type or "").strip() or "ssh-rsa",
        key_data=(key_data or "").strip(),
        fingerprint_sha256=fingerprint,
        status="pending",
        source=(source or "manual").strip().lower() or "manual",
        comment=(comment or "").strip() or None,
        first_seen_at=now,
        last_seen_at=now,
    )
    return host_key, True


def set_host_key_status(
    *,
    host_key: SshHostKey,
    status: str,
    actor_id: int | None,
    comment: str | None = None,
) -> None:
    now = datetime.utcnow()
    normalized_status = (status or "").strip().lower()
    if normalized_status not in {"approved", "rejected", "pending"}:
        raise ValueError("Unsupported SSH host key status.")

    host_key.status = normalized_status
    host_key.last_seen_at = now
    if comment:
        host_key.comment = comment.strip() or host_key.comment

    if normalized_status == "approved":
        host_key.approved_at = now
        host_key.approved_by_id = actor_id
        host_key.rejected_at = None
        host_key.rejected_by_id = None
        return
    if normalized_status == "rejected":
        host_key.rejected_at = now
        host_key.rejected_by_id = actor_id
        return

    host_key.approved_at = None
    host_key.approved_by_id = None
    host_key.rejected_at = None
    host_key.rejected_by_id = None
