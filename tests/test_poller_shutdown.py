import importlib.util
import sys
import types
import unittest
from types import SimpleNamespace
from unittest.mock import patch


def _missing_module(module_name: str) -> bool:
    try:
        return importlib.util.find_spec(module_name) is None
    except (ImportError, ValueError):
        return module_name not in sys.modules


if _missing_module("flask_socketio"):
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


if _missing_module("ping3"):
    ping3_stub = types.ModuleType("ping3")

    def ping(*args, **kwargs):  # pragma: no cover - local test shim
        return None

    ping3_stub.ping = ping
    sys.modules["ping3"] = ping3_stub


import poller


class PollerShutdownTests(unittest.TestCase):
    def test_keyboard_interrupt_waits_for_graceful_shutdown(self) -> None:
        app = SimpleNamespace(config={"SNMP_TIMEOUT_SECONDS": 4})
        with (
            patch.object(poller, "load_config", return_value={}),
            patch.object(poller, "configure_logging"),
            patch.object(poller, "create_app", return_value=app),
            patch.object(
                poller,
                "_run_startup_smoke_check",
                return_value=(True, "Database check passed."),
            ),
            patch.object(poller, "start_snmp_scraper"),
            patch.object(poller, "stop_snmp_scraper", return_value=True) as mock_stop,
            patch("poller.time.sleep", side_effect=KeyboardInterrupt),
        ):
            exit_code = poller.main()

        self.assertEqual(exit_code, 0)
        mock_stop.assert_called_once_with(app, wait_timeout=4.0)

    def test_keyboard_interrupt_force_exits_when_shutdown_times_out(self) -> None:
        app = SimpleNamespace(config={"SNMP_TIMEOUT_SECONDS": 6})
        with (
            patch.object(poller, "load_config", return_value={}),
            patch.object(poller, "configure_logging"),
            patch.object(poller, "create_app", return_value=app),
            patch.object(
                poller,
                "_run_startup_smoke_check",
                return_value=(True, "Database check passed."),
            ),
            patch.object(poller, "start_snmp_scraper"),
            patch.object(poller, "stop_snmp_scraper", return_value=False) as mock_stop,
            patch.object(poller, "_force_exit", side_effect=SystemExit(1)) as mock_exit,
            patch("poller.time.sleep", side_effect=KeyboardInterrupt),
        ):
            with self.assertRaises(SystemExit):
                poller.main()

        mock_stop.assert_called_once_with(app, wait_timeout=6.0)
        mock_exit.assert_called_once_with(1)


if __name__ == "__main__":
    unittest.main()
