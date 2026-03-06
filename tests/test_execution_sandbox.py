import unittest
import importlib.util
import sys
import types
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
    ExecutionValidationError,
    SandboxExecutionResult,
    SandboxExecutionRequest,
    launch_sandbox_execution,
    normalize_commands,
    normalize_targets,
)


class ExecutionSandboxTests(unittest.TestCase):
    def test_normalize_commands_from_string(self) -> None:
        commands = normalize_commands("show version\n\nshow ip interface brief\n")
        self.assertEqual(commands, ["show version", "show ip interface brief"])

    def test_normalize_commands_from_list(self) -> None:
        commands = normalize_commands(["show run", " ", "show clock"])
        self.assertEqual(commands, ["show run", "show clock"])

    def test_normalize_targets_rejects_invalid_port(self) -> None:
        with self.assertRaises(ExecutionValidationError):
            normalize_targets([{"host": "192.0.2.10", "port": 70000}])

    def test_launch_sandbox_execution_dispatches_to_wrapper_runtime(self) -> None:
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
            runtime="wrapper:cisco",
            started=True,
            exit_code=0,
            duration_seconds=0.1,
            stdout="ok",
            stderr="",
            command_preview="wrapper=cisco mode=dry-run targets=1 commands=1",
        )
        with mock.patch(
            "yaar.execution_sandbox._run_wrapper_execution",
            return_value=expected,
        ) as mocked:
            result = launch_sandbox_execution(
                request,
                {"SCRIPT_SANDBOX_RUNTIME": "docker"},
            )
        mocked.assert_called_once()
        self.assertEqual(result, expected)

if __name__ == "__main__":
    unittest.main()
