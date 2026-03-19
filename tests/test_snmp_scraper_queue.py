import importlib.util
import sys
import threading
import types
import unittest
from datetime import datetime, timedelta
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
from poller import _run_startup_smoke_check
from yaar.extensions import db
from yaar.models import Device, PollJob, PollJobRun, PollerLease, PollerNode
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
        cls.app.config["POLL_STAGGER_ENABLED"] = True
        cls.app.config["POLLER_RUNNING_JOB_STALE_SECONDS"] = 600
        cls.app.config["POLLER_STALE_RECOVERY_INTERVAL_SECONDS"] = 30
        cls.app.config["POLLER_ROLE"] = "all"
        cls.app.config["POLLER_NODE_ID"] = "queue-test-node"
        cls.app.config["POLLER_NODE_NAME"] = "queue-test-node"
        cls.app.config["POLLER_GROUP"] = "default"
        cls.app.config["POLLER_GROUPS"] = ["default"]
        cls.app.config["POLLER_HEARTBEAT_SECONDS"] = 5
        cls.app.config["SCHEDULER_LEASE_SECONDS"] = 15
        cls.app.config["POLL_JOB_LEASE_SECONDS"] = 45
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
            PollerLease.query.delete()
            PollerNode.query.delete()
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
            if hasattr(snmp_scraper, "_active_tasks_by_pool"):
                snmp_scraper._active_tasks_by_pool = {"default": 0, "ping": 0}
        with snmp_scraper._device_task_locks_lock:
            snmp_scraper._device_task_locks.clear()
        if hasattr(snmp_scraper, "_poll_cache_lock"):
            with snmp_scraper._poll_cache_lock:
                if hasattr(snmp_scraper, "_last_snmp_poll_at"):
                    snmp_scraper._last_snmp_poll_at.clear()
                if hasattr(snmp_scraper, "_last_walk_at"):
                    snmp_scraper._last_walk_at.clear()
        for attr in (
            "_last_node_heartbeat_at",
            "_last_runner_heartbeat_at",
            "_last_stale_recovery_at",
            "_last_running_job_recovery_at",
        ):
            if hasattr(snmp_scraper, attr):
                setattr(snmp_scraper, attr, None)
        snmp_scraper._clear_poll_schedule_cache()
        snmp_scraper._last_cleanup_window_start = None
        snmp_scraper._last_maintenance_skip_log_key = None
        for attr in ("_scrape_thread", "_ping_thread", "_inventory_thread", "_ipam_thread", "_job_runner_thread"):
            if hasattr(snmp_scraper, attr):
                setattr(snmp_scraper, attr, None)
        previous_executors = []
        with snmp_scraper._executor_lock:
            if hasattr(snmp_scraper, "_executors"):
                previous_executors = list(snmp_scraper._executors.values())
                snmp_scraper._executors = {}
            elif hasattr(snmp_scraper, "_executor"):
                previous_executor = snmp_scraper._executor
                snmp_scraper._executor = None
                if previous_executor:
                    previous_executors = [previous_executor]
        for previous_executor in previous_executors:
            previous_executor.shutdown(wait=False, cancel_futures=False)

    def _create_device(
        self,
        suffix: str = "1",
        alive_check_method: str = "ping",
        *,
        poller_group: str = "default",
    ) -> Device:
        device = Device(
            hostname=f"device-{suffix}",
            ip_address=f"192.0.2.{suffix}",
            managament_ip=f"192.0.2.{suffix}",
            last_updated=datetime.utcnow(),
            status="Unknown",
            alive_check_method=alive_check_method,
            poller_group=poller_group,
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
        poller_group: str = "default",
        claimed_by_node_id: str | None = None,
        lease_expires_at: datetime | None = None,
        claim_token: str | None = None,
        runner_node_id: str | None = None,
        started_at: datetime | None = None,
    ) -> PollJob:
        job = PollJob(
            device_id=device_id,
            task_key=task_key,
            task_name=task_name or task_key,
            status=status,
            poller_group=poller_group,
            scheduled_for=scheduled_for or datetime.utcnow(),
            started_at=(started_at or datetime.utcnow()) if status == "running" else None,
            claimed_by_node_id=claimed_by_node_id,
            lease_expires_at=lease_expires_at,
            claim_token=claim_token,
        )
        db.session.add(job)
        db.session.flush()
        if status == "running":
            run = PollJobRun(
                job_id=job.id,
                device_id=device_id,
                task_key=task_key,
                runner_node_id=runner_node_id,
                started_at=job.started_at or datetime.utcnow(),
            )
            db.session.add(run)
        db.session.commit()
        return job

    def test_poll_job_run_records_success_and_finalizes_job(self) -> None:
        with self.app.app_context():
            device = self._create_device("11")
            job = self._create_job(device_id=device.id, task_key="ping")
            run_id, claim_token = snmp_scraper._reserve_job(
                self.app,
                job.id,
                node_id="queue-test-node",
                lease_seconds=45,
            )
            self.assertIsInstance(run_id, int)
            self.assertTrue(claim_token)
            lock = threading.Lock()
            lock.acquire()
            snmp_scraper._run_job_task(
                self.app,
                device.id,
                lock,
                job.id,
                int(run_id),
                str(claim_token),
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
            run_id, claim_token = snmp_scraper._reserve_job(
                self.app,
                job.id,
                node_id="queue-test-node",
                lease_seconds=45,
            )
            self.assertIsInstance(run_id, int)
            self.assertTrue(claim_token)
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
                str(claim_token),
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

    def test_scheduler_node_lease_is_single_owner(self) -> None:
        self.app.config["POLLER_ROLE"] = "scheduler"
        self.app.config["POLLER_NODE_ID"] = "queue-test-node-a"
        self.app.config["POLLER_NODE_NAME"] = "queue-test-node-a"
        with self.app.app_context():
            first = snmp_scraper._scheduler_node_is_leader(self.app)
            self.assertTrue(first)
            lease = PollerLease.query.get("scheduler")
            self.assertIsNotNone(lease)
            self.assertEqual(lease.holder_node_id, "queue-test-node-a")
            node = PollerNode.query.get("queue-test-node-a")
            self.assertIsNotNone(node)
            self.assertEqual(node.role, "scheduler")

        self.app.config["POLLER_NODE_ID"] = "queue-test-node-b"
        self.app.config["POLLER_NODE_NAME"] = "queue-test-node-b"
        with self.app.app_context():
            second = snmp_scraper._scheduler_node_is_leader(self.app)
            self.assertFalse(second)
            lease = PollerLease.query.get("scheduler")
            self.assertIsNotNone(lease)
            self.assertEqual(lease.holder_node_id, "queue-test-node-a")

    def test_recover_incomplete_jobs_requeues_expired_leases(self) -> None:
        expired_at = datetime.utcnow() - timedelta(seconds=5)
        with self.app.app_context():
            device = self._create_device("19")
            job = self._create_job(
                device_id=device.id,
                task_key="snmp",
                task_name="snmp",
                status="running",
                scheduled_for=expired_at,
                poller_group="default",
                claimed_by_node_id="queue-test-node-a",
                lease_expires_at=expired_at,
                claim_token="expired-token",
                runner_node_id="queue-test-node-a",
            )
            run = PollJobRun.query.filter_by(job_id=job.id).first()
            self.assertIsNotNone(run)
            recovered_jobs, recovered_runs = snmp_scraper._recover_incomplete_jobs(self.app)
            self.assertEqual(recovered_jobs, 1)
            self.assertEqual(recovered_runs, 1)
            db.session.expire_all()
            requeued = PollJob.query.get(job.id)
            self.assertIsNotNone(requeued)
            self.assertEqual(requeued.status, "queued")
            self.assertIsNone(requeued.claimed_by_node_id)
            self.assertIsNone(requeued.lease_expires_at)
            self.assertIsNone(requeued.claim_token)
            run = PollJobRun.query.filter_by(job_id=job.id).first()
            self.assertIsNotNone(run)
            self.assertIsNotNone(run.ended_at)
            self.assertFalse(run.success)
            self.assertIn("lease expired", str(run.error or "").lower())

    def test_enqueue_poll_job_applies_device_poller_group(self) -> None:
        with self.app.app_context():
            device = self._create_device("24", poller_group="remote-ot")
            queued = snmp_scraper.enqueue_poll_job(
                self.app,
                device.id,
                "snmp",
                "snmp",
                poller_group=None,
            )
            self.assertTrue(queued)
            job = PollJob.query.filter_by(device_id=device.id, task_key="snmp").first()
            self.assertIsNotNone(job)
            self.assertEqual(job.poller_group, "remote-ot")

    def test_dispatch_due_jobs_reserves_ping_capacity(self) -> None:
        with self.app.app_context():
            self.app.config["POLL_MAX_WORKERS"] = 1
            self.app.config["PING_MAX_WORKERS"] = 1
            ping_device = self._create_device("51", alive_check_method="snmpv2")
            second_ping_device = self._create_device("52", alive_check_method="ping")
            snmp_device = self._create_device("53", alive_check_method="snmpv2")
            self._create_job(device_id=ping_device.id, task_key="ping")
            self._create_job(device_id=second_ping_device.id, task_key="ping")
            self._create_job(device_id=snmp_device.id, task_key="snmp")
            self._create_job(device_id=snmp_device.id, task_key="inventory")
            dispatched: list[str] = []

            def _record_dispatch(
                _app,
                _device_id,
                _device_count,
                lock,
                _job_id,
                _run_id,
                _claim_token,
                task_key,
                _task_name,
                _task_fn,
            ) -> bool:
                dispatched.append(task_key)
                lock.release()
                return True

            with patch.object(
                snmp_scraper,
                "_submit_job_task",
                side_effect=_record_dispatch,
            ):
                snmp_scraper._dispatch_due_jobs(self.app)

            self.assertEqual(dispatched.count("ping"), 1)
            self.assertEqual(dispatched.count("snmp"), 1)
            self.assertNotIn("inventory", dispatched)

    def test_dispatch_due_jobs_allows_ping_when_non_ping_lane_is_busy(self) -> None:
        with self.app.app_context():
            self.app.config["POLL_MAX_WORKERS"] = 1
            self.app.config["PING_MAX_WORKERS"] = 1
            device = self._create_device("61", alive_check_method="snmpv2")
            self._create_job(device_id=device.id, task_key="ping")
            self._create_job(
                device_id=device.id,
                task_key="snmp",
                status="running",
                lease_expires_at=datetime.utcnow() + timedelta(minutes=5),
                claim_token="running-snmp",
                runner_node_id="queue-test-node",
            )
            dispatched: list[str] = []

            def _record_dispatch(
                _app,
                _device_id,
                _device_count,
                lock,
                _job_id,
                _run_id,
                _claim_token,
                task_key,
                _task_name,
                _task_fn,
            ) -> bool:
                dispatched.append(task_key)
                lock.release()
                return True

            with patch.object(
                snmp_scraper,
                "_submit_job_task",
                side_effect=_record_dispatch,
            ):
                snmp_scraper._dispatch_due_jobs(self.app)

            self.assertEqual(dispatched, ["ping"])

    def test_dispatch_due_jobs_keeps_non_ping_lane_serialized_per_device(self) -> None:
        with self.app.app_context():
            self.app.config["POLL_MAX_WORKERS"] = 1
            device = self._create_device("62", alive_check_method="snmpv2")
            queued_inventory = self._create_job(device_id=device.id, task_key="inventory")
            self._create_job(
                device_id=device.id,
                task_key="snmp",
                status="running",
                lease_expires_at=datetime.utcnow() + timedelta(minutes=5),
                claim_token="running-snmp",
                runner_node_id="queue-test-node",
            )

            with patch.object(snmp_scraper, "_submit_job_task") as submit_mock:
                snmp_scraper._dispatch_due_jobs(self.app)

            submit_mock.assert_not_called()
            refreshed_job = PollJob.query.get(queued_inventory.id)
            self.assertIsNotNone(refreshed_job)
            self.assertEqual(refreshed_job.status, "queued")

    def test_recover_incomplete_jobs_requeues_duplicate_running_jobs_per_device_lane(self) -> None:
        with self.app.app_context():
            device = self._create_device("63", alive_check_method="snmpv2")
            now = datetime.utcnow()
            older = self._create_job(
                device_id=device.id,
                task_key="snmp",
                status="running",
                started_at=now - timedelta(minutes=3),
                lease_expires_at=now + timedelta(minutes=5),
                claim_token="older-snmp",
                runner_node_id="queue-test-node",
            )
            newer = self._create_job(
                device_id=device.id,
                task_key="inventory",
                status="running",
                started_at=now - timedelta(seconds=5),
                lease_expires_at=now + timedelta(minutes=5),
                claim_token="newer-inventory",
                runner_node_id="queue-test-node",
            )

            recovered_jobs, recovered_runs = snmp_scraper._recover_incomplete_jobs(self.app)

            self.assertEqual(recovered_jobs, 1)
            self.assertEqual(recovered_runs, 1)
            db.session.expire_all()
            recovered = PollJob.query.get(older.id)
            self.assertIsNotNone(recovered)
            self.assertEqual(recovered.status, "queued")
            self.assertIsNone(recovered.claimed_by_node_id)
            self.assertIsNone(recovered.lease_expires_at)
            self.assertIsNone(recovered.claim_token)
            still_running = PollJob.query.get(newer.id)
            self.assertIsNotNone(still_running)
            self.assertEqual(still_running.status, "running")
            recovered_run = PollJobRun.query.filter_by(job_id=older.id).first()
            self.assertIsNotNone(recovered_run)
            self.assertIsNotNone(recovered_run.ended_at)
            self.assertFalse(recovered_run.success)
            self.assertIn("duplicate running job", str(recovered_run.error or "").lower())

    def test_run_ping_cycle_staggers_jobs_across_interval_slots(self) -> None:
        self.app.config["PING_POLL_INTERVAL_SECONDS"] = 5
        self.app.config["POLL_STAGGER_ENABLED"] = True
        with self.app.app_context():
            first = self._create_device("21")
            second = self._create_device("22")
            third = self._create_device("23")
            snmp_scraper.run_ping_cycle(self.app)
            jobs = (
                PollJob.query.filter_by(task_key="ping")
                .order_by(PollJob.scheduled_for.asc(), PollJob.device_id.asc())
                .all()
            )
            self.assertEqual(len(jobs), 3)
            base = jobs[0].scheduled_for
            self.assertIsNotNone(base)
            offsets = [
                int((job.scheduled_for - base).total_seconds())
                for job in jobs
                if job.scheduled_for is not None
            ]
            self.assertEqual(offsets, [0, 1, 2])
            self.assertEqual([job.device_id for job in jobs], [first.id, second.id, third.id])

    def test_run_ping_cycle_reuses_slots_when_devices_exceed_interval(self) -> None:
        self.app.config["PING_POLL_INTERVAL_SECONDS"] = 3
        self.app.config["POLL_STAGGER_ENABLED"] = True
        with self.app.app_context():
            for suffix in ("31", "32", "33", "34", "35"):
                self._create_device(suffix)
            snmp_scraper.run_ping_cycle(self.app)
            jobs = (
                PollJob.query.filter_by(task_key="ping")
                .order_by(PollJob.scheduled_for.asc(), PollJob.device_id.asc())
                .all()
            )
            self.assertEqual(len(jobs), 5)
            base = jobs[0].scheduled_for
            self.assertIsNotNone(base)
            offsets = [
                int((job.scheduled_for - base).total_seconds())
                for job in jobs
                if job.scheduled_for is not None
            ]
            self.assertEqual(offsets, [0, 0, 1, 1, 2])

    def test_run_scrape_cycle_enqueues_next_slot_even_when_last_poll_is_recent(self) -> None:
        self.app.config["SNMP_SCRAPE_INTERVAL"] = 30
        self.app.config["POLL_STAGGER_ENABLED"] = True
        with self.app.app_context():
            device = self._create_device("41", alive_check_method="snmpv2")
            device.last_snmp_poll_at = datetime.utcnow()
            db.session.commit()
            snmp_scraper.run_scrape_cycle(self.app)
            jobs = PollJob.query.filter_by(task_key="snmp").all()
            self.assertEqual(len(jobs), 1)
            self.assertEqual(jobs[0].device_id, device.id)
            self.assertIsNotNone(jobs[0].scheduled_for)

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
        with self.app.app_context():
            stopped = snmp_scraper.stop_snmp_scraper(self.app, wait_timeout=0.05)
        self.assertTrue(stopped)
        self.assertTrue(snmp_scraper._stop_event.is_set())


if __name__ == "__main__":
    unittest.main()
