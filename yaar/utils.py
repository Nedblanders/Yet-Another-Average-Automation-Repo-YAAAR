from __future__ import annotations

from pathlib import Path
from urllib.parse import urljoin, urlparse

from flask import current_app, request, url_for

DEFAULT_PROFILE_IMAGE = "IMG/profiles/CapnCoder.png"
FALLBACK_PROFILE_IMAGE = "IMG/CapnCoder.png"


def _static_file_exists(relative_path: str) -> bool:
    static_folder = current_app.static_folder
    if not static_folder:
        return False
    return (Path(static_folder) / relative_path).exists()


def resolve_profile_image_path(value: str | None) -> str:
    if value:
        candidate = value.lstrip("/")
    else:
        candidate = DEFAULT_PROFILE_IMAGE
    if not _static_file_exists(candidate):
        candidate = FALLBACK_PROFILE_IMAGE
    return candidate


def profile_image_url(value: str | None) -> str:
    return url_for("static", filename=resolve_profile_image_path(value))


def _needs_admin_setup() -> bool:
    from yaar.models import User

    return User.query.filter_by(is_admin=True).first() is None


def _is_safe_url(target: str) -> bool:
    if not target:
        return False
    ref_url = urlparse(request.host_url)
    test_url = urlparse(urljoin(request.host_url, target))
    return (
        test_url.scheme in ("http", "https")
        and ref_url.netloc == test_url.netloc
    )
