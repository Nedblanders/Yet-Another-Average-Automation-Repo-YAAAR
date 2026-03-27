from __future__ import annotations

import base64
import json
import socket
import sys
import time
import uuid
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any

import paramiko


EVENT_PREFIX = "__YAAR_EVENT__="
OUTPUT_PREFIX = "__YAAR_OUTPUT__="
STATUS_PREFIX = "__YAAR_STATUS__="
RESULT_PREFIX = "__YAAR_RESULT__="

SUPPORTED_WRAPPERS: dict[str, dict[str, tuple[str, ...]]] = {
    "cisco": {"pager_commands": ("terminal length 0",)},
    "arista": {"pager_commands": ("terminal length 0",)},
    "junos": {"pager_commands": ()},
}


@dataclass(frozen=True)
class ExecutionTarget:
    host: str
    port: int = 22
    device_id: int | None = None
    hostname: str | None = None
    username: str | None = None
    password: str | None = None
    host_key_type: str | None = None
    host_key_data: str | None = None


@dataclass(frozen=True)
class SandboxRequest:
    execution_id: str
    script_name: str
    commands: list[str]
    targets: list[ExecutionTarget]
    requested_by: int | None
    wrapper_name: str = "cisco"
    dry_run: bool = True
    max_concurrency: int = 4
    require_host_key_approval: bool = True
    connect_timeout_seconds: int = 8
    command_timeout_seconds: int = 8


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def emit(prefix: str, payload: dict[str, Any]) -> None:
    sys.stdout.write(prefix + json.dumps(payload, sort_keys=True) + "\n")
    sys.stdout.flush()


def emit_output(
    *,
    execution_id: str,
    stream: str,
    line: str,
    target: ExecutionTarget | None = None,
) -> None:
    emit(
        OUTPUT_PREFIX,
        {
            "execution_id": execution_id,
            "stream": stream,
            "line": line,
            "device_id": target.device_id if target else None,
            "hostname": target.hostname if target else None,
            "host": target.host if target else None,
            "port": target.port if target else None,
            "timestamp": utc_now(),
        },
    )


def emit_status(
    *,
    execution_id: str,
    target: ExecutionTarget,
    status: str,
    message: str | None = None,
) -> None:
    emit(
        STATUS_PREFIX,
        {
            "execution_id": execution_id,
            "device_id": target.device_id,
            "hostname": target.hostname,
            "host": target.host,
            "port": target.port,
            "status": status,
            "message": message or "",
            "timestamp": utc_now(),
        },
    )


def normalize_commands(raw_commands: object) -> list[str]:
    if isinstance(raw_commands, str):
        items = raw_commands.splitlines()
    elif isinstance(raw_commands, list):
        items = [str(item) for item in raw_commands]
    else:
        return []
    return [str(item).strip() for item in items if str(item).strip()]


def normalize_targets(raw_targets: object) -> list[ExecutionTarget]:
    if not isinstance(raw_targets, list):
        return []
    targets: list[ExecutionTarget] = []
    for item in raw_targets:
        if not isinstance(item, dict):
            continue
        host = str(item.get("host") or item.get("hostname") or "").strip()
        if not host:
            continue
        try:
            port = int(item.get("port", 22))
        except (TypeError, ValueError) as exc:
            raise ValueError("Target port must be an integer.") from exc
        if port < 1 or port > 65535:
            raise ValueError("Target port must be between 1 and 65535.")
        try:
            device_id = int(item.get("device_id")) if item.get("device_id") is not None else None
        except (TypeError, ValueError):
            device_id = None
        targets.append(
            ExecutionTarget(
                host=host,
                port=port,
                device_id=device_id,
                hostname=str(item.get("hostname") or "").strip() or None,
                username=str(item.get("username") or "").strip() or None,
                password=str(item.get("password")) if item.get("password") is not None else None,
                host_key_type=str(item.get("host_key_type") or "").strip() or None,
                host_key_data=str(item.get("host_key_data") or "").strip() or None,
            )
        )
    return targets


def decode_host_key(target: ExecutionTarget) -> tuple[str, paramiko.PKey] | None:
    key_type = (target.host_key_type or "").strip()
    key_data = (target.host_key_data or "").strip()
    if not key_type or not key_data:
        return None
    padding = "=" * ((4 - len(key_data) % 4) % 4)
    decoded = base64.b64decode(key_data + padding, validate=True)
    return key_type, paramiko.PKey.from_type_string(key_type, decoded)


def has_supplied_host_key(target: ExecutionTarget) -> bool:
    return bool((target.host_key_type or "").strip() and (target.host_key_data or "").strip())


def is_sensitive_command(command: str) -> bool:
    lowered = (command or "").strip().lower()
    if not lowered:
        return False
    return any(
        token in lowered
        for token in (
            " password ",
            " secret ",
            " key-string ",
            "username ",
            "snmp-server user ",
        )
    )


def mask_command(command: str) -> str:
    return "<redacted>" if is_sensitive_command(command) else command


def render_command_output_lines(
    hostname: str,
    masked_command: str,
    command_output: str,
) -> list[str]:
    rendered_output = str(command_output or "").strip()
    if not rendered_output:
        return []
    if masked_command == "<redacted>":
        return [f"[{hostname}] <redacted output suppressed>"]
    return [f"[{hostname}] {line}" for line in rendered_output.splitlines()]


def build_prompt_map() -> dict[bytes, str]:
    endings: dict[bytes, str] = {
        b">": "USER_EXEC",
        b"#": "PRIV_EXEC",
    }
    suffixes = (
        "-ip-access-list",
        "-ipv6-access-list",
        "-mac-access-list",
        "-control-plane",
        "-policy-map",
        "-class-map",
        "-route-map",
        "-prefix-list",
        "-etherchannel",
        "-port-channel",
        "-mcast-routing",
        "-router-ospfv3",
        "-router-ospf",
        "-router-eigrp",
        "-router-isis",
        "-router-bgp",
        "-router-rip",
        "-router-pim",
        "-router-ldp",
        "-router-msdp",
        "-router-vrf",
        "-router-af",
        "-router",
        "-if-range",
        "-if-ipv6",
        "-if-l2trans",
        "-subif",
        "-if",
        "-line-vty",
        "-line-con",
        "-line-aux",
        "-line",
        "-vtp",
        "-telephony",
        "-spanning-tree",
        "-template",
        "-monitor",
        "-voice",
        "-vlan",
        "-mst",
        "-aaa",
        "-snmp-server",
        "-logging",
        "-keychain",
        "-crypto",
        "-l2vpn",
        "-evpn",
        "-dot1x",
        "-ip",
        "-ipv6",
        "",
    )
    for suffix in sorted(suffixes, key=len, reverse=True):
        ending = f"(config{suffix})#".encode()
        endings[ending] = f"{suffix.lstrip('-').replace('-', '_').upper() if suffix else 'GLOBAL'}_CONFIG"
    return endings


PROMPT_ENDINGS = build_prompt_map()


def get_prompt_output(shell: paramiko.Channel, timeout: int = 5) -> tuple[bytes, str | None]:
    deadline = time.time() + timeout
    data = b""
    prompt_level: str | None = None
    while time.time() < deadline:
        while shell.recv_ready():
            data += shell.recv(65535)
        stripped = data.strip()
        if stripped.endswith(tuple(PROMPT_ENDINGS.keys())):
            for ending, level in PROMPT_ENDINGS.items():
                if stripped.endswith(ending):
                    prompt_level = level
                    break
            break
        time.sleep(0.1)
    return data, prompt_level


def get_hostname(prompt_output: str) -> str:
    for line in prompt_output.splitlines():
        stripped = line.strip()
        for ending in PROMPT_ENDINGS.keys():
            ending_text = ending.decode()
            if stripped.endswith(ending_text):
                return stripped[: -len(ending_text)].strip()
    return ""


def send_cmd(shell: paramiko.Channel, command: str, timeout: int = 5) -> str:
    shell.send((command + "\n").encode())
    output, _ = get_prompt_output(shell, timeout=timeout)
    return output.decode(errors="ignore").replace("\r\n", "\n").strip()


def fetch_remote_host_key(host: str, port: int, timeout_seconds: int) -> tuple[str, str]:
    sock: socket.socket | None = None
    transport: paramiko.Transport | None = None
    try:
        sock = socket.create_connection((host, port), timeout=max(timeout_seconds, 1))
        transport = paramiko.Transport(sock)
        transport.start_client(timeout=max(timeout_seconds, 1))
        remote_key = transport.get_remote_server_key()
        if not remote_key:
            raise ValueError("Remote server did not present an SSH host key.")
        return str(remote_key.get_name()), str(remote_key.get_base64())
    finally:
        if transport is not None:
            try:
                transport.close()
            except Exception:
                pass
        if sock is not None:
            try:
                sock.close()
            except Exception:
                pass


def run_target(
    request: SandboxRequest,
    target: ExecutionTarget,
) -> dict[str, Any]:
    wrapper = (request.wrapper_name or "cisco").strip().lower() or "cisco"
    wrapper_config = SUPPORTED_WRAPPERS.get(wrapper, SUPPORTED_WRAPPERS["cisco"])
    host = target.host.strip()
    port = int(target.port or 22)
    username = (target.username or "").strip()
    password = target.password or ""
    display_host = (target.hostname or host or "unknown").strip()
    command_outputs: list[dict[str, str]] = []

    emit_status(
        execution_id=request.execution_id,
        target=target,
        status="connecting",
        message=f"Connecting to {host}:{port}.",
    )
    emit_output(
        execution_id=request.execution_id,
        stream="stdout",
        line=f"[connect] {host}:{port} as {username}",
        target=target,
    )

    if not host:
        return {
            "ok": False,
            "host": host,
            "port": port,
            "device_id": target.device_id,
            "hostname": display_host,
            "error": "Target host is required.",
            "commands": command_outputs,
            "message": "Validation failed before execution.",
        }
    if not username or not password:
        return {
            "ok": False,
            "host": host,
            "port": port,
            "device_id": target.device_id,
            "hostname": display_host,
            "error": "SSH username and password are required for this target.",
            "commands": command_outputs,
            "message": "Credential validation failed.",
        }

    client = paramiko.SSHClient()
    learned_host_key: dict[str, str] | None = None
    try:
        if request.require_host_key_approval:
            decoded = decode_host_key(target)
            if not decoded:
                return {
                    "ok": False,
                    "host": host,
                    "port": port,
                    "device_id": target.device_id,
                    "hostname": display_host,
                    "error": "Approved SSH host key is required for execution.",
                    "commands": command_outputs,
                    "message": "Host key validation failed.",
                }
            key_type, key_value = decoded
            key_name = host if port == 22 else f"[{host}]:{port}"
            client.get_host_keys().add(key_name, key_type, key_value)
            client.set_missing_host_key_policy(paramiko.RejectPolicy())
        else:
            client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
            if not has_supplied_host_key(target):
                try:
                    learned_type, learned_data = fetch_remote_host_key(host, port, request.connect_timeout_seconds)
                    learned_host_key = {"key_type": learned_type, "key_data": learned_data}
                except Exception:
                    learned_host_key = None
            emit_output(
                execution_id=request.execution_id,
                stream="stdout",
                line=f"[host-key] validation disabled for {host}:{port}",
                target=target,
            )

        client.connect(
            host,
            port=port,
            username=username,
            password=password,
            look_for_keys=False,
            allow_agent=False,
            timeout=max(request.connect_timeout_seconds, 1),
            auth_timeout=max(request.connect_timeout_seconds, 1),
            banner_timeout=max(request.connect_timeout_seconds, 1),
        )
        shell = client.invoke_shell(width=180, height=48)
        try:
            time.sleep(0.25)
            prompt_output, _ = get_prompt_output(shell, timeout=3)
            prompt_text = prompt_output.decode(errors="ignore").rstrip()
            resolved_hostname = get_hostname(prompt_text) or display_host or host
            emit_output(
                execution_id=request.execution_id,
                stream="stdout",
                line=f"[connected] {resolved_hostname} ({host}:{port})",
                target=target,
            )

            if request.dry_run:
                emit_status(
                    execution_id=request.execution_id,
                    target=target,
                    status="completed",
                    message="Credential validation succeeded.",
                )
                emit_output(
                    execution_id=request.execution_id,
                    stream="stdout",
                    line=f"[dry-run] {resolved_hostname}: credentials verified.",
                    target=target,
                )
                return {
                    "ok": True,
                    "host": host,
                    "port": port,
                    "device_id": target.device_id,
                    "hostname": resolved_hostname,
                    "error": None,
                    "commands": command_outputs,
                    "message": "Credential validation succeeded.",
                    "learned_host_key": learned_host_key,
                }

            emit_status(
                execution_id=request.execution_id,
                target=target,
                status="running",
                message=(
                    f"Executing {len(request.commands)} command(s)."
                    if request.commands
                    else "No commands queued for execution."
                ),
            )
            for pager_command in wrapper_config.get("pager_commands", ()):
                send_cmd(shell, pager_command, timeout=2)
            for command in request.commands:
                clean_command = str(command).strip()
                if not clean_command:
                    continue
                masked_command = mask_command(clean_command)
                emit_output(
                    execution_id=request.execution_id,
                    stream="stdout",
                    line=f"[{resolved_hostname}]$ {masked_command}",
                    target=target,
                )
                command_output = send_cmd(shell, clean_command, timeout=max(request.command_timeout_seconds, 1)) or ""
                command_outputs.append(
                    {
                        "command": masked_command,
                        "output": command_output if masked_command != "<redacted>" else "<redacted>",
                    }
                )
                for line in render_command_output_lines(
                    resolved_hostname,
                    masked_command,
                    command_output,
                ):
                    emit_output(
                        execution_id=request.execution_id,
                        stream="stdout",
                        line=line,
                        target=target,
                    )

            emit_status(
                execution_id=request.execution_id,
                target=target,
                status="completed",
                message=(
                    "Completed command execution."
                    if command_outputs
                    else "No commands were executed."
                ),
            )
            return {
                "ok": True,
                "host": host,
                "port": port,
                "device_id": target.device_id,
                "hostname": resolved_hostname,
                "error": None,
                "commands": command_outputs,
                "message": "Completed command execution.",
                "learned_host_key": learned_host_key,
            }
        finally:
            try:
                shell.close()
            except Exception:
                pass
    except Exception as exc:
        message = str(exc) or exc.__class__.__name__
        emit_status(
            execution_id=request.execution_id,
            target=target,
            status="failed",
            message=message,
        )
        emit_output(
            execution_id=request.execution_id,
            stream="stderr",
            line=f"[{host}:{port}] {message}",
            target=target,
        )
        return {
            "ok": False,
            "host": host,
            "port": port,
            "device_id": target.device_id,
            "hostname": display_host,
            "error": message,
            "commands": command_outputs,
            "message": "Connection or execution failed.",
            "learned_host_key": learned_host_key,
        }
    finally:
        try:
            client.close()
        except Exception:
            pass


def execute_request(request: SandboxRequest) -> dict[str, Any]:
    wrapper = (request.wrapper_name or "cisco").strip().lower() or "cisco"
    if wrapper not in SUPPORTED_WRAPPERS:
        raise ValueError(
            "Unsupported script wrapper "
            f"'{wrapper}'. Supported wrappers: {', '.join(sorted(SUPPORTED_WRAPPERS))}."
        )

    if not request.targets:
        raise ValueError("At least one target is required.")
    if not request.commands and not request.dry_run:
        raise ValueError("Selected script has no executable commands.")

    emit(
        EVENT_PREFIX,
        {
            "execution_id": request.execution_id,
            "event_type": "sandbox_started",
            "script_name": request.script_name,
            "wrapper": wrapper,
            "dry_run": request.dry_run,
            "target_count": len(request.targets),
            "command_count": len(request.commands),
            "timestamp": utc_now(),
        },
    )

    max_workers = max(1, min(int(request.max_concurrency or 1), len(request.targets)))
    started_at = time.perf_counter()
    results: list[dict[str, Any]] = []

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = [executor.submit(run_target, request, target) for target in request.targets]
        for future in futures:
            results.append(future.result())

    elapsed = max(time.perf_counter() - started_at, 0.0)
    successful_targets = sum(1 for item in results if bool(item.get("ok")))
    failed_targets = len(results) - successful_targets
    overall_ok = failed_targets == 0

    stdout_lines: list[str] = []
    stderr_lines: list[str] = []
    stdout_lines.append(
        (
            f"Dry-run SSH credential validation completed: {successful_targets} succeeded, {failed_targets} failed."
            if request.dry_run
            else (
                f"{wrapper.title()} Docker sandbox execution completed: "
                f"{successful_targets} succeeded, {failed_targets} failed."
            )
        )
    )
    for item in results:
        host = str(item.get("host") or "unknown")
        port = int(item.get("port") or 22)
        hostname = str(item.get("hostname") or host)
        if bool(item.get("ok")):
            stdout_lines.append(f"[ok] {hostname} ({host}:{port})")
        else:
            stdout_lines.append(f"[failed] {hostname} ({host}:{port})")
            stderr_lines.append(f"{host}:{port} {item.get('error') or 'unknown failure'}")

    summary_payload = {
        "execution_id": request.execution_id,
        "script_name": request.script_name,
        "wrapper": wrapper,
        "runtime": f"docker:{wrapper}",
        "dry_run": request.dry_run,
        "target_count": len(request.targets),
        "command_count": len(request.commands),
        "successful_targets": successful_targets,
        "failed_targets": failed_targets,
        "targets": results,
    }

    stdout_lines.append("__YAAR_RESULT__=" + json.dumps(summary_payload, sort_keys=True))
    emit(
        EVENT_PREFIX,
        {
            "execution_id": request.execution_id,
            "event_type": "sandbox_completed",
            "ok": overall_ok,
            "successful_targets": successful_targets,
            "failed_targets": failed_targets,
            "timestamp": utc_now(),
        },
    )
    return {
        "ok": overall_ok,
        "execution_id": request.execution_id,
        "runtime": f"docker:{wrapper}",
        "started": True,
        "exit_code": 0 if overall_ok else 1,
        "duration_seconds": elapsed,
        "stdout": "\n".join(stdout_lines),
        "stderr": "\n".join(stderr_lines),
        "command_preview": (
            f"docker:{wrapper} mode={'dry-run' if request.dry_run else 'production'} "
            f"targets={len(request.targets)} commands={len(request.commands)}"
        ),
        "successful_targets": successful_targets,
        "failed_targets": failed_targets,
        "targets": results,
    }


def normalize_request(payload: dict[str, Any]) -> SandboxRequest:
    execution_id = str(payload.get("execution_id") or f"exec-{uuid.uuid4().hex}")
    script_name = str(payload.get("script_name") or "Unknown script").strip() or "Unknown script"
    commands = normalize_commands(payload.get("commands"))
    targets = normalize_targets(payload.get("targets"))
    wrapper = str(payload.get("wrapper_name") or payload.get("wrapper") or "cisco").strip().lower() or "cisco"
    dry_run_value = payload.get("dry_run_override", payload.get("dry_run", True))
    max_concurrency_value = payload.get("max_concurrency_override", payload.get("max_concurrency", 4))
    require_host_key_approval = bool(payload.get("require_host_key_approval", True))
    try:
        max_concurrency = int(max_concurrency_value)
    except (TypeError, ValueError):
        max_concurrency = 4
    try:
        connect_timeout_seconds = int(payload.get("connect_timeout_seconds", 8))
    except (TypeError, ValueError):
        connect_timeout_seconds = 8
    try:
        command_timeout_seconds = int(payload.get("command_timeout_seconds", 8))
    except (TypeError, ValueError):
        command_timeout_seconds = 8
    return SandboxRequest(
        execution_id=execution_id,
        script_name=script_name,
        commands=commands,
        targets=targets,
        requested_by=payload.get("requested_by"),
        wrapper_name=wrapper,
        dry_run=bool(dry_run_value),
        max_concurrency=max(1, max_concurrency),
        require_host_key_approval=require_host_key_approval,
        connect_timeout_seconds=max(1, connect_timeout_seconds),
        command_timeout_seconds=max(1, command_timeout_seconds),
    )


def main() -> int:
    raw = sys.stdin.read()
    try:
        payload = json.loads(raw) if raw.strip() else {}
        if not isinstance(payload, dict):
            raise ValueError("Request payload must be a JSON object.")
        request = normalize_request(payload)
        result = execute_request(request)
    except Exception as exc:
        message = str(exc) or exc.__class__.__name__
        result = {
            "ok": False,
            "execution_id": None,
            "runtime": "docker:cisco",
            "started": False,
            "exit_code": 1,
            "duration_seconds": 0.0,
            "stdout": "",
            "stderr": message,
            "command_preview": "",
            "error": message,
        }
    emit(RESULT_PREFIX, result)
    return 0 if result.get("ok") else 1


if __name__ == "__main__":
    raise SystemExit(main())
