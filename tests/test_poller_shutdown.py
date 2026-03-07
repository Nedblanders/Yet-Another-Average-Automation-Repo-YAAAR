import unittest
from types import SimpleNamespace
from unittest.mock import patch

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
