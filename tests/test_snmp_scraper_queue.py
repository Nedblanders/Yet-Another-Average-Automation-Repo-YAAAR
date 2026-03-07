import importlib.util
import sys
import threading
import types
import unittest
from datetime import datetime, timedelta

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
from poller import _run_startup_smoke_check
from yaar.extensions import db
from yaar.models import Device, PollJob, PollJobRun
from yaar import snmp_scraper


class SnmpScraperQueueTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.app = Flask(__name__)
        cls.app.config["TESTING"] = True
        cls.app.config["SECRET_KEY"] = "queue-test-secret"
        cls.app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
        cls.app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
        cls.app.config["DB_WRITE_RETRY_ATTEMPTS"] = 1
        cls.app.config["DB_WRITE_RETRY_DELAY_SECONDS"] = 0
        cls.app.config["PING_POLL_INTERVAL_SECONDS"] = 3
        cls.app.config["SNMP_SCRAPE_INTERVAL"] = 30
        cls.app.config["POLLER_RUNNING_JOB_STALE_SECONDS"] = 600
        cls.app.config["POLLER_STALE_RECOVERY_INTERVAL_SECONDS"] = 30
        db.init_app(cls.app)
        with cls.app.app_context():
            db.create_all()

    @classmethod
    def tearDownClass(cls) -> None:
        with cls.app.app_context():
            db.session.remove()
            db.drop_all()

    def setUp(self) -> None:
        self._reset_scraper_runtime_state()
        with self.app.app_context():
            PollJobRun.query.delete()
            PollJob.query.delete()
            Device.query.delete()
            db.session.commit()

    def tearDown(self) -> None:
        self._reset_scraper_runtime_state()
        with self.app.app_context():
            db.session.remove()

    def _reset_scraper_runtime_state(self) -> None:
        snmp_scraper._stop_event.clear()
        with snmp_scraper._active_tasks_lock:
            snmp_scraper._active_tasks = 0
        with snmp_scraper._device_task_locks_lock:
            snmp_scraper._device_task_locks.clear()
        with snmp_scraper._poll_cache_lock:
            snmp_scraper._last_snmp_poll_at.clear()
            snmp_scraper._last_walk_at.clear()
        snmp_scraper._last_cleanup_window_start = None
        snmp_scraper._last_maintenance_skip_log_key = None
        snmp_scraper._last_runner_heartbeat_at = None
        snmp_scraper._last_running_job_recovery_at = None
        previous_executor = None
        with snmp_scraper._executor_lock:
            previous_executor = snmp_scraper._executor
            snmp_scraper._executor = None
        if previous_executor:
            previous_executor.shutdown(wait=False, cancel_futures=False)

    def _create_device(self, suffix: str = "1") -> Device:
        device = Device(
            hostname=f"device-{suffix}",
            ip_address=f"192.0.2.{suffix}",
            managament_ip=f"192.0.2.{suffix}",
            last_updated=datetime.utcnow(),
            status="Unknown",
            alive_check_method="ping",
        )
        db.session.add(device)
        db.session.commit()
        return device

    def _create_job(
        self,
        *,
        device_id: int,
        task_key: str,
        task_name: str | None = None,
        status: str = "queued",
        scheduled_for: datetime | None = None,
    ) -> PollJob:
        job = PollJob(
            device_id=device_id,
            task_key=task_key,
            task_name=task_name or task_key,
            status=status,
            scheduled_for=scheduled_for or datetime.utcnow(),
            started_at=datetime.utcnow() if status == "running" else None,
        )
        db.session.add(job)
        db.session.commit()
        return job

    def test_poll_job_run_records_success_and_finalizes_job(self) -> None:
        with self.app.app_context():
            device = self._create_device("11")
            job = self._create_job(device_id=device.id, task_key="ping")
            run_id = snmp_scraper._reserve_job(self.app, job.id)
            self.assertIsInstance(run_id, int)
            lock = threading.Lock()
            lock.acquire()
            snmp_scraper._run_job_task(
                self.app,
                device.id,
                lock,
                job.id,
                int(run_id),
                "ping",
                "ping",
                lambda _app, _device_id: None,
            )
            self.assertFalse(lock.locked())
            run = PollJobRun.query.get(run_id)
            self.assertIsNotNone(run)
            self.assertTrue(run.success)
            self.assertIsNotNone(run.ended_at)
            self.assertIsNone(run.error)
            self.assertIsNone(PollJob.query.get(job.id))

    def test_poll_job_run_records_failure_and_error(self) -> None:
        with self.app.app_context():
            device = self._create_device("12")
            job = self._create_job(device_id=device.id, task_key="snmp")
            run_id = snmp_scraper._reserve_job(self.app, job.id)
            self.assertIsInstance(run_id, int)
            lock = threading.Lock()
            lock.acquire()

            def _fail_task(_app, _device_id) -> None:
                raise RuntimeError("forced failure")

            snmp_scraper._run_job_task(
                self.app,
                device.id,
                lock,
                job.id,
                int(run_id),
                "snmp",
                "snmp",
                _fail_task,
            )
            self.assertFalse(lock.locked())
            run = PollJobRun.query.get(run_id)
            self.assertIsNotNone(run)
            self.assertFalse(run.success)
            self.assertIsNotNone(run.ended_at)
            self.assertIn("forced failure", str(run.error))
            self.assertIsNone(PollJob.query.get(job.id))

    def test_polling_status_includes_queue_lag_and_backlog_by_task(self) -> None:
        with self.app.app_context():
            device = self._create_device("13")
            now = datetime.utcnow()
            self._create_job(
                device_id=device.id,
                task_key="ping",
                status="queued",
                scheduled_for=now - timedelta(seconds=35),
            )
            self._create_job(
                device_id=device.id,
                task_key="snmp",
                status="queued",
                scheduled_for=now - timedelta(seconds=10),
            )
            self._create_job(
                device_id=device.id,
                task_key="snmp",
                status="queued",
                scheduled_for=now + timedelta(seconds=5),
            )
            self._create_job(
                device_id=device.id,
                task_key="ping",
                status="running",
                scheduled_for=now - timedelta(seconds=1),
            )
            status = snmp_scraper.get_polling_status()
            self.assertEqual(status.get("queued_jobs"), 3)
            self.assertEqual(status.get("running_jobs"), 1)
            backlog = status.get("queued_backlog_by_task")
            self.assertIsInstance(backlog, dict)
            self.assertEqual(backlog.get("ping"), 1)
            self.assertEqual(backlog.get("snmp"), 2)
            lag_seconds = status.get("queued_oldest_age_seconds")
            self.assertIsInstance(lag_seconds, int)
            self.assertGreaterEqual(int(lag_seconds), 25)
            self.assertTrue(status.get("queued_oldest_scheduled_for"))

    def test_poller_startup_smoke_check_reports_db_state(self) -> None:
        with self.app.app_context():
            ok, message = _run_startup_smoke_check(self.app)
            self.assertTrue(ok)
            self.assertIn("queued_jobs=", message)
            self.assertIn("running_jobs=", message)

    def test_dispatch_due_jobs_skips_when_shutdown_requested(self) -> None:
        with self.app.app_context():
            device = self._create_device("14")
            job = self._create_job(device_id=device.id, task_key="ping")
            job_id = int(job.id)
        snmp_scraper._stop_event.set()
        snmp_scraper._dispatch_due_jobs(self.app)
        with self.app.app_context():
            queued = PollJob.query.get(job_id)
            self.assertIsNotNone(queued)
            self.assertEqual(queued.status, "queued")
            self.assertEqual(PollJobRun.query.count(), 0)

    def test_stop_snmp_scraper_times_out_when_active_jobs_stuck(self) -> None:
        with snmp_scraper._active_tasks_lock:
            snmp_scraper._active_tasks = 1
        stopped = snmp_scraper.stop_snmp_scraper(self.app, wait_timeout=0.01)
        self.assertFalse(stopped)
        self.assertTrue(snmp_scraper._stop_event.is_set())

    def test_stop_snmp_scraper_succeeds_without_active_jobs(self) -> None:
        with snmp_scraper._active_tasks_lock:
            snmp_scraper._active_tasks = 0
        stopped = snmp_scraper.stop_snmp_scraper(self.app, wait_timeout=0.05)
        self.assertTrue(stopped)
        self.assertTrue(snmp_scraper._stop_event.is_set())


if __name__ == "__main__":
    unittest.main()
