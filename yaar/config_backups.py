from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass
from typing import Iterable


ANSI_ESCAPE_RE = re.compile(r"\x1B\[[0-?]*[ -/]*[@-~]")
PROMPT_LINE_RE = re.compile(r"^[A-Za-z0-9_.:@/\-\[\]{}() ]+[>#%] ?$")


@dataclass(frozen=True)
class ConfigBackupSource:
    name: str
    label: str
    command: str


@dataclass(frozen=True)
class ConfigBackupProfile:
    slug: str
    label: str
    wrapper_name: str
    sources: tuple[ConfigBackupSource, ...]
    preferred_source_names: tuple[str, ...]
    match_tokens: tuple[str, ...]

    @property
    def sources_by_name(self) -> dict[str, ConfigBackupSource]:
        return {source.name: source for source in self.sources}


SUPPORTED_CONFIG_BACKUP_PROFILES: tuple[ConfigBackupProfile, ...] = (
    ConfigBackupProfile(
        slug="cisco",
        label="Cisco IOS/NX-OS",
        wrapper_name="cisco",
        sources=(
            ConfigBackupSource(
                name="running",
                label="Running configuration",
                command="show running-config",
            ),
            ConfigBackupSource(
                name="startup",
                label="Startup configuration",
                command="show startup-config",
            ),
        ),
        preferred_source_names=("running",),
        match_tokens=("cisco", "ios-xe", "ios xe", "ios xr", "ios-xr", "nx-os", "nxos"),
    ),
    ConfigBackupProfile(
        slug="arista",
        label="Arista EOS",
        wrapper_name="arista",
        sources=(
            ConfigBackupSource(
                name="running",
                label="Running configuration",
                command="show running-config",
            ),
            ConfigBackupSource(
                name="startup",
                label="Startup configuration",
                command="show startup-config",
            ),
        ),
        preferred_source_names=("running",),
        match_tokens=("arista",),
    ),
    ConfigBackupProfile(
        slug="junos",
        label="Juniper Junos",
        wrapper_name="junos",
        sources=(
            ConfigBackupSource(
                name="active",
                label="Active committed configuration",
                command="show configuration | display set | no-more",
            ),
        ),
        preferred_source_names=("active",),
        match_tokens=("juniper", "junos"),
    ),
)


def supported_backup_scopes() -> tuple[str, str]:
    return ("preferred", "all_supported")


def resolve_config_backup_profile(device: object) -> ConfigBackupProfile | None:
    candidates = (
        getattr(device, "manufacturer", None),
        getattr(device, "model", None),
        getattr(device, "system_description", None),
    )
    normalized_candidates = [
        str(value or "").strip().lower()
        for value in candidates
        if str(value or "").strip()
    ]
    if not normalized_candidates:
        return None
    for profile in SUPPORTED_CONFIG_BACKUP_PROFILES:
        for candidate in normalized_candidates:
            if any(token in candidate for token in profile.match_tokens):
                return profile
    return None


def selected_sources_for_scope(
    profile: ConfigBackupProfile,
    scope: str,
) -> tuple[ConfigBackupSource, ...]:
    normalized_scope = str(scope or "preferred").strip().lower() or "preferred"
    if normalized_scope == "all_supported":
        return profile.sources
    return tuple(
        profile.sources_by_name[name]
        for name in profile.preferred_source_names
        if name in profile.sources_by_name
    )


def source_labels(profile: ConfigBackupProfile) -> list[str]:
    return [source.label for source in profile.sources]


def normalize_captured_config(raw_output: str, *, command: str) -> str:
    text = ANSI_ESCAPE_RE.sub("", str(raw_output or ""))
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    lines = [line.rstrip() for line in text.split("\n")]
    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and not lines[-1].strip():
        lines.pop()

    normalized_command = _normalize_whitespace(command).lower()
    if lines and _line_matches_command(lines[0], normalized_command):
        lines.pop(0)
    if lines and _looks_like_prompt(lines[-1]):
        lines.pop()
    while lines and not lines[-1].strip():
        lines.pop()
    return "\n".join(lines).strip()


def config_text_sha256(text: str) -> str:
    return hashlib.sha256(str(text or "").encode("utf-8")).hexdigest()


def render_backup_filename(*, hostname: str, source_name: str, collected_at: object) -> str:
    raw_hostname = str(hostname or "device").strip() or "device"
    safe_hostname = "".join(
        character if character.isalnum() or character in {"-", "_", "."} else "-"
        for character in raw_hostname
    ).strip("-")
    timestamp = str(collected_at or "").replace(":", "").replace(" ", "_")
    timestamp = timestamp.replace("+", "").replace("-", "")
    return f"{safe_hostname or 'device'}-{source_name}-{timestamp[:15] or 'backup'}.txt"


def _normalize_whitespace(text: str) -> str:
    return " ".join(str(text or "").strip().split())


def _line_matches_command(line: str, normalized_command: str) -> bool:
    candidate = _normalize_whitespace(line).lower()
    if candidate == normalized_command:
        return True
    if candidate.endswith(normalized_command):
        prefix = candidate[: -len(normalized_command)].rstrip()
        return prefix.endswith((">", "#", "%"))
    return False


def _looks_like_prompt(line: str) -> bool:
    stripped = str(line or "").strip()
    if not stripped:
        return False
    return bool(PROMPT_LINE_RE.fullmatch(stripped))


def build_group_key(
    *,
    wrapper_name: str,
    commands: Iterable[str],
) -> tuple[str, tuple[str, ...]]:
    return (
        str(wrapper_name or "cisco").strip().lower() or "cisco",
        tuple(str(command or "").strip() for command in commands if str(command or "").strip()),
    )
