import logging
import os
from functools import lru_cache

from flask import current_app

try:
    from cryptography.fernet import Fernet, InvalidToken
    FERNET_AVAILABLE = True
    FERNET_IMPORT_ERROR: Exception | None = None
except ImportError as exc:  # pragma: no cover - runtime dependency check
    FERNET_AVAILABLE = False
    FERNET_IMPORT_ERROR = exc

    class InvalidToken(Exception):
        """Fallback when cryptography is unavailable."""

logger = logging.getLogger(__name__)


@lru_cache(maxsize=1)
def _get_fernet() -> Fernet:
    if not FERNET_AVAILABLE:
        raise RuntimeError(
            "cryptography is required to store SNMP community strings securely."
        ) from FERNET_IMPORT_ERROR
    key = os.environ.get("YAAR_MASTER_KEY") or current_app.config.get(
        "SNMP_COMMUNITY_KEY"
    )
    if not key:
        raise RuntimeError(
            "Secret encryption key missing. Set YAAR_MASTER_KEY (preferred) or "
            "SNMP_COMMUNITY_KEY."
        )
    key_bytes = key.encode("utf-8") if isinstance(key, str) else key
    return Fernet(key_bytes)


def encrypt_secret(value: str) -> bytes:
    if value is None:
        return b""
    return _get_fernet().encrypt(value.encode("utf-8"))


def decrypt_secret(token: bytes) -> str:
    if not token:
        return ""
    try:
        return _get_fernet().decrypt(token).decode("utf-8")
    except InvalidToken as exc:
        raise ValueError("Unable to decrypt secret value.") from exc
