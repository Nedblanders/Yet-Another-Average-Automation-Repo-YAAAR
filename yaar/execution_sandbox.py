from __future__ import annotations

import base64
import json
import time
import uuid
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from typing import Callable, Mapping

import paramiko

from yaar.cisco_script_executor import get_hostname, get_prompt_output, send_cmd


class ExecutionValidationError(ValueError):
    """Raised when an execution payload is invalid."""


class SandboxExecutionError(RuntimeError):
    """Raised when the sandbox runtime fails before execution starts."""


@dataclass(frozen=True)
class ExecutionTarget:
    """Execution target describing the SSH endpoint."""

    host: str
    port: int = 22
    device_id: int | None = None
    hostname: str | None = None
    username: str | None = None
    password: str | None = None
    host_key_type: str | None = None
    host_key_data: str | None = None


@dataclass(frozen=True)
class SandboxExecutionRequest:
    """Normalized request payload for sandbox execution."""

    execution_id: str
    script_name: str
    commands: list[str]
    targets: list[ExecutionTarget]
    requested_by: int | None
    wrapper_name: str = "cisco"
    dry_run_override: bool | None = None
    max_concurrency_override: int | None = None


@dataclass(frozen=True)
class SandboxExecutionResult:
    """Result returned by sandbox execution runtime."""

    ok: bool
    execution_id: str
    runtime: str
    started: bool
    exit_code: int | None
    duration_seconds: float
    stdout: str
    stderr: str
    command_preview: str


ExecutionOutputHandler = Callable[[str, str, ExecutionTarget | None], None]
ExecutionStatusHandler = Callable[[ExecutionTarget, str, str | None], None]


def new_execution_id() -> str:
    """Return a unique identifier for an execution attempt."""
    return f"exec-{uuid.uuid4().hex}"


def normalize_commands(raw_commands: object) -> list[str]:
    """Normalize command input from either a multiline string or list."""
    if isinstance(raw_commands, str):
        candidates = raw_commands.splitlines()
    elif isinstance(raw_commands, list):
        candidates = [str(item) for item in raw_commands]
    else:
        return []
    normalized = [line.strip() for line in candidates if str(line).strip()]
    return normalized


def normalize_targets(raw_targets: object) -> list[ExecutionTarget]:
    """Normalize target list from request payload."""
    if not isinstance(raw_targets, list):
        return []
    normalized: list[ExecutionTarget] = []
    for entry in raw_targets:
        if not isinstance(entry, dict):
            continue
        host = str(entry.get("host") or entry.get("hostname") or "").strip()
        if not host:
            continue
        port_value = entry.get("port", 22)
        try:
            port = int(port_value)
        except (TypeError, ValueError):
            raise ExecutionValidationError("Target port must be an integer.") from None
        if port < 1 or port > 65535:
            raise ExecutionValidationError("Target port must be between 1 and 65535.")
        device_id_value = entry.get("device_id")
        try:
            device_id = int(device_id_value) if device_id_value is not None else None
        except (TypeError, ValueError):
            device_id = None
        username = str(entry.get("username") or "").strip() or None
        password = entry.get("password")
        password_text = str(password) if password is not None else None
        normalized.append(
            ExecutionTarget(
                host=host,
                port=port,
                device_id=device_id,
                hostname=str(entry.get("hostname") or "").strip() or None,
                username=username,
                password=password_text,
                host_key_type=str(entry.get("host_key_type") or "").strip() or None,
                host_key_data=str(entry.get("host_key_data") or "").strip() or None,
            )
        )
    return normalized


def _preview_wrapper_command(
    request: SandboxExecutionRequest,
    *,
    dry_run: bool,
) -> str:
    """Return a human-readable execution preview for wrapper-based execution."""
    wrapper = (request.wrapper_name or "cisco").strip().lower() or "cisco"
    return (
        f"wrapper={wrapper} "
        f"mode={'dry-run' if dry_run else 'production'} "
        f"targets={len(request.targets)} "
        f"commands={len(request.commands)}"
    )


def _safe_emit_output(
    output_handler: ExecutionOutputHandler | None,
    stream_name: str,
    line: str,
    target: ExecutionTarget | None = None,
) -> None:
    if not output_handler:
        return
    try:
        output_handler(stream_name, line, target)
    except Exception:
        return


def _safe_emit_status(
    status_handler: ExecutionStatusHandler | None,
    target: ExecutionTarget,
    status: str,
    message: str | None = None,
) -> None:
    if not status_handler:
        return
    try:
        status_handler(target, status, message)
    except Exception:
        return


def _decode_target_host_key(target: ExecutionTarget) -> tuple[str, paramiko.PKey] | None:
    """Decode an approved host key from target metadata for strict host validation."""
    key_type = (target.host_key_type or "").strip()
    key_data = (target.host_key_data or "").strip()
    if not key_type or not key_data:
        return None
    try:
        padding = "=" * ((4 - len(key_data) % 4) % 4)
        decoded = base64.b64decode(key_data + padding, validate=True)
        parsed = paramiko.PKey.from_type_string(key_type, decoded)
    except Exception:
        return None
    return key_type, parsed


def _is_sensitive_command(command: str) -> bool:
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


def _mask_command_for_output(command: str) -> str:
    if _is_sensitive_command(command):
        return "<redacted>"
    return command


def _run_cisco_wrapper_target(
    *,
    target: ExecutionTarget,
    commands: list[str],
    dry_run: bool,
    require_host_key_approval: bool,
    connect_timeout_seconds: int,
    command_timeout_seconds: int,
    output_handler: ExecutionOutputHandler | None,
    status_handler: ExecutionStatusHandler | None,
) -> dict[str, object]:
    """Execute a single target via a Cisco-style Paramiko shell session."""
    host = (target.host or "").strip()
    port = int(target.port or 22)
    username = (target.username or "").strip()
    password = target.password or ""
    display_host = (target.hostname or host or "unknown").strip()
    command_outputs: list[dict[str, str]] = []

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
    decoded_host_key = _decode_target_host_key(target)
    if require_host_key_approval:
        if not decoded_host_key:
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
        key_type, key_value = decoded_host_key
        host_key_name = host if port == 22 else f"[{host}]:{port}"
        client.get_host_keys().add(host_key_name, key_type, key_value)
        client.set_missing_host_key_policy(paramiko.RejectPolicy())
    else:
        # Host-key approval enforcement disabled: always bypass host-key checks.
        client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        _safe_emit_output(
            output_handler,
            "stdout",
            f"[host-key] validation disabled for {host}:{port}",
            target,
        )
    shell: paramiko.Channel | None = None

    try:
        _safe_emit_status(
            status_handler,
            target,
            "connecting",
            f"Connecting to {host}:{port}.",
        )
        _safe_emit_output(
            output_handler,
            "stdout",
            f"[connect] {host}:{port} as {username}",
            target,
        )
        client.connect(
            host,
            port=port,
            username=username,
            password=password,
            look_for_keys=False,
            allow_agent=False,
            timeout=max(connect_timeout_seconds, 1),
            auth_timeout=max(connect_timeout_seconds, 1),
            banner_timeout=max(connect_timeout_seconds, 1),
        )
        shell = client.invoke_shell(width=180, height=48)
        time.sleep(0.25)

        prompt_output, _ = get_prompt_output(shell, timeout=3)
        prompt_text = prompt_output.decode(errors="ignore").rstrip()
        resolved_hostname = get_hostname(prompt_text) or display_host or host
        _safe_emit_output(
            output_handler,
            "stdout",
            f"[connected] {resolved_hostname} ({host}:{port})",
            target,
        )

        if dry_run:
            message = "Credential validation succeeded."
            _safe_emit_status(
                status_handler,
                target,
                "completed",
                message,
            )
            _safe_emit_output(
                output_handler,
                "stdout",
                f"[dry-run] {resolved_hostname}: credentials verified.",
                target,
            )
            return {
                "ok": True,
                "host": host,
                "port": port,
                "device_id": target.device_id,
                "hostname": resolved_hostname,
                "error": None,
                "commands": command_outputs,
                "message": message,
            }

        _safe_emit_status(
            status_handler,
            target,
            "running",
            (
                f"Executing {len(commands)} command(s)."
                if commands
                else "No commands queued for execution."
            ),
        )
        send_cmd(shell, "terminal length 0", timeout=2)
        for command in commands:
            clean_command = str(command).strip()
            if not clean_command:
                continue
            masked_command = _mask_command_for_output(clean_command)
            _safe_emit_output(
                output_handler,
                "stdout",
                f"[{resolved_hostname}]$ {masked_command}",
                target,
            )
            command_output = send_cmd(
                shell,
                clean_command,
                timeout=max(command_timeout_seconds, 1),
            ) or ""
            command_outputs.append(
                {
                    "command": masked_command,
                    "output": command_output if masked_command != "<redacted>" else "<redacted>",
                }
            )
            rendered_output = command_output.strip()
            if rendered_output:
                for line in rendered_output.splitlines():
                    _safe_emit_output(
                        output_handler,
                        "stdout",
                        f"[{resolved_hostname}] {line}",
                        target,
                    )

        completion_message = (
            "Completed command execution."
            if command_outputs
            else "No commands were executed."
        )
        _safe_emit_status(
            status_handler,
            target,
            "completed",
            completion_message,
        )
        return {
            "ok": True,
            "host": host,
            "port": port,
            "device_id": target.device_id,
            "hostname": resolved_hostname,
            "error": None,
            "commands": command_outputs,
            "message": completion_message,
        }
    except Exception as exc:
        message = str(exc) or exc.__class__.__name__
        _safe_emit_status(
            status_handler,
            target,
            "failed",
            message,
        )
        _safe_emit_output(
            output_handler,
            "stderr",
            f"[{host}:{port}] {message}",
            target,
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
        }
    finally:
        if shell:
            try:
                shell.close()
            except Exception:
                pass
        try:
            client.close()
        except Exception:
            pass


def _run_wrapper_execution(
    request: SandboxExecutionRequest,
    config: Mapping[str, object],
    output_handler: ExecutionOutputHandler | None = None,
    status_handler: ExecutionStatusHandler | None = None,
) -> SandboxExecutionResult:
    """Execute request using wrapper-based SSH runtime."""
    wrapper = (request.wrapper_name or "cisco").strip().lower() or "cisco"
    if wrapper != "cisco":
        raise SandboxExecutionError(
            f"Unsupported script wrapper '{wrapper}'. Only 'cisco' is currently supported."
        )

    dry_run = (
        bool(request.dry_run_override)
        if request.dry_run_override is not None
        else bool(config.get("SCRIPT_SANDBOX_DRY_RUN", True))
    )
    require_host_key_approval = bool(
        config.get("SCRIPT_SANDBOX_REQUIRE_HOST_KEY_APPROVAL", True)
    )
    connect_timeout_seconds = int(
        config.get("SCRIPT_SANDBOX_SSH_CONNECT_TIMEOUT_SECONDS", 8) or 8
    )
    command_timeout_seconds = int(
        config.get("SCRIPT_SANDBOX_SSH_COMMAND_TIMEOUT_SECONDS", 8) or 8
    )
    max_concurrent_targets = int(
        request.max_concurrency_override
        if isinstance(request.max_concurrency_override, int)
        and request.max_concurrency_override > 0
        else config.get("SCRIPT_SANDBOX_SSH_MAX_CONCURRENCY", 4) or 4
    )
    max_workers = max(1, min(max_concurrent_targets, max(len(request.targets), 1)))
    command_preview = _preview_wrapper_command(request, dry_run=dry_run)

    started_at = time.perf_counter()
    results: list[dict[str, object]] = []
    try:
        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            futures = [
                executor.submit(
                    _run_cisco_wrapper_target,
                    target=target,
                    commands=request.commands,
                    dry_run=dry_run,
                    require_host_key_approval=require_host_key_approval,
                    connect_timeout_seconds=connect_timeout_seconds,
                    command_timeout_seconds=command_timeout_seconds,
                    output_handler=output_handler,
                    status_handler=status_handler,
                )
                for target in request.targets
            ]
            for future in futures:
                results.append(future.result())
    except Exception as exc:
        raise SandboxExecutionError(
            f"Wrapper runtime failed before completion: {exc}"
        ) from exc

    elapsed = max(time.perf_counter() - started_at, 0.0)
    successful_targets = sum(1 for item in results if bool(item.get("ok")))
    failed_targets = len(results) - successful_targets
    overall_ok = failed_targets == 0

    summary_lines = [
        (
            f"Dry-run SSH credential validation completed: "
            f"{successful_targets} succeeded, {failed_targets} failed."
        )
        if dry_run
        else (
            f"Cisco wrapper execution completed: "
            f"{successful_targets} succeeded, {failed_targets} failed."
        )
    ]
    stderr_lines: list[str] = []
    for item in results:
        host = str(item.get("host") or "unknown")
        port = int(item.get("port") or 22)
        hostname = str(item.get("hostname") or host)
        if bool(item.get("ok")):
            summary_lines.append(f"[ok] {hostname} ({host}:{port})")
            continue
        error = str(item.get("error") or "unknown failure")
        summary_lines.append(f"[failed] {hostname} ({host}:{port})")
        stderr_lines.append(f"{host}:{port} {error}")

    summary_payload = {
        "execution_id": request.execution_id,
        "script_name": request.script_name,
        "wrapper": wrapper,
        "dry_run": dry_run,
        "target_count": len(request.targets),
        "command_count": len(request.commands),
        "successful_targets": successful_targets,
        "failed_targets": failed_targets,
        "targets": results,
    }
    summary_lines.append("__YAAR_RESULT__=" + json.dumps(summary_payload, sort_keys=True))

    return SandboxExecutionResult(
        ok=overall_ok,
        execution_id=request.execution_id,
        runtime=f"wrapper:{wrapper}",
        started=True,
        exit_code=0 if overall_ok else 1,
        duration_seconds=elapsed,
        stdout="\n".join(summary_lines),
        stderr="\n".join(stderr_lines),
        command_preview=command_preview,
    )


def launch_sandbox_execution(
    request: SandboxExecutionRequest,
    config: Mapping[str, object],
    output_handler: ExecutionOutputHandler | None = None,
    status_handler: ExecutionStatusHandler | None = None,
) -> SandboxExecutionResult:
    """Launch wrapper-based SSH execution (Cisco default)."""
    runtime = str(config.get("SCRIPT_SANDBOX_RUNTIME", "wrapper")).strip().lower()
    if runtime not in {"wrapper", "docker"}:
        raise SandboxExecutionError(
            f"Unsupported sandbox runtime '{runtime}'. Expected 'wrapper' or 'docker'."
        )
    # Docker mode is accepted for backward compatibility, but script execution now
    # uses wrapper runtimes so dry-run can validate live SSH credentials per target.
    return _run_wrapper_execution(
        request,
        config,
        output_handler=output_handler,
        status_handler=status_handler,
    )
