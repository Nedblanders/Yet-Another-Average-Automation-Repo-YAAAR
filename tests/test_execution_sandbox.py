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
    ExecutionTarget,
    ExecutionValidationError,
    SandboxExecutionResult,
    SandboxExecutionRequest,
    _run_cisco_wrapper_target,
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

    def test_wrapper_target_requires_host_key_when_approval_enabled(self) -> None:
        target = ExecutionTarget(
            host="192.0.2.10",
            port=22,
            username="tester",
            password="secret",
        )
        result = _run_cisco_wrapper_target(
            target=target,
            commands=["show version"],
            dry_run=True,
            require_host_key_approval=True,
            connect_timeout_seconds=1,
            command_timeout_seconds=1,
            output_handler=None,
        )
        self.assertFalse(bool(result.get("ok")))
        self.assertIn("Approved SSH host key is required", str(result.get("error")))

    def test_wrapper_target_ignores_host_key_when_approval_disabled(self) -> None:
        class _FakeHostKeys:
            def add(self, *args, **kwargs):
                return None

        class _FakeShell:
            def close(self):
                return None

        class _FakeClient:
            def __init__(self):
                self.policy = None
                self.host_keys = _FakeHostKeys()

            def get_host_keys(self):
                return self.host_keys

            def set_missing_host_key_policy(self, policy):
                self.policy = policy

            def connect(self, *args, **kwargs):
                return None

            def invoke_shell(self, *args, **kwargs):
                return _FakeShell()

            def close(self):
                return None

        target = ExecutionTarget(
            host="192.0.2.10",
            port=22,
            username="tester",
            password="secret",
            host_key_type="ssh-ed25519",
            host_key_data="AAAAC3NzaC1lZDI1NTE5AAAAIGYq8Jj1lW4lVw4Wb1z0Xn5l5Vn9M2VfS7c9p3P3mQxQ",
        )
        fake_client = _FakeClient()
        with mock.patch(
            "yaar.execution_sandbox.paramiko.SSHClient",
            return_value=fake_client,
        ), mock.patch(
            "yaar.execution_sandbox._decode_target_host_key",
            return_value=("ssh-ed25519", mock.Mock()),
        ), mock.patch(
            "yaar.execution_sandbox.get_prompt_output",
            return_value=(b"router#", None),
        ), mock.patch(
            "yaar.execution_sandbox.get_hostname",
            return_value="router",
        ):
            result = _run_cisco_wrapper_target(
                target=target,
                commands=["show version"],
                dry_run=True,
                require_host_key_approval=False,
                connect_timeout_seconds=1,
                command_timeout_seconds=1,
                output_handler=None,
            )

        self.assertTrue(bool(result.get("ok")))
        self.assertIsNotNone(fake_client.policy)
        self.assertEqual(fake_client.policy.__class__.__name__, "AutoAddPolicy")

if __name__ == "__main__":
    unittest.main()
