from __future__ import annotations

import json
import subprocess
import threading
import time
import uuid
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Mapping, TextIO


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

SUPPORTED_SANDBOX_RUNTIMES = frozenset({"docker", "wrapper"})
EVENT_MARKER_PREFIX = "__YAAR_EVENT__="
OUTPUT_MARKER_PREFIX = "__YAAR_OUTPUT__="
STATUS_MARKER_PREFIX = "__YAAR_STATUS__="
RESULT_MARKER_PREFIX = "__YAAR_RESULT__="
_DEFAULT_SANDBOX_IMAGE = "yaar-script-sandbox:latest"
_DEFAULT_NETWORK_MODE = "bridge"
_SANDBOX_IMAGE_BUILD_LOCK = threading.Lock()
SUPPORTED_DOCKER_WRAPPERS = frozenset({"cisco", "arista", "junos"})


def new_execution_id() -> str:
    """Return a unique identifier for an execution attempt."""
    return f"exec-{uuid.uuid4().hex}"


def configured_sandbox_runtime(raw_runtime: object) -> str:
    """Return the configured sandbox runtime name."""
    runtime = str(raw_runtime or "docker").strip().lower() or "docker"
    if runtime not in SUPPORTED_SANDBOX_RUNTIMES:
        raise SandboxExecutionError(
            f"Unsupported sandbox runtime '{runtime}'. Expected 'docker' or 'wrapper'."
        )
    return runtime


def effective_sandbox_runtime(*, wrapper_name: str = "cisco") -> str:
    """Return the effective runtime label used for execution."""
    wrapper = str(wrapper_name or "cisco").strip().lower() or "cisco"
    return f"docker:{wrapper}"


def configured_runtime_alias_note(configured_runtime: str) -> str | None:
    """Describe runtime alias behavior when configuration does not change execution."""
    if configured_runtime != "wrapper":
        return None
    return (
        "Configured runtime 'wrapper' is a deprecated alias and now executes via "
        "the Docker sandbox runtime."
    )


def sandbox_image_reference(config: Mapping[str, object]) -> str:
    """Return the Docker image reference used for sandbox execution."""
    image = str(config.get("SCRIPT_SANDBOX_IMAGE", _DEFAULT_SANDBOX_IMAGE)).strip()
    return image or _DEFAULT_SANDBOX_IMAGE


def sandbox_network_mode(config: Mapping[str, object]) -> str:
    """Return the Docker network mode required for sandbox execution."""
    network_mode = str(
        config.get("SCRIPT_SANDBOX_NETWORK_MODE", _DEFAULT_NETWORK_MODE)
    ).strip().lower()
    if not network_mode:
        network_mode = _DEFAULT_NETWORK_MODE
    if network_mode == "none":
        raise SandboxExecutionError(
            "SCRIPT_SANDBOX_NETWORK_MODE='none' blocks SSH reachability from the "
            "Docker sandbox. Use 'bridge' or another reachable Docker network."
        )
    return network_mode


def sandbox_dockerfile_path() -> Path:
    """Return the local Dockerfile used to build the sandbox image."""
    return Path(__file__).resolve().parents[1] / "Dockerfile.script-sandbox"


def describe_sandbox_runtime(
    config: Mapping[str, object],
    *,
    timeout_seconds: int = 2,
) -> tuple[bool, str, str, str]:
    """Return runtime health for launcher status views."""
    configured_runtime = configured_sandbox_runtime(
        config.get("SCRIPT_SANDBOX_RUNTIME", "docker")
    )
    runtime_name = effective_sandbox_runtime()
    alias_note = configured_runtime_alias_note(configured_runtime)
    image_ref = sandbox_image_reference(config)

    try:
        sandbox_network_mode(config)
    except SandboxExecutionError as exc:
        return False, str(exc), runtime_name, configured_runtime

    try:
        result = subprocess.run(
            ["docker", "version", "--format", "{{.Server.Version}}"],
            capture_output=True,
            text=True,
            check=False,
            timeout=max(timeout_seconds, 1),
        )
    except FileNotFoundError:
        return False, "Docker CLI is not available.", runtime_name, configured_runtime
    except subprocess.TimeoutExpired:
        return False, "Docker runtime check timed out.", runtime_name, configured_runtime

    if result.returncode != 0:
        return (
            False,
            _render_process_error(result, "Docker daemon not reachable."),
            runtime_name,
            configured_runtime,
        )

    if _docker_image_exists(image_ref, timeout_seconds=max(timeout_seconds, 1)):
        message = f"Ready. Image {image_ref} is available."
    else:
        dockerfile = sandbox_dockerfile_path()
        if not dockerfile.exists():
            return (
                False,
                (
                    f"Sandbox image {image_ref} is not available and "
                    f"{dockerfile.name} was not found."
                ),
                runtime_name,
                configured_runtime,
            )
        message = (
            f"Ready. Image {image_ref} will be built from {dockerfile.name} "
            "on first execution."
        )

    if alias_note:
        message = f"{message} {alias_note}"
    return True, message, runtime_name, configured_runtime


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


def _coerce_int(value: object, default: int, *, minimum: int = 1) -> int:
    try:
        parsed = int(value)
    except (TypeError, ValueError):
        parsed = default
    return max(parsed, minimum)


def _coerce_float(value: object, default: float, *, minimum: float = 0.0) -> float:
    try:
        parsed = float(value)
    except (TypeError, ValueError):
        parsed = default
    return max(parsed, minimum)


def _render_process_error(result: subprocess.CompletedProcess[str], fallback: str) -> str:
    rendered = (result.stderr or "").strip() or (result.stdout or "").strip()
    return rendered or fallback


def _docker_image_exists(image_ref: str, *, timeout_seconds: int = 5) -> bool:
    if not image_ref:
        return False
    try:
        result = subprocess.run(
            ["docker", "image", "inspect", image_ref],
            capture_output=True,
            text=True,
            check=False,
            timeout=max(timeout_seconds, 1),
        )
    except (FileNotFoundError, subprocess.TimeoutExpired):
        return False
    return result.returncode == 0


def _ensure_sandbox_image(config: Mapping[str, object]) -> str:
    image_ref = sandbox_image_reference(config)
    if _docker_image_exists(image_ref):
        return image_ref

    dockerfile = sandbox_dockerfile_path()
    if not dockerfile.exists():
        raise SandboxExecutionError(
            f"Sandbox image {image_ref} is not available and {dockerfile.name} was not found."
        )

    with _SANDBOX_IMAGE_BUILD_LOCK:
        if _docker_image_exists(image_ref):
            return image_ref
        try:
            result = subprocess.run(
                ["docker", "build", "-f", dockerfile.name, "-t", image_ref, "."],
                cwd=str(dockerfile.parent),
                capture_output=True,
                text=True,
                check=False,
                timeout=max(_coerce_int(config.get("SCRIPT_SANDBOX_TIMEOUT_SECONDS"), 120), 120),
            )
        except FileNotFoundError as exc:
            raise SandboxExecutionError("Docker CLI is not available.") from exc
        except subprocess.TimeoutExpired as exc:
            raise SandboxExecutionError(
                f"Timed out while building sandbox image {image_ref}."
            ) from exc

        if result.returncode != 0:
            raise SandboxExecutionError(
                f"Failed to build sandbox image {image_ref}: "
                f"{_render_process_error(result, 'docker build failed.')}"
            )
    return image_ref


def _preview_docker_command(
    request: SandboxExecutionRequest,
    config: Mapping[str, object],
    *,
    dry_run: bool,
) -> str:
    image_ref = sandbox_image_reference(config)
    network_mode = sandbox_network_mode(config)
    wrapper = (request.wrapper_name or "cisco").strip().lower() or "cisco"
    return (
        f"runtime=docker wrapper={wrapper} "
        f"mode={'dry-run' if dry_run else 'production'} "
        f"image={image_ref} network={network_mode} "
        f"targets={len(request.targets)} commands={len(request.commands)}"
    )


def _target_to_payload(target: ExecutionTarget) -> dict[str, object]:
    return {
        "host": target.host,
        "port": int(target.port or 22),
        "device_id": target.device_id,
        "hostname": target.hostname,
        "username": target.username,
        "password": target.password,
        "host_key_type": target.host_key_type,
        "host_key_data": target.host_key_data,
    }


def _target_from_payload(raw_target: object) -> ExecutionTarget | None:
    if not isinstance(raw_target, dict):
        return None
    host = str(raw_target.get("host") or "").strip()
    if not host:
        return None
    try:
        port = int(raw_target.get("port", 22))
    except (TypeError, ValueError):
        port = 22
    device_id_value = raw_target.get("device_id")
    try:
        device_id = int(device_id_value) if device_id_value is not None else None
    except (TypeError, ValueError):
        device_id = None
    return ExecutionTarget(
        host=host,
        port=max(1, port),
        device_id=device_id,
        hostname=str(raw_target.get("hostname") or "").strip() or None,
    )


def _container_name_for_execution(execution_id: str) -> str:
    safe = "".join(
        character if character.isalnum() else "-" for character in str(execution_id or "")
    ).strip("-")
    if not safe:
        safe = uuid.uuid4().hex
    safe = safe.lower()
    return f"yaar-script-sandbox-{safe[:32]}"


def _build_docker_run_command(
    *,
    request: SandboxExecutionRequest,
    config: Mapping[str, object],
    image_ref: str,
    network_mode: str,
    container_name: str,
) -> list[str]:
    pids_limit = _coerce_int(config.get("SCRIPT_SANDBOX_PIDS_LIMIT"), 128)
    memory_limit_mb = _coerce_int(config.get("SCRIPT_SANDBOX_MEMORY_LIMIT_MB"), 256)
    cpu_limit = _coerce_float(config.get("SCRIPT_SANDBOX_CPU_LIMIT"), 0.5, minimum=0.1)
    wrapper = (request.wrapper_name or "cisco").strip().lower() or "cisco"

    command = [
        "docker",
        "run",
        "--rm",
        "--name",
        container_name,
        "-i",
        "--network",
        network_mode,
        "--pids-limit",
        str(pids_limit),
        "--memory",
        f"{memory_limit_mb}m",
        "--cpus",
        str(cpu_limit),
        "--read-only",
        "--tmpfs",
        "/tmp:rw,noexec,nosuid,size=64m",
        "--cap-drop",
        "ALL",
        "--security-opt",
        "no-new-privileges:true",
        "-e",
        "PYTHONUNBUFFERED=1",
        "-e",
        f"YAAR_SANDBOX_WRAPPER={wrapper}",
        image_ref,
    ]
    return command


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


def _consume_stdout(
    stream: TextIO,
    *,
    stdout_lines: list[str],
    stderr_lines: list[str],
    result_holder: dict[str, object],
    output_handler: ExecutionOutputHandler | None,
    status_handler: ExecutionStatusHandler | None,
) -> None:
    for raw_line in stream:
        line = raw_line.rstrip("\r\n")
        if not line:
            continue
        if line.startswith(OUTPUT_MARKER_PREFIX):
            payload_text = line[len(OUTPUT_MARKER_PREFIX) :].strip()
            try:
                payload = json.loads(payload_text)
            except Exception:
                stdout_lines.append(line)
                continue
            target = _target_from_payload(payload)
            stream_name = str(payload.get("stream") or "stdout").strip().lower()
            rendered = str(payload.get("line") or "")
            if stream_name == "stderr":
                stderr_lines.append(rendered)
                _safe_emit_output(output_handler, "stderr", rendered, target)
            else:
                stdout_lines.append(rendered)
                _safe_emit_output(output_handler, "stdout", rendered, target)
            continue
        if line.startswith(STATUS_MARKER_PREFIX):
            payload_text = line[len(STATUS_MARKER_PREFIX) :].strip()
            try:
                payload = json.loads(payload_text)
            except Exception:
                stdout_lines.append(line)
                continue
            target = _target_from_payload(payload)
            if target is not None:
                _safe_emit_status(
                    status_handler,
                    target,
                    str(payload.get("status") or "pending"),
                    str(payload.get("message") or "") or None,
                )
            continue
        if line.startswith(RESULT_MARKER_PREFIX):
            payload_text = line[len(RESULT_MARKER_PREFIX) :].strip()
            try:
                payload = json.loads(payload_text)
            except Exception:
                stdout_lines.append(line)
                continue
            if isinstance(payload, dict):
                result_holder.clear()
                result_holder.update(payload)
                rendered_stdout = str(payload.get("stdout") or "")
                rendered_stderr = str(payload.get("stderr") or "")
                if rendered_stdout:
                    stdout_lines.extend(
                        [entry for entry in rendered_stdout.splitlines() if entry]
                    )
                if rendered_stderr:
                    for entry in rendered_stderr.splitlines():
                        if entry and entry not in stderr_lines:
                            stderr_lines.append(entry)
                continue
            stdout_lines.append(line)
            continue
        if line.startswith(EVENT_MARKER_PREFIX):
            continue
        stdout_lines.append(line)


def _consume_stderr(stream: TextIO, *, stderr_lines: list[str]) -> None:
    for raw_line in stream:
        line = raw_line.rstrip("\r\n")
        if line:
            stderr_lines.append(line)


def _terminate_container(container_name: str, *, timeout_seconds: int = 5) -> None:
    if not container_name:
        return
    try:
        subprocess.run(
            ["docker", "rm", "-f", container_name],
            capture_output=True,
            text=True,
            check=False,
            timeout=max(timeout_seconds, 1),
        )
    except Exception:
        return


def _build_runtime_payload(
    request: SandboxExecutionRequest,
    config: Mapping[str, object],
    *,
    dry_run: bool,
    require_host_key_approval: bool,
    connect_timeout_seconds: int,
    command_timeout_seconds: int,
    max_concurrency: int,
) -> str:
    payload = {
        "execution_id": request.execution_id,
        "script_name": request.script_name,
        "commands": list(request.commands),
        "targets": [_target_to_payload(target) for target in request.targets],
        "requested_by": request.requested_by,
        "wrapper_name": request.wrapper_name,
        "dry_run": bool(dry_run),
        "dry_run_override": bool(dry_run),
        "require_host_key_approval": bool(require_host_key_approval),
        "connect_timeout_seconds": connect_timeout_seconds,
        "command_timeout_seconds": command_timeout_seconds,
        "max_concurrency": max_concurrency,
        "max_concurrency_override": max_concurrency,
        "sandbox_timeout_seconds": _coerce_int(
            config.get("SCRIPT_SANDBOX_TIMEOUT_SECONDS"),
            120,
        ),
    }
    return json.dumps(payload, sort_keys=True)


def _run_docker_execution(
    request: SandboxExecutionRequest,
    config: Mapping[str, object],
    output_handler: ExecutionOutputHandler | None = None,
    status_handler: ExecutionStatusHandler | None = None,
) -> SandboxExecutionResult:
    """Execute request inside a Docker-based sandbox."""
    wrapper = (request.wrapper_name or "cisco").strip().lower() or "cisco"
    if wrapper not in SUPPORTED_DOCKER_WRAPPERS:
        raise SandboxExecutionError(
            "Unsupported script wrapper "
            f"'{wrapper}'. Supported wrappers: {', '.join(sorted(SUPPORTED_DOCKER_WRAPPERS))}."
        )

    dry_run = (
        bool(request.dry_run_override)
        if request.dry_run_override is not None
        else bool(config.get("SCRIPT_SANDBOX_DRY_RUN", True))
    )
    require_host_key_approval = bool(
        config.get("SCRIPT_SANDBOX_REQUIRE_HOST_KEY_APPROVAL", True)
    )
    connect_timeout_seconds = _coerce_int(
        config.get("SCRIPT_SANDBOX_SSH_CONNECT_TIMEOUT_SECONDS"),
        8,
    )
    command_timeout_seconds = _coerce_int(
        config.get("SCRIPT_SANDBOX_SSH_COMMAND_TIMEOUT_SECONDS"),
        8,
    )
    max_concurrent_targets = _coerce_int(
        request.max_concurrency_override
        if isinstance(request.max_concurrency_override, int)
        and request.max_concurrency_override > 0
        else config.get("SCRIPT_SANDBOX_SSH_MAX_CONCURRENCY", 4),
        4,
    )
    max_workers = max(1, min(max_concurrent_targets, max(len(request.targets), 1)))
    execution_timeout_seconds = _coerce_int(
        config.get("SCRIPT_SANDBOX_TIMEOUT_SECONDS"),
        120,
    )
    network_mode = sandbox_network_mode(config)
    image_ref = _ensure_sandbox_image(config)
    container_name = _container_name_for_execution(request.execution_id)
    command_preview = _preview_docker_command(request, config, dry_run=dry_run)
    docker_command = _build_docker_run_command(
        request=request,
        config=config,
        image_ref=image_ref,
        network_mode=network_mode,
        container_name=container_name,
    )
    payload_text = _build_runtime_payload(
        request,
        config,
        dry_run=dry_run,
        require_host_key_approval=require_host_key_approval,
        connect_timeout_seconds=connect_timeout_seconds,
        command_timeout_seconds=command_timeout_seconds,
        max_concurrency=max_workers,
    )

    stdout_lines: list[str] = []
    stderr_lines: list[str] = []
    result_holder: dict[str, object] = {}
    started_at = time.perf_counter()
    started = False

    try:
        process = subprocess.Popen(
            docker_command,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8",
            errors="replace",
            bufsize=1,
        )
    except FileNotFoundError as exc:
        raise SandboxExecutionError("Docker CLI is not available.") from exc
    except OSError as exc:
        raise SandboxExecutionError(f"Unable to launch Docker sandbox: {exc}") from exc

    started = True
    stdout_thread = threading.Thread(
        target=_consume_stdout,
        args=(process.stdout,),
        kwargs={
            "stdout_lines": stdout_lines,
            "stderr_lines": stderr_lines,
            "result_holder": result_holder,
            "output_handler": output_handler,
            "status_handler": status_handler,
        },
        daemon=True,
    )
    stderr_thread = threading.Thread(
        target=_consume_stderr,
        args=(process.stderr,),
        kwargs={"stderr_lines": stderr_lines},
        daemon=True,
    )
    stdout_thread.start()
    stderr_thread.start()

    try:
        if process.stdin is not None:
            try:
                process.stdin.write(payload_text)
                process.stdin.flush()
            except (BrokenPipeError, OSError):
                pass
            finally:
                try:
                    process.stdin.close()
                except OSError:
                    pass
        exit_code = process.wait(timeout=max(execution_timeout_seconds, 1))
    except subprocess.TimeoutExpired:
        _terminate_container(container_name)
        process.kill()
        exit_code = 124
        stderr_lines.append(
            f"Docker sandbox timed out after {execution_timeout_seconds} seconds."
        )
    finally:
        stdout_thread.join(timeout=2)
        stderr_thread.join(timeout=2)

    elapsed = max(time.perf_counter() - started_at, 0.0)
    result_execution_id = str(result_holder.get("execution_id") or request.execution_id)
    result_runtime = str(
        result_holder.get("runtime") or effective_sandbox_runtime(wrapper_name=wrapper)
    )
    result_started = (
        bool(result_holder.get("started"))
        if "started" in result_holder
        else started
    )
    result_ok = bool(result_holder.get("ok")) if "ok" in result_holder else exit_code == 0
    result_command_preview = str(result_holder.get("command_preview") or command_preview)

    if "exit_code" in result_holder:
        try:
            exit_code = int(result_holder.get("exit_code"))
        except (TypeError, ValueError):
            pass
    if "duration_seconds" in result_holder:
        try:
            elapsed = float(result_holder.get("duration_seconds"))
        except (TypeError, ValueError):
            elapsed = max(time.perf_counter() - started_at, 0.0)

    if exit_code != 0 and not stderr_lines:
        stderr_lines.append(f"Docker sandbox exited with code {exit_code}.")

    return SandboxExecutionResult(
        ok=result_ok,
        execution_id=result_execution_id,
        runtime=result_runtime,
        started=result_started,
        exit_code=exit_code,
        duration_seconds=elapsed,
        stdout="\n".join(stdout_lines),
        stderr="\n".join(stderr_lines),
        command_preview=result_command_preview,
    )


def launch_sandbox_execution(
    request: SandboxExecutionRequest,
    config: Mapping[str, object],
    output_handler: ExecutionOutputHandler | None = None,
    status_handler: ExecutionStatusHandler | None = None,
) -> SandboxExecutionResult:
    """Launch Docker-based sandbox execution (Cisco default)."""
    configured_sandbox_runtime(config.get("SCRIPT_SANDBOX_RUNTIME", "docker"))
    return _run_docker_execution(
        request,
        config,
        output_handler=output_handler,
        status_handler=status_handler,
    )
