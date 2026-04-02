import importlib.util
import io
import json
import sys
import types
import unittest
from unittest import mock


def _missing_flask_socketio() -> bool:
    try:
        return importlib.util.find_spec("flask_socketio") is None
    except (ImportError, ValueError):
        return "flask_socketio" not in sys.modules


if _missing_flask_socketio():
    flask_socketio_stub = types.ModuleType("flask_socketio")

    class SocketIO:  # pragma: no cover - local test shim
        def __init__(self, *args, **kwargs):
            pass

        def init_app(self, *args, **kwargs):
            pass

        def on(self, *args, **kwargs):
            def _decorator(func):
                return func

            return _decorator

        def emit(self, *args, **kwargs):
            return None

    def emit(*args, **kwargs):  # pragma: no cover - local test shim
        return None

    def join_room(*args, **kwargs):  # pragma: no cover - local test shim
        return None

    flask_socketio_stub.SocketIO = SocketIO
    flask_socketio_stub.emit = emit
    flask_socketio_stub.join_room = join_room
    sys.modules["flask_socketio"] = flask_socketio_stub


if "ping3" not in sys.modules:
    ping3_stub = types.ModuleType("ping3")

    def ping(*args, **kwargs):  # pragma: no cover - local test shim
        return None

    ping3_stub.ping = ping
    sys.modules["ping3"] = ping3_stub

from yaar.execution_sandbox import (
    ExecutionTarget,
    ExecutionValidationError,
    SandboxExecutionResult,
    SandboxExecutionRequest,
    configured_runtime_alias_note,
    configured_sandbox_runtime,
    effective_sandbox_runtime,
    _run_docker_execution,
    launch_sandbox_execution,
    normalize_commands,
    normalize_targets,
)
from yaar.docker_sandbox_runner import render_command_output_lines


class ExecutionSandboxTests(unittest.TestCase):
    def test_sandbox_runtime_helpers_report_docker_execution(self) -> None:
        self.assertEqual(configured_sandbox_runtime(" docker "), "docker")
        self.assertEqual(configured_sandbox_runtime("wrapper"), "wrapper")
        self.assertEqual(effective_sandbox_runtime(), "docker:cisco")
        self.assertEqual(
            effective_sandbox_runtime(wrapper_name="juniper"),
            "docker:juniper",
        )
        self.assertIn(
            "deprecated alias",
            configured_runtime_alias_note("wrapper") or "",
        )
        self.assertIsNone(configured_runtime_alias_note("docker"))

    def test_normalize_commands_from_string(self) -> None:
        commands = normalize_commands("show version\n\nshow ip interface brief\n")
        self.assertEqual(commands, ["show version", "show ip interface brief"])

    def test_normalize_commands_from_list(self) -> None:
        commands = normalize_commands(["show run", " ", "show clock"])
        self.assertEqual(commands, ["show run", "show clock"])

    def test_normalize_targets_rejects_invalid_port(self) -> None:
        with self.assertRaises(ExecutionValidationError):
            normalize_targets([{"host": "192.0.2.10", "port": 70000}])

    def test_launch_sandbox_execution_dispatches_to_docker_runtime(self) -> None:
        request = SandboxExecutionRequest(
            execution_id="exec-test",
            script_name="show version",
            commands=["show version"],
            targets=normalize_targets([{"host": "192.0.2.10", "port": 22}]),
            requested_by=1,
        )
        expected = SandboxExecutionResult(
            ok=True,
            execution_id=request.execution_id,
            runtime="docker:cisco",
            started=True,
            exit_code=0,
            duration_seconds=0.1,
            stdout="ok",
            stderr="",
            command_preview="runtime=docker wrapper=cisco mode=dry-run targets=1 commands=1",
        )
        with mock.patch(
            "yaar.execution_sandbox._run_docker_execution",
            return_value=expected,
        ) as mocked:
            result = launch_sandbox_execution(
                request,
                {"SCRIPT_SANDBOX_RUNTIME": "docker"},
            )
        mocked.assert_called_once()
        self.assertEqual(result, expected)

    def test_run_docker_execution_orchestrates_docker_subprocess(self) -> None:
        request = SandboxExecutionRequest(
            execution_id="exec-docker",
            script_name="Audit Script",
            commands=["show version"],
            targets=normalize_targets(
                [
                    {
                        "host": "192.0.2.10",
                        "port": 22,
                        "device_id": 55,
                        "hostname": "edge-01",
                    }
                ]
            ),
            requested_by=7,
            wrapper_name="cisco",
        )
        config = {
            "SCRIPT_SANDBOX_RUNTIME": "docker",
            "SCRIPT_SANDBOX_DRY_RUN": True,
            "SCRIPT_SANDBOX_REQUIRE_HOST_KEY_APPROVAL": True,
            "SCRIPT_SANDBOX_SSH_CONNECT_TIMEOUT_SECONDS": 11,
            "SCRIPT_SANDBOX_SSH_COMMAND_TIMEOUT_SECONDS": 13,
            "SCRIPT_SANDBOX_SSH_MAX_CONCURRENCY": 2,
            "SCRIPT_SANDBOX_TIMEOUT_SECONDS": 45,
            "SCRIPT_SANDBOX_IMAGE": "yaar-script-sandbox:test",
            "SCRIPT_SANDBOX_NETWORK_MODE": "bridge",
            "SCRIPT_SANDBOX_PIDS_LIMIT": 16,
            "SCRIPT_SANDBOX_MEMORY_LIMIT_MB": 384,
            "SCRIPT_SANDBOX_CPU_LIMIT": 1.5,
        }
        output_events: list[tuple[str, str, object | None]] = []
        status_events: list[tuple[object, str, str | None]] = []

        class _FakeStdin:
            def __init__(self) -> None:
                self.payload = ""
                self.closed = False

            def write(self, value: str) -> int:
                self.payload += value
                return len(value)

            def flush(self) -> None:
                return None

            def close(self) -> None:
                self.closed = True

        output_payload = {
            "host": "192.0.2.10",
            "port": 22,
            "device_id": 55,
            "hostname": "edge-01",
            "stream": "stdout",
            "line": "sandbox line 1",
        }
        status_payload = {
            "host": "192.0.2.10",
            "port": 22,
            "device_id": 55,
            "hostname": "edge-01",
            "status": "running",
            "message": "sandbox is active",
        }
        result_payload = {
            "execution_id": request.execution_id,
            "ok": True,
            "started": True,
            "exit_code": 0,
            "duration_seconds": 0.25,
            "stdout": "sandbox result line",
            "stderr": "sandbox stderr line",
        }
        fake_stdout = io.StringIO(
            "\n".join(
                [
                    f"__YAAR_OUTPUT__={json.dumps(output_payload)}",
                    f"__YAAR_STATUS__={json.dumps(status_payload)}",
                    "__YAAR_EVENT__={\"event\": \"container-started\"}",
                    f"__YAAR_RESULT__={json.dumps(result_payload)}",
                ]
            )
            + "\n"
        )
        fake_stderr = io.StringIO("docker stderr line\n")

        class _FakeProcess:
            def __init__(self) -> None:
                self.stdin = _FakeStdin()
                self.stdout = fake_stdout
                self.stderr = fake_stderr
                self.wait_timeout = None
                self.killed = False

            def wait(self, timeout: float | None = None) -> int:
                self.wait_timeout = timeout
                return 0

            def kill(self) -> None:
                self.killed = True

        fake_process = _FakeProcess()

        def _capture_output(stream_name: str, line: str, target: ExecutionTarget | None) -> None:
            output_events.append((stream_name, line, target))

        def _capture_status(
            target: ExecutionTarget, status: str, message: str | None = None
        ) -> None:
            status_events.append((target, status, message))

        with mock.patch(
            "yaar.execution_sandbox._ensure_sandbox_image",
            return_value="yaar-script-sandbox:test",
        ) as mock_ensure_image, mock.patch(
            "yaar.execution_sandbox.subprocess.Popen",
            return_value=fake_process,
        ) as mock_popen, mock.patch(
            "yaar.execution_sandbox.time.perf_counter",
            side_effect=[100.0, 100.25],
        ):
            result = _run_docker_execution(
                request=request,
                config=config,
                output_handler=_capture_output,
                status_handler=_capture_status,
            )

        mock_ensure_image.assert_called_once_with(config)
        self.assertTrue(mock_popen.called)
        docker_command = mock_popen.call_args.args[0]
        self.assertEqual(docker_command[:2], ["docker", "run"])
        self.assertIn("--network", docker_command)
        self.assertIn("bridge", docker_command)
        self.assertIn("--pids-limit", docker_command)
        self.assertIn("16", docker_command)
        self.assertIn("--memory", docker_command)
        self.assertIn("384m", docker_command)
        self.assertIn("--cpus", docker_command)
        self.assertIn("1.5", docker_command)
        self.assertIn("--read-only", docker_command)
        self.assertIn("--tmpfs", docker_command)
        self.assertIn("/tmp:rw,noexec,nosuid,size=64m", docker_command)
        self.assertIn("--cap-drop", docker_command)
        self.assertIn("ALL", docker_command)
        self.assertIn("--security-opt", docker_command)
        self.assertIn("no-new-privileges:true", docker_command)
        self.assertEqual(docker_command[-1], "yaar-script-sandbox:test")
        self.assertEqual(fake_process.wait_timeout, 45)
        self.assertTrue(fake_process.stdin.closed)
        self.assertIn('"execution_id": "exec-docker"', fake_process.stdin.payload)
        self.assertIn('"wrapper_name": "cisco"', fake_process.stdin.payload)
        self.assertIn('"max_concurrency": 1', fake_process.stdin.payload)
        self.assertIn('"max_concurrency_override": 1', fake_process.stdin.payload)
        self.assertEqual(result.ok, True)
        self.assertEqual(result.execution_id, "exec-docker")
        self.assertEqual(result.runtime, "docker:cisco")
        self.assertEqual(result.started, True)
        self.assertEqual(result.exit_code, 0)
        self.assertAlmostEqual(result.duration_seconds, 0.25)
        self.assertEqual(result.command_preview, "runtime=docker wrapper=cisco mode=dry-run image=yaar-script-sandbox:test network=bridge targets=1 commands=1")
        self.assertIn("sandbox line 1", result.stdout)
        self.assertIn("sandbox result line", result.stdout)
        self.assertIn("docker stderr line", result.stderr)
        self.assertIn("sandbox stderr line", result.stderr)
        self.assertEqual(len(output_events), 1)
        self.assertEqual(output_events[0][0], "stdout")
        self.assertEqual(output_events[0][1], "sandbox line 1")
        self.assertIsInstance(output_events[0][2], ExecutionTarget)
        self.assertEqual(len(status_events), 1)
        self.assertEqual(status_events[0][1], "running")
        self.assertEqual(status_events[0][2], "sandbox is active")
        self.assertIsInstance(status_events[0][0], ExecutionTarget)

    def test_render_command_output_lines_redacts_sensitive_output(self) -> None:
        lines = render_command_output_lines(
            "edge-01",
            "<redacted>",
            "username admin secret 5 very-secret-value",
        )
        self.assertEqual(lines, ["[edge-01] <redacted output suppressed>"])

    def test_render_command_output_lines_preserves_non_sensitive_output(self) -> None:
        lines = render_command_output_lines(
            "edge-01",
            "show version",
            "line one\nline two",
        )
        self.assertEqual(lines, ["[edge-01] line one", "[edge-01] line two"])

if __name__ == "__main__":
    unittest.main()
