import json
import importlib.util
import os
import shutil
import sys
import types
import unittest
from datetime import datetime, timedelta, timezone, tzinfo
from unittest.mock import patch

from flask import Flask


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


import yaar.models  # noqa: F401
from yaar import snmp_scraper
from yaar.extensions import db
from yaar.models import (
    AuditEvent,
    Device,
    DeviceInterface,
    DeviceInterfaceSample,
    DevicePingSample,
    ScriptExecution,
    DeviceSnmpSample,
    DeviceSnmpWalk,
)


class MaintenanceWindowBoundaryTests(unittest.TestCase):
    def setUp(self) -> None:
        self.app = Flask(__name__)
        self.app.config["MAINTENANCE_WINDOW_START"] = "22:00"
        self.app.config["MAINTENANCE_WINDOW_END"] = "02:00"
        self.app.config["MAINTENANCE_TIMEZONE"] = "Australia/Brisbane"

    @staticmethod
    def _mock_zoneinfo_module(offset_hours: int = 10) -> types.ModuleType:
        class _FixedZoneInfo(tzinfo):
            def __init__(self, name: str) -> None:
                self._name = name

            def utcoffset(self, _dt):  # type: ignore[override]
                return timedelta(hours=offset_hours)

            def dst(self, _dt):  # type: ignore[override]
                return timedelta(0)

            def tzname(self, _dt):  # type: ignore[override]
                return self._name

        module = types.ModuleType("zoneinfo")
        module.ZoneInfo = _FixedZoneInfo
        return module

    def test_overnight_window_before_midnight_uses_same_day_start(self) -> None:
        now_utc = datetime(2026, 1, 10, 13, 30, tzinfo=timezone.utc)
        with patch.dict(sys.modules, {"zoneinfo": self._mock_zoneinfo_module()}):
            window = snmp_scraper._maintenance_window(self.app, now_utc)
        self.assertIsNotNone(window)
        window_start, window_end, now_local = window

        self.assertEqual(now_local.hour, 23)
        self.assertEqual(now_local.minute, 30)
        self.assertEqual(window_start.date().isoformat(), "2026-01-10")
        self.assertEqual(window_start.hour, 22)
        self.assertEqual(window_end.date().isoformat(), "2026-01-11")
        self.assertEqual(window_end.hour, 2)

    def test_overnight_window_after_midnight_uses_previous_day_start(self) -> None:
        now_utc = datetime(2026, 1, 10, 15, 30, tzinfo=timezone.utc)
        with patch.dict(sys.modules, {"zoneinfo": self._mock_zoneinfo_module()}):
            window = snmp_scraper._maintenance_window(self.app, now_utc)
        self.assertIsNotNone(window)
        window_start, window_end, now_local = window

        self.assertEqual(now_local.hour, 1)
        self.assertEqual(now_local.minute, 30)
        self.assertEqual(now_local.date().isoformat(), "2026-01-11")
        self.assertEqual(window_start.date().isoformat(), "2026-01-10")
        self.assertEqual(window_start.hour, 22)
        self.assertEqual(window_end.date().isoformat(), "2026-01-11")
        self.assertEqual(window_end.hour, 2)

    def test_non_overnight_window_stays_same_day(self) -> None:
        self.app.config["MAINTENANCE_WINDOW_START"] = "08:00"
        self.app.config["MAINTENANCE_WINDOW_END"] = "17:00"
        self.app.config["MAINTENANCE_TIMEZONE"] = "UTC"
        now_utc = datetime(2026, 1, 10, 12, 15, tzinfo=timezone.utc)

        window = snmp_scraper._maintenance_window(self.app, now_utc)
        self.assertIsNotNone(window)
        window_start, window_end, now_local = window

        self.assertEqual(now_local.date().isoformat(), "2026-01-10")
        self.assertEqual(window_start.date().isoformat(), "2026-01-10")
        self.assertEqual(window_end.date().isoformat(), "2026-01-10")
        self.assertEqual(window_start.hour, 8)
        self.assertEqual(window_end.hour, 17)


class MaintenanceRetentionLoggingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.app = Flask(__name__)
        cls.app.config["TESTING"] = True
        cls.app.config["SECRET_KEY"] = "maintenance-retention-tests"
        cls.app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
        cls.app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
        cls.app.config["SNMP_SCHEDULER_ENABLED"] = True
        cls.app.config["SNMP_SCRAPE_INTERVAL"] = 30
        cls.app.config["SNMP_DATA_RETENTION_DAYS"] = 1
        cls.app.config["SNMP_WALK_RETENTION_DAYS"] = 1
        cls.app.config["SNMP_DATA_MAX_GB"] = 0
        cls.app.config["SNMP_MAX_RECORDS"] = 0
        db.init_app(cls.app)
        with cls.app.app_context():
            db.create_all()

    @classmethod
    def tearDownClass(cls) -> None:
        with cls.app.app_context():
            db.session.remove()
            db.drop_all()

    def setUp(self) -> None:
        with self.app.app_context():
            ScriptExecution.query.delete()
            DeviceInterfaceSample.query.delete()
            DeviceInterface.query.delete()
            DevicePingSample.query.delete()
            DeviceSnmpSample.query.delete()
            DeviceSnmpWalk.query.delete()
            AuditEvent.query.delete()
            Device.query.delete()
            db.session.commit()
        snmp_scraper._last_cleanup_window_start = None
        snmp_scraper._last_maintenance_skip_log_key = None

    def tearDown(self) -> None:
        with self.app.app_context():
            db.session.remove()

    def _seed_device_with_old_samples(self) -> None:
        now = datetime.utcnow()
        stale_time = now - timedelta(days=3)
        device = Device(
            hostname="retention-test-device",
            ip_address="192.0.2.200",
            managament_ip="192.0.2.200",
            last_updated=now,
            status="Unknown",
            alive_check_method="snmpv2",
        )
        db.session.add(device)
        db.session.flush()

        interface = DeviceInterface(
            device_id=device.id,
            if_index=1,
            name="GigabitEthernet0/1",
        )
        db.session.add(interface)
        db.session.flush()

        db.session.add(
            DevicePingSample(
                device_id=device.id,
                collected_at=stale_time,
                success=True,
                latency_ms=2.3,
            )
        )
        db.session.add(
            DeviceSnmpSample(
                device_id=device.id,
                collected_at=stale_time,
                success=True,
                data={"sysName": "retention-test-device"},
            )
        )
        db.session.add(
            DeviceInterfaceSample(
                interface_id=interface.id,
                collected_at=stale_time,
                admin_status=1,
                oper_status=1,
            )
        )
        db.session.add(
            DeviceSnmpWalk(
                device_id=device.id,
                collected_at=stale_time,
                root_oids="1.3.6.1.2.1",
                data={"1.3.6.1.2.1.1.5.0": "retention-test-device"},
            )
        )
        db.session.commit()

    def test_run_scrape_cycle_logs_outside_window_skip(self) -> None:
        with self.app.app_context():
            with patch.object(
                snmp_scraper,
                "_maintenance_run_decision",
                return_value=(False, "outside_window", None),
            ), patch.object(snmp_scraper.logger, "info") as mock_info:
                snmp_scraper.run_scrape_cycle(self.app)

        matching_calls = [
            call
            for call in mock_info.call_args_list
            if call.args and "Maintenance cleanup skipped." in str(call.args[0])
        ]
        self.assertTrue(matching_calls)
        self.assertTrue(
            any("outside_window" in str(call.args) for call in matching_calls)
        )

    def test_run_scrape_cycle_logs_retention_metrics_and_deletes_rows(self) -> None:
        with self.app.app_context():
            self._seed_device_with_old_samples()
            with patch.object(
                snmp_scraper,
                "_maintenance_run_decision",
                return_value=(True, "run", datetime(2026, 1, 10, 12, 0)),
            ), patch.object(snmp_scraper.logger, "info") as mock_info:
                snmp_scraper.run_scrape_cycle(self.app)

            self.assertEqual(DevicePingSample.query.count(), 0)
            self.assertEqual(DeviceSnmpSample.query.count(), 0)
            self.assertEqual(DeviceInterfaceSample.query.count(), 0)
            self.assertEqual(DeviceSnmpWalk.query.count(), 0)

        cleanup_calls = [
            call
            for call in mock_info.call_args_list
            if call.args and "Maintenance cleanup completed." in str(call.args[0])
        ]
        self.assertTrue(cleanup_calls)
        cleanup_metrics = cleanup_calls[-1].args[2]
        self.assertEqual(cleanup_metrics["deleted_ping_samples"], 1)
        self.assertEqual(cleanup_metrics["deleted_snmp_samples"], 1)
        self.assertEqual(cleanup_metrics["deleted_interface_samples"], 1)
        self.assertEqual(cleanup_metrics["deleted_walk_samples"], 1)
        self.assertEqual(cleanup_metrics["deleted_size_cap_records"], 0)
        self.assertEqual(cleanup_metrics["deleted_record_cap_records"], 0)

    def test_run_scrape_cycle_failed_maintenance_is_retriable_same_window(self) -> None:
        with self.app.app_context():
            with patch.object(
                snmp_scraper,
                "_maintenance_run_decision",
                return_value=(True, "run", datetime(2026, 1, 10, 12, 0)),
            ), patch.object(
                snmp_scraper,
                "_commit_with_retry",
                return_value=False,
            ), patch.object(
                snmp_scraper,
                "_log_security_policy_signals",
                return_value={
                    "rotation_days": 90,
                    "stale_secret_count": 0,
                    "audit_archive": {"ok": True},
                    "execution_archive": {"ok": True},
                },
            ):
                snmp_scraper.run_scrape_cycle(self.app)
                self.assertIsNone(snmp_scraper._last_cleanup_window_start)

    def test_archive_due_audit_events_persists_file_and_deletes_due_rows(self) -> None:
        archive_dir = os.path.join("instance", "test_audit_archive")
        shutil.rmtree(archive_dir, ignore_errors=True)
        try:
            self.app.config["AUDIT_EVENT_RETENTION_DAYS"] = 30
            self.app.config["AUDIT_EVENT_ARCHIVE_PATH"] = archive_dir
            with self.app.app_context():
                stale_event = AuditEvent(
                    actor_id=None,
                    event_type="stale",
                    entity_type="test",
                    details={"status": "old"},
                    created_at=datetime.utcnow() - timedelta(days=90),
                )
                fresh_event = AuditEvent(
                    actor_id=None,
                    event_type="fresh",
                    entity_type="test",
                    details={"status": "new"},
                    created_at=datetime.utcnow() - timedelta(days=1),
                )
                db.session.add(stale_event)
                db.session.add(fresh_event)
                db.session.commit()

                result = snmp_scraper._archive_due_audit_events(self.app)
                self.assertTrue(bool(result.get("ok")))
                self.assertEqual(int(result.get("due_for_archive") or 0), 1)
                self.assertEqual(int(result.get("archived_events") or 0), 1)
                self.assertEqual(int(result.get("deleted_events") or 0), 1)
                self.assertEqual(AuditEvent.query.count(), 1)
                remaining = AuditEvent.query.first()
                self.assertEqual(remaining.event_type, "fresh")

                archive_file = result.get("archive_file")
                self.assertIsNotNone(archive_file)
                with open(str(archive_file), "r", encoding="utf-8") as handle:
                    lines = [line.strip() for line in handle.readlines() if line.strip()]
                self.assertEqual(len(lines), 1)
                payload = json.loads(lines[0])
                self.assertEqual(payload.get("event_type"), "stale")
                self.assertEqual(payload.get("details"), {"status": "old"})
        finally:
            shutil.rmtree(archive_dir, ignore_errors=True)

    def test_archive_due_script_execution_outputs_persists_file_and_clears_due_rows(self) -> None:
        archive_dir = os.path.join("instance", "test_execution_archive")
        shutil.rmtree(archive_dir, ignore_errors=True)
        try:
            self.app.config["SCRIPT_EXECUTION_OUTPUT_RETENTION_DAYS"] = 30
            self.app.config["SCRIPT_EXECUTION_ARCHIVE_PATH"] = archive_dir
            with self.app.app_context():
                stale_run = ScriptExecution(
                    execution_id="exec-stale",
                    script_name="Old run",
                    status="completed",
                    target_count=1,
                    command_count=1,
                    stdout="old stdout",
                    stderr="old stderr",
                    output_summary={"targets": [{"hostname": "edge-01", "ok": True}]},
                    created_at=datetime.utcnow() - timedelta(days=90),
                )
                fresh_run = ScriptExecution(
                    execution_id="exec-fresh",
                    script_name="Fresh run",
                    status="completed",
                    target_count=1,
                    command_count=1,
                    stdout="fresh stdout",
                    stderr="",
                    output_summary={"targets": [{"hostname": "edge-02", "ok": True}]},
                    created_at=datetime.utcnow() - timedelta(days=1),
                )
                db.session.add(stale_run)
                db.session.add(fresh_run)
                db.session.commit()

                result = snmp_scraper._archive_due_script_execution_outputs(self.app)
                self.assertTrue(bool(result.get("ok")))
                self.assertEqual(int(result.get("due_for_archive") or 0), 1)
                self.assertEqual(int(result.get("archived_runs") or 0), 1)

                archived_run = db.session.get(ScriptExecution, stale_run.id)
                retained_run = db.session.get(ScriptExecution, fresh_run.id)
                self.assertEqual(archived_run.status, "archived")
                self.assertIsNone(archived_run.stdout)
                self.assertIsNone(archived_run.stderr)
                self.assertIsNone(archived_run.output_summary)
                self.assertEqual(retained_run.status, "completed")
                self.assertEqual(retained_run.stdout, "fresh stdout")

                archive_file = result.get("archive_file")
                self.assertIsNotNone(archive_file)
                with open(str(archive_file), "r", encoding="utf-8") as handle:
                    lines = [line.strip() for line in handle.readlines() if line.strip()]
                self.assertEqual(len(lines), 1)
                payload = json.loads(lines[0])
                self.assertEqual(payload.get("execution_id"), "exec-stale")
                self.assertEqual(payload.get("stdout"), "old stdout")
                self.assertEqual(payload.get("stderr"), "old stderr")
        finally:
            shutil.rmtree(archive_dir, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()
