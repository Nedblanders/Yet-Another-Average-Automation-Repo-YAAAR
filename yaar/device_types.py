from __future__ import annotations

DEVICE_TYPE_OTHER = "Other"
DEVICE_TYPE_TONE_BLACK = "text-dark"

DEVICE_TYPE_CHOICES: list[tuple[str, str]] = [
    ("Router", "Router"),
    ("Switch", "Switch"),
    ("Server", "Server"),
    ("Cloud Device", "Cloud Device"),
    ("Wireless Device", "Wireless Device"),
    ("Mesh Radio", "Mesh Radio"),
    ("Firewall", "Firewall"),
    ("Desktop", "Desktop"),
    ("Laptop", "Laptop"),
    ("Virtual Machine", "Virtual Machine"),
    (DEVICE_TYPE_OTHER, DEVICE_TYPE_OTHER),
]

_DEVICE_TYPE_LOOKUP = {value.lower(): value for value, _label in DEVICE_TYPE_CHOICES}
_DEVICE_TYPE_ALIAS_LOOKUP = {
    "wireless access point": "Wireless Device",
    "wireless client": "Wireless Device",
}

DEVICE_TYPE_ICON_MAP: dict[str, str] = {
    "Router": "bi-router",
    "Switch": "bi-hdd-network",
    "Server": "bi-pc",
    "Cloud Device": "bi-cloud-fill",
    "Wireless Device": "bi-wifi",
    "Mesh Radio": "bi-broadcast-pin",
    "Firewall": "bi-bricks",
    "Desktop": "bi-pc-display",
    "Laptop": "bi-laptop",
    "Virtual Machine": "bi-display",
    DEVICE_TYPE_OTHER: "bi-cpu",
}

def normalize_device_type(value: str | None) -> str:
    if not value:
        return DEVICE_TYPE_OTHER
    cleaned = value.strip()
    if not cleaned:
        return DEVICE_TYPE_OTHER
    lowered = cleaned.lower()
    canonical = _DEVICE_TYPE_LOOKUP.get(lowered)
    if canonical:
        return canonical
    return _DEVICE_TYPE_ALIAS_LOOKUP.get(lowered, DEVICE_TYPE_OTHER)


def get_device_type_icon(value: str | None) -> str:
    normalized = normalize_device_type(value)
    return DEVICE_TYPE_ICON_MAP.get(normalized, DEVICE_TYPE_ICON_MAP[DEVICE_TYPE_OTHER])


def get_device_type_tone(value: str | None) -> str:
    _normalized = normalize_device_type(value)
    return DEVICE_TYPE_TONE_BLACK
