import json
import logging
import os
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from pathlib import Path

from flask import current_app
from sqlalchemy import func, text
from sqlalchemy.exc import OperationalError

from yaar.app_config import apply_app_config, configure_logging, load_config
from yaar.extensions import db
from yaar.health_checks import (
    apply_device_poll_result,
    apply_snmp_walk_data,
    build_poll_snapshot,
    collect_device_poll,
    collect_snmp_walk_data,
)
from yaar.ipam_service import apply_scan_results, scan_network_hosts
from yaar.models import (
    Device,
    DeviceInterfaceSample,
    DevicePingSample,
    DeviceSnmpSample,
    DeviceSnmpWalk,
    IpamNetwork,
    AuditEvent,
    PollJob,
    PollJobRun,
    PollerCommand,
    PollerState,
    SecretStore,
)
from yaar.socketio_events import emit_device_update

logger = logging.getLogger(__name__)

_scrape_thread = None
_ping_thread = None
_job_runner_thread = None
_stop_event = threading.Event()

_executor = None
_executor_lock = threading.Lock()
_active_tasks = 0
_active_tasks_lock = threading.Lock()

_db_write_lock = threading.Lock()
_device_task_locks: dict[int, dict[str, threading.Lock]] = {}
_device_task_locks_lock = threading.Lock()

_poll_cache_lock = threading.Lock()
_last_snmp_poll_at: dict[int, datetime] = {}
_last_walk_at: dict[int, datetime] = {}
_last_cleanup_window_start: datetime | None = None
_last_maintenance_skip_log_key: tuple[str, datetime | None] | None = None
_last_runner_heartbeat_at: datetime | None = None


def _get_device_task_lock(device_id: int, task_key: str) -> threading.Lock:
    with _device_task_locks_lock:
        device_locks = _device_task_locks.get(device_id)
        if device_locks is None:
            device_locks = {}
            _device_task_locks[device_id] = device_locks
        lock = device_locks.get(task_key)
        if lock is None:
            lock = threading.Lock()
            device_locks[task_key] = lock
        return lock


def acquire_device_task_lock(device_id: int, task_key: str) -> threading.Lock | None:
    lock = _get_device_task_lock(device_id, task_key)
    if not lock.acquire(blocking=False):
        return None
    return lock


def release_device_task_lock(lock: threading.Lock | None) -> None:
    if lock:
        lock.release()


def db_write_lock() -> threading.Lock:
    return _db_write_lock


def commit_with_retry(app, action: str) -> bool:
    return _commit_with_retry(app, action)


def get_polling_status() -> dict[str, object]:
    ping_active = 0
    snmp_active = 0
    ping_loop_running = bool(_ping_thread and _ping_thread.is_alive())
    snmp_loop_running = bool(_scrape_thread and _scrape_thread.is_alive())
    with _device_task_locks_lock:
        for task_locks in _device_task_locks.values():
            ping_lock = task_locks.get("ping")
            if ping_lock and ping_lock.locked():
                ping_active += 1
            snmp_lock = task_locks.get("snmp")
            if snmp_lock and snmp_lock.locked():
                snmp_active += 1
    with _executor_lock:
        worker_max = getattr(_executor, "_max_workers", None) if _executor else None
    with _active_tasks_lock:
        active_workers = _active_tasks
    queued_jobs = None
    running_jobs = None
    queue_lag_seconds = None
    queue_oldest_scheduled_for = None
    queue_backlog_by_task: dict[str, int] = {}
    try:
        queued_jobs = PollJob.query.filter_by(status="queued").count()
        running_jobs = PollJob.query.filter_by(status="running").count()
        oldest_queued = (
            PollJob.query.filter_by(status="queued")
            .order_by(PollJob.scheduled_for.asc())
            .first()
        )
        if oldest_queued and oldest_queued.scheduled_for:
            queue_lag_seconds = max(
                0,
                int(
                    (
                        datetime.utcnow()
                        - oldest_queued.scheduled_for
                    ).total_seconds()
                ),
            )
            queue_oldest_scheduled_for = oldest_queued.scheduled_for.isoformat()
        backlog_rows = (
            db.session.query(PollJob.task_key, func.count(PollJob.id))
            .filter(PollJob.status == "queued")
            .group_by(PollJob.task_key)
            .all()
        )
        queue_backlog_by_task = {
            str(task_key or "unknown"): int(count or 0)
            for task_key, count in backlog_rows
        }
    except Exception:
        queued_jobs = None
        running_jobs = None
        queue_lag_seconds = None
        queue_oldest_scheduled_for = None
        queue_backlog_by_task = {}
    try:
        ping_interval = int(
            current_app.config.get("PING_POLL_INTERVAL_SECONDS", 3)
        )
        snmp_interval = int(
            current_app.config.get("SNMP_SCRAPE_INTERVAL", 30)
        )
        ping_cutoff = datetime.utcnow() - timedelta(
            seconds=max(5, ping_interval * 2)
        )
        snmp_cutoff = datetime.utcnow() - timedelta(
            seconds=max(10, snmp_interval * 2)
        )
        state = PollerState.query.get(1)
        if state:
            if not ping_loop_running and state.last_ping_at:
                ping_loop_running = state.last_ping_at >= ping_cutoff
            if not snmp_loop_running and state.last_snmp_at:
                snmp_loop_running = state.last_snmp_at >= snmp_cutoff
    except Exception:
        pass

    return {
        "ping_loop_running": ping_loop_running,
        "snmp_loop_running": snmp_loop_running,
        "ping_active_tasks": ping_active,
        "snmp_active_tasks": snmp_active,
        "active_tasks": ping_active + snmp_active,
        "worker_max": worker_max,
        "runtime_threads": threading.active_count(),
        "active_workers": active_workers,
        "queued_jobs": queued_jobs,
        "running_jobs": running_jobs,
        "queued_oldest_age_seconds": queue_lag_seconds,
        "queued_oldest_scheduled_for": queue_oldest_scheduled_for,
        "queued_backlog_by_task": queue_backlog_by_task,
    }


def _ensure_executor(app, device_count: int) -> ThreadPoolExecutor:
    global _executor
    with _executor_lock:
        if _executor:
            return _executor
        max_workers = int(app.config.get("POLL_MAX_WORKERS", 0) or 0)
        if max_workers <= 0:
            max_workers = max(1, device_count * 2)
        global_max, _per_device = _get_poll_limits(app)
        if global_max > 0:
            max_workers = min(max_workers, global_max)
        _executor = ThreadPoolExecutor(
            max_workers=max_workers,
            thread_name_prefix="poller",
        )
        return _executor


def _reset_executor() -> None:
    _shutdown_executor(wait=False, cancel_futures=False)


def _shutdown_executor(*, wait: bool, cancel_futures: bool) -> None:
    global _executor
    previous_executor = None
    with _executor_lock:
        previous_executor = _executor
        _executor = None
    if not previous_executor:
        return
    try:
        previous_executor.shutdown(wait=wait, cancel_futures=cancel_futures)
    except TypeError:
        previous_executor.shutdown(wait=wait)
    except Exception:
        logger.exception("Failed to shutdown poller executor.")


def _get_poll_limits(app) -> tuple[int, int]:
    global_max = int(app.config.get("POLL_GLOBAL_MAX_CONCURRENCY", 0) or 0)
    per_device = int(app.config.get("POLL_PER_DEVICE_MAX_CONCURRENCY", 1) or 1)
    if per_device <= 0:
        per_device = 1
    return global_max, per_device


def _submit_device_task(
    app,
    device_id: int,
    device_count: int,
    task_name: str,
    task_key: str,
    task_fn,
) -> bool:
    lock = _get_device_task_lock(device_id, task_key)
    if not lock.acquire(blocking=False):
        logger.info(
            "%s skipped for device %s; previous %s still running.",
            task_name,
            device_id,
            task_name,
        )
        return False
    executor = _ensure_executor(app, device_count)
    try:
        with _active_tasks_lock:
            global _active_tasks
            _active_tasks += 1
        executor.submit(_run_device_task, app, device_id, lock, task_name, task_fn)
        return True
    except Exception:
        with _active_tasks_lock:
            _active_tasks = max(0, _active_tasks - 1)
        lock.release()
        logger.exception("Failed to schedule %s for device %s.", task_name, device_id)
        return False


def _run_device_task(app, device_id: int, lock: threading.Lock, task_name: str, task_fn) -> None:
    try:
        with app.app_context():
            task_fn(app, device_id)
    except Exception:
        logger.exception("%s task failed for device %s.", task_name, device_id)
    finally:
        try:
            db.session.remove()
        except Exception:
            pass
        lock.release()
        with _active_tasks_lock:
            global _active_tasks
            _active_tasks = max(0, _active_tasks - 1)


def _commit_with_retry(app, action: str) -> bool:
    attempts = int(app.config.get("DB_WRITE_RETRY_ATTEMPTS", 3))
    delay = float(app.config.get("DB_WRITE_RETRY_DELAY_SECONDS", 1))
    for attempt in range(1, attempts + 1):
        try:
            db.session.commit()
            return True
        except OperationalError:
            db.session.rollback()
            if attempt >= attempts:
                logger.exception("Database commit failed during %s.", action)
                return False
            sleep_seconds = delay * attempt
            logger.warning(
                "Database busy during %s. Retrying in %.2fs.",
                action,
                sleep_seconds,
            )
            time.sleep(sleep_seconds)
    return False


def _get_last_snmp_poll(device_id: int) -> datetime | None:
    with _poll_cache_lock:
        return _last_snmp_poll_at.get(device_id)


def _set_last_snmp_poll(device_id: int, timestamp: datetime) -> None:
    with _poll_cache_lock:
        _last_snmp_poll_at[device_id] = timestamp


def _get_last_walk(device_id: int) -> datetime | None:
    with _poll_cache_lock:
        return _last_walk_at.get(device_id)


def _set_last_walk(device_id: int, timestamp: datetime) -> None:
    with _poll_cache_lock:
        _last_walk_at[device_id] = timestamp


def _device_active_count(device_id: int) -> int:
    with _device_task_locks_lock:
        task_locks = _device_task_locks.get(device_id, {})
        return sum(1 for lock in task_locks.values() if lock.locked())


def _active_task_count() -> int:
    with _active_tasks_lock:
        return _active_tasks


def _poll_shutdown_timeout_seconds(app) -> float:
    try:
        configured = float(
            app.config.get("POLLER_SHUTDOWN_TIMEOUT_SECONDS", 0) or 0
        )
    except (TypeError, ValueError):
        configured = 0.0
    if configured > 0:
        return max(1.0, configured)
    try:
        timeout_seconds = float(app.config.get("SNMP_TIMEOUT_SECONDS", 1) or 1)
    except (TypeError, ValueError):
        timeout_seconds = 1.0
    return max(1.0, timeout_seconds)


def _recover_incomplete_jobs(app) -> tuple[int, int]:
    """Requeue stale running jobs left behind by unclean shutdowns."""
    now = datetime.utcnow()
    with app.app_context():
        with _db_write_lock:
            stale_jobs = PollJob.query.filter_by(status="running").all()
            if not stale_jobs:
                return 0, 0
            stale_job_ids = [int(job.id) for job in stale_jobs if job.id is not None]
            for job in stale_jobs:
                job.status = "queued"
                job.started_at = None
                job.scheduled_for = now

            recovered_runs = []
            if stale_job_ids:
                recovered_runs = (
                    PollJobRun.query.filter(
                        PollJobRun.job_id.in_(stale_job_ids),
                        PollJobRun.ended_at.is_(None),
                    ).all()
                )
                for run in recovered_runs:
                    run.ended_at = now
                    run.success = False
                    run.error = "Recovered on startup after unclean shutdown."
            if not _commit_with_retry(app, "startup stale poll job recovery"):
                db.session.rollback()
                return 0, 0
            return len(stale_jobs), len(recovered_runs)


def enqueue_poll_job(
    app,
    device_id: int,
    task_key: str,
    task_name: str,
    *,
    scheduled_for: datetime | None = None,
    priority: int = 0,
) -> bool:
    if _stop_event.is_set():
        logger.debug(
            "Skipping poll enqueue during shutdown. device_id=%s task=%s",
            device_id,
            task_key,
        )
        return False
    scheduled_for = scheduled_for or datetime.utcnow()
    with app.app_context():
        with _db_write_lock:
            queued = (
                PollJob.query.filter_by(
                    device_id=device_id,
                    task_key=task_key,
                    status="queued",
                )
                .order_by(PollJob.scheduled_for.asc())
                .first()
            )
            if queued:
                if scheduled_for < queued.scheduled_for:
                    queued.scheduled_for = scheduled_for
                queued.priority = max(queued.priority, priority)
                return _commit_with_retry(app, "poll job coalesce")

            running = (
                PollJob.query.filter_by(
                    device_id=device_id,
                    task_key=task_key,
                    status="running",
                )
                .order_by(PollJob.started_at.asc())
                .first()
            )
            if running:
                job = PollJob(
                    device_id=device_id,
                    task_key=task_key,
                    task_name=task_name,
                    status="queued",
                    scheduled_for=scheduled_for,
                    priority=priority,
                )
                db.session.add(job)
                return _commit_with_retry(app, "poll job enqueue")

            job = PollJob(
                device_id=device_id,
                task_key=task_key,
                task_name=task_name,
                status="queued",
                scheduled_for=scheduled_for,
                priority=priority,
            )
            db.session.add(job)
            return _commit_with_retry(app, "poll job enqueue")


def _reserve_job(app, job_id: int) -> int | None:
    now = datetime.utcnow()
    with _db_write_lock:
        job = PollJob.query.get(job_id)
        if not job or job.status != "queued":
            db.session.rollback()
            return None
        job.status = "running"
        job.started_at = now
        job.attempts = (job.attempts or 0) + 1
        run = PollJobRun(
            job_id=job.id,
            device_id=job.device_id,
            task_key=job.task_key,
            started_at=now,
        )
        db.session.add(run)
        if not _commit_with_retry(app, "poll job reserve"):
            return None
        if run.id is None:
            logger.warning("Poll job %s reserved but run id was not created.", job_id)
            return None
        return int(run.id)


def _defer_job(app, job_id: int, delay_seconds: int = 5) -> None:
    with _db_write_lock:
        job = PollJob.query.get(job_id)
        if not job or job.status != "queued":
            db.session.rollback()
            return
        job.scheduled_for = datetime.utcnow() + timedelta(seconds=delay_seconds)
        _commit_with_retry(app, "poll job defer")


def _submit_job_task(
    app,
    device_id: int,
    device_count: int,
    lock: threading.Lock,
    job_id: int,
    run_id: int,
    task_key: str,
    task_name: str,
    task_fn,
) -> bool:
    executor = _ensure_executor(app, device_count)
    try:
        with _active_tasks_lock:
            global _active_tasks
            _active_tasks += 1
        executor.submit(
            _run_job_task,
            app,
            device_id,
            lock,
            job_id,
            run_id,
            task_key,
            task_name,
            task_fn,
        )
        return True
    except Exception:
        with _active_tasks_lock:
            _active_tasks = max(0, _active_tasks - 1)
        lock.release()
        try:
            _mark_job_run_failed(
                app,
                job_id,
                run_id,
                task_key,
                "Task dispatch to executor failed.",
            )
        except Exception:
            logger.exception(
                "Failed to record dispatch failure for job %s.", job_id
            )
        logger.exception("Failed to dispatch job %s for device %s.", job_id, device_id)
        return False


def _mark_job_run_failed(
    app,
    job_id: int,
    run_id: int,
    task_key: str,
    error: str,
) -> None:
    ended_at = datetime.utcnow()
    with _db_write_lock:
        run = PollJobRun.query.get(run_id)
        if run:
            run.ended_at = ended_at
            run.success = False
            run.error = (error or "Unknown job failure.")[:255]
        job = PollJob.query.get(job_id)
        if job:
            db.session.delete(job)
        _commit_with_retry(app, "poll job dispatch failure")
    _touch_poller_state(app, task_key)


def _run_job_task(
    app,
    device_id: int,
    lock: threading.Lock,
    job_id: int,
    run_id: int,
    task_key: str,
    task_name: str,
    task_fn,
) -> None:
    success = False
    error: str | None = None
    try:
        with app.app_context():
            task_fn(app, device_id)
        success = True
    except Exception as exc:
        error = str(exc)
        logger.exception("%s job failed for device %s.", task_name, device_id)
    finally:
        try:
            with app.app_context():
                with _db_write_lock:
                    ended_at = datetime.utcnow()
                    run = PollJobRun.query.get(run_id)
                    if run:
                        run.ended_at = ended_at
                        run.success = success
                        run.error = ((error or "")[:255] or None)
                    job = PollJob.query.get(job_id)
                    if job:
                        db.session.delete(job)
                    _commit_with_retry(app, "poll job finalize")
                _touch_poller_state(app, task_key)
        except Exception:
            logger.exception("Failed to finalize job %s.", job_id)
        try:
            db.session.remove()
        except Exception:
            pass
        lock.release()
        with _active_tasks_lock:
            global _active_tasks
            _active_tasks = max(0, _active_tasks - 1)


def _touch_poller_state(app, task_key: str) -> None:
    now = datetime.utcnow()
    with _db_write_lock:
        state = PollerState.query.get(1)
        if not state:
            state = PollerState(id=1)
            db.session.add(state)
        if task_key == "ping":
            state.last_ping_at = now
        elif task_key == "snmp":
            state.last_snmp_at = now
        elif task_key == "walk":
            state.last_walk_at = now
        elif task_key == "ipam":
            state.last_ipam_scan_at = now
        state.updated_at = now
        _commit_with_retry(app, "poller heartbeat")


def _heartbeat_poller_runner(app, min_interval_seconds: int = 15) -> None:
    global _last_runner_heartbeat_at
    now = datetime.utcnow()
    if _last_runner_heartbeat_at and (
        now - _last_runner_heartbeat_at
    ).total_seconds() < max(1, min_interval_seconds):
        return
    with _db_write_lock:
        state = PollerState.query.get(1)
        if not state:
            state = PollerState(id=1)
            db.session.add(state)
        state.updated_at = now
        if _commit_with_retry(app, "poller runner heartbeat"):
            _last_runner_heartbeat_at = now


def _dispatch_due_jobs(app) -> None:
    with app.app_context():
        if _stop_event.is_set():
            return
        now = datetime.utcnow()
        global_max, per_device_max = _get_poll_limits(app)
        with _active_tasks_lock:
            active = _active_tasks
        if global_max > 0:
            available = max(0, global_max - active)
            if available <= 0:
                return
        else:
            available = None

        query = (
            PollJob.query.filter_by(status="queued")
            .filter(PollJob.scheduled_for <= now)
            .order_by(PollJob.priority.desc(), PollJob.scheduled_for.asc())
        )
        if available is not None:
            query = query.limit(available)
        jobs = query.all()
        if not jobs:
            return

        device_count = Device.query.count() or len(jobs)
        dispatch_map = {
            "ping": _execute_ping_task,
            "snmp": _execute_snmp_task,
            "walk": _execute_walk_task,
        }

        for job in jobs:
            if _stop_event.is_set():
                break
            if (
                per_device_max > 0
                and _device_active_count(job.device_id) >= per_device_max
            ):
                _defer_job(app, job.id, delay_seconds=5)
                continue
            lock = acquire_device_task_lock(job.device_id, job.task_key)
            if not lock:
                _defer_job(app, job.id, delay_seconds=5)
                continue
            task_fn = dispatch_map.get(job.task_key)
            if not task_fn:
                logger.warning(
                    "No task handler for job %s (%s).",
                    job.id,
                    job.task_key,
                )
                _defer_job(app, job.id, delay_seconds=30)
                release_device_task_lock(lock)
                continue
            run_id = _reserve_job(app, job.id)
            if run_id is None:
                release_device_task_lock(lock)
                continue
            if _stop_event.is_set():
                _mark_job_run_failed(
                    app,
                    job.id,
                    int(run_id),
                    job.task_key,
                    "Poller shutdown requested before dispatch.",
                )
                release_device_task_lock(lock)
                continue
            _submit_job_task(
                app,
                job.device_id,
                device_count,
                lock,
                job.id,
                run_id,
                job.task_key,
                job.task_name,
                task_fn,
            )


def _job_runner_loop(app) -> None:
    while not _stop_event.is_set():
        try:
            with app.app_context():
                _heartbeat_poller_runner(app)
            _process_poller_commands(app)
            _dispatch_due_jobs(app)
        except Exception:
            logger.exception("Poll job dispatch loop failed.")
        _stop_event.wait(1)


def _reload_runtime_config(app) -> tuple[bool, str]:
    tracked_keys = (
        "SNMP_SCRAPE_INTERVAL",
        "PING_POLL_INTERVAL_SECONDS",
        "SNMP_TIMEOUT_SECONDS",
        "SNMP_RETRIES",
        "POLL_MAX_WORKERS",
        "POLL_GLOBAL_MAX_CONCURRENCY",
        "POLL_PER_DEVICE_MAX_CONCURRENCY",
        "POLLER_SHUTDOWN_TIMEOUT_SECONDS",
        "SNMP_SCHEDULER_ENABLED",
        "MAINTENANCE_WINDOW_START",
        "MAINTENANCE_WINDOW_END",
        "MAINTENANCE_TIMEZONE",
    )
    before = {key: app.config.get(key) for key in tracked_keys}
    try:
        config = load_config()
        apply_app_config(app, config)
        configure_logging(config)
        _reset_executor()
    except Exception as exc:
        logger.exception("Poller runtime config reload failed.")
        return False, f"Poller config reload failed: {exc}"
    after = {key: app.config.get(key) for key in tracked_keys}
    changes = {
        key: (before.get(key), after.get(key))
        for key in tracked_keys
        if before.get(key) != after.get(key)
    }
    if changes:
        logger.debug("Poller runtime config changes applied: %s", changes)
    else:
        logger.debug("Poller runtime config reload found no runtime changes.")
    logger.info("Poller runtime config reloaded via IPC command.")
    return True, "Poller config reloaded."


def _reserve_next_poller_command(app) -> tuple[int, str, str] | None:
    with _db_write_lock:
        command = (
            PollerCommand.query.filter_by(status="queued")
            .order_by(PollerCommand.created_at.asc(), PollerCommand.id.asc())
            .first()
        )
        if not command:
            db.session.rollback()
            return None
        command.status = "running"
        command.started_at = datetime.utcnow()
        command.completed_at = None
        command.result_message = None
        command.error_message = None
        if not _commit_with_retry(app, "poller command reserve"):
            return None
        action = (command.action or "").strip().lower()
        source = (command.source or "").strip().lower() or "unknown"
        logger.debug(
            "Reserved poller command id=%s action=%s source=%s",
            command.id,
            action,
            source,
        )
        return command.id, action, source


def _finalize_poller_command(app, command_id: int, ok: bool, message: str) -> None:
    with _db_write_lock:
        command = PollerCommand.query.get(command_id)
        if not command:
            db.session.rollback()
            return
        command.status = "completed" if ok else "failed"
        command.completed_at = datetime.utcnow()
        if ok:
            command.result_message = (message or "").strip() or "Completed."
            command.error_message = None
        else:
            command.result_message = None
            command.error_message = (message or "").strip() or "Failed."
        _commit_with_retry(app, "poller command finalize")
    logger.debug(
        "Finalized poller command id=%s status=%s message=%s",
        command_id,
        "completed" if ok else "failed",
        message,
    )


def _process_poller_commands(app) -> None:
    with app.app_context():
        while not _stop_event.is_set():
            reserved = _reserve_next_poller_command(app)
            if not reserved:
                return
            command_id, action, source = reserved
            logger.info(
                "Processing poller command id=%s action=%s source=%s",
                command_id,
                action,
                source,
            )
            if action == "reload_config":
                ok, message = _reload_runtime_config(app)
            else:
                ok, message = False, f"Unsupported poller command action: {action}"
            _finalize_poller_command(app, command_id, ok, message)

def _is_snmp_sample(sample: DeviceSnmpSample) -> bool:
    if not sample or not isinstance(sample.data, dict):
        return False
    for key in sample.data.keys():
        if key not in {"_meta", "monitored"}:
            return True
    return False


def _count_snmp_samples() -> int:
    query = DeviceSnmpSample.query.order_by(DeviceSnmpSample.collected_at.desc())
    batch_size = 1000
    offset = 0
    count = 0
    while True:
        batch = query.offset(offset).limit(batch_size).all()
        if not batch:
            break
        for sample in batch:
            if _is_snmp_sample(sample):
                count += 1
        offset += batch_size
    return count


def _collect_oldest_snmp_samples(limit: int) -> list[DeviceSnmpSample]:
    if limit <= 0:
        return []
    query = DeviceSnmpSample.query.order_by(DeviceSnmpSample.collected_at.asc())
    batch_size = 500
    offset = 0
    collected: list[DeviceSnmpSample] = []
    while len(collected) < limit:
        batch = query.offset(offset).limit(batch_size).all()
        if not batch:
            break
        for sample in batch:
            if _is_snmp_sample(sample):
                collected.append(sample)
                if len(collected) >= limit:
                    break
        offset += batch_size
    return collected


def _parse_hhmm(raw: str | None) -> tuple[int, int] | None:
    if not raw:
        return None
    raw = raw.strip()
    if ":" not in raw:
        return None
    parts = raw.split(":", 1)
    try:
        hour = int(parts[0])
        minute = int(parts[1])
    except ValueError:
        return None
    if hour < 0 or hour > 23 or minute < 0 or minute > 59:
        return None
    return hour, minute


def _maintenance_window(app, now: datetime) -> tuple[datetime, datetime, datetime] | None:
    tz_name = app.config.get("MAINTENANCE_TIMEZONE", "Australia/Brisbane")
    try:
        from zoneinfo import ZoneInfo

        tz = ZoneInfo(tz_name)
    except Exception:
        tz = None
    if tz:
        now = now.astimezone(tz)
    start_raw = app.config.get("MAINTENANCE_WINDOW_START", "22:00")
    end_raw = app.config.get("MAINTENANCE_WINDOW_END", "02:00")
    start_parts = _parse_hhmm(start_raw)
    end_parts = _parse_hhmm(end_raw)
    if not start_parts or not end_parts:
        return None
    start_hour, start_minute = start_parts
    end_hour, end_minute = end_parts
    window_start = now.replace(
        hour=start_hour,
        minute=start_minute,
        second=0,
        microsecond=0,
    )
    window_end = now.replace(
        hour=end_hour,
        minute=end_minute,
        second=0,
        microsecond=0,
    )
    if window_end <= window_start:
        if now < window_end:
            window_start = window_start - timedelta(days=1)
        else:
            window_end = window_end + timedelta(days=1)
    return window_start, window_end, now


def _in_maintenance_window(app) -> tuple[bool, datetime | None]:
    now = datetime.now(timezone.utc)
    window = _maintenance_window(app, now)
    if not window:
        return False, None
    window_start, window_end, now_local = window
    return window_start <= now_local <= window_end, window_start


def _should_run_maintenance(app) -> bool:
    should_run, _reason, _window_start = _maintenance_run_decision(app)
    return should_run


def _maintenance_run_decision(
    app,
) -> tuple[bool, str, datetime | None]:
    in_window, window_start = _in_maintenance_window(app)
    if not in_window or not window_start:
        return False, "outside_window", window_start
    if _last_cleanup_window_start is None or window_start > _last_cleanup_window_start:
        return True, "run", window_start
    return False, "already_ran_window", window_start


def _mark_maintenance_window_completed(window_start: datetime | None) -> None:
    global _last_cleanup_window_start
    if not window_start:
        return
    if _last_cleanup_window_start is None or window_start > _last_cleanup_window_start:
        _last_cleanup_window_start = window_start


def _get_sqlite_used_bytes() -> int | None:
    if db.engine.dialect.name != "sqlite":
        return None
    page_size = db.session.execute(text("PRAGMA page_size")).scalar()
    page_count = db.session.execute(text("PRAGMA page_count")).scalar()
    freelist = db.session.execute(text("PRAGMA freelist_count")).scalar()
    if not page_size or not page_count:
        return None
    free_pages = int(freelist or 0)
    used_pages = max(0, int(page_count) - free_pages)
    return used_pages * int(page_size)


def _collect_oldest_time_series(limit: int) -> list[object]:
    if limit <= 0:
        return []
    ping_samples = (
        DevicePingSample.query.order_by(DevicePingSample.collected_at.asc())
        .limit(limit)
        .all()
    )
    samples = (
        DeviceSnmpSample.query.order_by(DeviceSnmpSample.collected_at.asc())
        .limit(limit)
        .all()
    )
    interface_samples = (
        DeviceInterfaceSample.query.order_by(DeviceInterfaceSample.collected_at.asc())
        .limit(limit)
        .all()
    )
    walks = (
        DeviceSnmpWalk.query.order_by(DeviceSnmpWalk.collected_at.asc())
        .limit(limit)
        .all()
    )
    combined = sorted(
        ping_samples + samples + interface_samples + walks,
        key=lambda row: row.collected_at,
    )
    return combined[:limit]


def _enforce_snmp_size_limit(app, max_gb: int) -> int:
    deleted_total = 0
    if max_gb <= 0:
        return deleted_total
    if db.engine.dialect.name != "sqlite":
        return deleted_total
    limit_bytes = int(max_gb) * 1024 * 1024 * 1024
    batch_size = 1000
    max_rounds = 50
    for _ in range(max_rounds):
        used_bytes = _get_sqlite_used_bytes()
        if used_bytes is None or used_bytes <= limit_bytes:
            return deleted_total
        oldest = _collect_oldest_time_series(batch_size)
        if not oldest:
            return deleted_total
        for record in oldest:
            db.session.delete(record)
        if _commit_with_retry(app, "snmp size cap"):
            deleted_total += len(oldest)
            continue
        return deleted_total
    return deleted_total


def _resolve_archive_path(app, archive_path: str) -> Path:
    archive_dir = Path((archive_path or "").strip() or "instance/audit_archive")
    if not archive_dir.is_absolute():
        archive_dir = Path(app.root_path).parent / archive_dir
    return archive_dir


def _serialize_audit_event(event: AuditEvent) -> dict[str, object]:
    return {
        "id": int(event.id),
        "actor_id": int(event.actor_id) if event.actor_id is not None else None,
        "event_type": str(event.event_type),
        "entity_type": str(event.entity_type) if event.entity_type else None,
        "entity_id": int(event.entity_id) if event.entity_id is not None else None,
        "details": event.details or None,
        "ip_address": str(event.ip_address) if event.ip_address else None,
        "created_at": event.created_at.isoformat() if event.created_at else None,
    }


def _archive_due_audit_events(
    app,
    *,
    now: datetime | None = None,
    batch_size: int = 500,
) -> dict[str, object]:
    archive_now = now or datetime.utcnow()
    retention_days = max(
        1,
        int(app.config.get("AUDIT_EVENT_RETENTION_DAYS", 3650) or 3650),
    )
    archive_path = str(
        app.config.get("AUDIT_EVENT_ARCHIVE_PATH", "instance/audit_archive")
    ).strip() or "instance/audit_archive"
    cutoff = archive_now - timedelta(days=retention_days)
    due_query = AuditEvent.query.filter(AuditEvent.created_at < cutoff)
    due_for_archive = int(due_query.count())

    result: dict[str, object] = {
        "ok": True,
        "retention_days": retention_days,
        "archive_path": archive_path,
        "due_for_archive": due_for_archive,
        "archived_events": 0,
        "deleted_events": 0,
        "archive_file": None,
    }
    if due_for_archive <= 0:
        return result

    archive_dir = _resolve_archive_path(app, archive_path)
    archive_dir.mkdir(parents=True, exist_ok=True)
    archive_file = archive_dir / f"audit-events-{archive_now.strftime('%Y%m%d')}.jsonl"
    result["archive_file"] = str(archive_file)

    while True:
        rows = (
            AuditEvent.query.filter(AuditEvent.created_at < cutoff)
            .order_by(AuditEvent.created_at.asc(), AuditEvent.id.asc())
            .limit(max(1, int(batch_size)))
            .all()
        )
        if not rows:
            break
        with archive_file.open("a", encoding="utf-8") as handle:
            for row in rows:
                handle.write(json.dumps(_serialize_audit_event(row), sort_keys=True))
                handle.write("\n")
            handle.flush()

        row_ids = [int(row.id) for row in rows if row.id is not None]
        if row_ids:
            AuditEvent.query.filter(AuditEvent.id.in_(row_ids)).delete(
                synchronize_session=False
            )
        if not _commit_with_retry(app, "audit archive retention"):
            result["ok"] = False
            break
        result["archived_events"] = int(result["archived_events"]) + len(rows)
        result["deleted_events"] = int(result["deleted_events"]) + len(rows)

    return result


def _log_security_policy_signals(app) -> dict[str, object]:
    now = datetime.utcnow()

    rotation_days = max(
        1,
        int(app.config.get("SECRET_ROTATION_MAX_AGE_DAYS", 90) or 90),
    )
    rotation_cutoff = now - timedelta(days=rotation_days)
    stale_secret_count = SecretStore.query.filter(
        SecretStore.active.is_(True),
        SecretStore.updated_at < rotation_cutoff,
    ).count()
    if stale_secret_count:
        logger.warning(
            "Secret rotation policy check: stale_active_secrets=%s threshold_days=%s",
            stale_secret_count,
            rotation_days,
        )
    else:
        logger.info(
            "Secret rotation policy check: stale_active_secrets=0 threshold_days=%s",
            rotation_days,
        )

    archive_result = _archive_due_audit_events(app, now=now)
    logger.info(
        "Audit policy check: retention_days=%s archive_path=%s due_for_archive=%s archived_events=%s deleted_events=%s ok=%s",
        archive_result.get("retention_days"),
        archive_result.get("archive_path"),
        archive_result.get("due_for_archive"),
        archive_result.get("archived_events"),
        archive_result.get("deleted_events"),
        archive_result.get("ok"),
    )
    return {
        "rotation_days": rotation_days,
        "stale_secret_count": int(stale_secret_count),
        "audit_archive": archive_result,
    }


def _should_start_scheduler(app, force: bool = False) -> bool:
    if force:
        return True
    if not app.config.get("SNMP_SCHEDULER_ENABLED", True):
        return False
    if app.debug and os.environ.get("WERKZEUG_RUN_MAIN") != "true":
        return False
    return True


def start_snmp_scraper(app, force: bool = False) -> None:
    if not _should_start_scheduler(app, force=force):
        return
    global _scrape_thread, _ping_thread, _job_runner_thread
    recovered_jobs, recovered_runs = _recover_incomplete_jobs(app)
    if recovered_jobs:
        logger.warning(
            "Recovered stale poll jobs on startup. jobs=%s runs=%s",
            recovered_jobs,
            recovered_runs,
        )
    if _stop_event.is_set():
        if any(
            thread and thread.is_alive()
            for thread in (_scrape_thread, _ping_thread, _job_runner_thread)
        ):
            logger.warning("Poller start ignored because shutdown is still in progress.")
            return
        _stop_event.clear()
    if not _scrape_thread or not _scrape_thread.is_alive():
        _scrape_thread = threading.Thread(
            target=_scrape_loop,
            args=(app,),
            daemon=True,
            name="snmp_scraper",
        )
        _scrape_thread.start()
    if not _ping_thread or not _ping_thread.is_alive():
        _ping_thread = threading.Thread(
            target=_ping_loop,
            args=(app,),
            daemon=True,
            name="ping_scraper",
        )
        _ping_thread.start()
    if not _job_runner_thread or not _job_runner_thread.is_alive():
        _job_runner_thread = threading.Thread(
            target=_job_runner_loop,
            args=(app,),
            daemon=True,
            name="poll_job_runner",
        )
        _job_runner_thread.start()


def stop_snmp_scraper(app, *, wait_timeout: float | None = None) -> bool:
    global _scrape_thread, _ping_thread, _job_runner_thread

    if wait_timeout is None:
        timeout_seconds = _poll_shutdown_timeout_seconds(app)
    else:
        try:
            timeout_seconds = max(0.0, float(wait_timeout))
        except (TypeError, ValueError):
            timeout_seconds = _poll_shutdown_timeout_seconds(app)
    deadline = time.monotonic() + timeout_seconds
    _stop_event.set()

    # Cancel queued executor tasks immediately; in-flight work is allowed to finish.
    _shutdown_executor(wait=False, cancel_futures=True)

    while True:
        active_count = _active_task_count()
        if active_count <= 0:
            break
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            logger.warning(
                "Poller shutdown timed out waiting for active jobs. active_jobs=%s",
                active_count,
            )
            return False
        time.sleep(min(0.1, remaining))

    for thread_name, thread in (
        ("poll_job_runner", _job_runner_thread),
        ("ping_scraper", _ping_thread),
        ("snmp_scraper", _scrape_thread),
    ):
        if not thread:
            continue
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            logger.warning(
                "Poller shutdown timed out before %s thread could stop.",
                thread_name,
            )
            return False
        thread.join(timeout=remaining)
        if thread.is_alive():
            logger.warning(
                "Poller shutdown timed out waiting for %s thread.",
                thread_name,
            )
            return False

    _job_runner_thread = None
    _ping_thread = None
    _scrape_thread = None
    return True


def _scrape_loop(app) -> None:
    while not _stop_event.is_set():
        start = time.time()
        try:
            run_scrape_cycle(app)
        except Exception:
            logger.exception("SNMP scrape cycle failed.")
        elapsed = time.time() - start
        interval = max(1, int(app.config.get("SNMP_SCRAPE_INTERVAL", 30)))
        _stop_event.wait(max(0, interval - elapsed))


def _ping_loop(app) -> None:
    while not _stop_event.is_set():
        start = time.time()
        try:
            run_ping_cycle(app)
        except Exception:
            logger.exception("Ping scrape cycle failed.")
        elapsed = time.time() - start
        interval = max(1, int(app.config.get("PING_POLL_INTERVAL_SECONDS", 3)))
        _stop_event.wait(max(0, interval - elapsed))


def _walk_loop(app) -> None:
    while not _stop_event.is_set():
        start = time.time()
        try:
            run_walk_cycle(app)
        except Exception:
            logger.exception("SNMP walk cycle failed.")
        elapsed = time.time() - start
        interval = max(
            1, int(app.config.get("SNMP_WALK_SCHEDULER_INTERVAL_SECONDS", 300))
        )
        _stop_event.wait(max(0, interval - elapsed))


def _resolve_ping_cycle_status(device: Device, ping_status: str, ping_success: bool) -> str:
    method = (device.alive_check_method or "ping").strip().lower()
    if method not in {"snmpv2", "snmpv3"}:
        return ping_status
    current_status = (device.status or "Unknown").strip() or "Unknown"
    if current_status == "Maintenance":
        return "Maintenance"
    if ping_success:
        if ping_status == "Warning":
            return "Warning"
        if current_status in {"Online", "Warning"}:
            return current_status
        return "Warning"
    return "Offline"


def _execute_ping_task(app, device_id: int) -> None:
    device = Device.query.get(device_id)
    if not device:
        db.session.rollback()
        return
    snapshot = build_poll_snapshot(device)
    # Avoid holding a pooled DB connection during network I/O.
    db.session.remove()
    ping_timeout = float(app.config.get("PING_TIMEOUT_SECONDS", 1) or 1)
    snmp_timeout = int(app.config.get("SNMP_TIMEOUT_SECONDS", 1))
    snmp_retries = int(app.config.get("SNMP_RETRIES", 1))
    mib_modules = app.config.get("SNMP_MIB_MODULES")
    poll_data = collect_device_poll(
        snapshot,
        ping_enabled=True,
        ping_timeout=ping_timeout,
        snmp_enabled_override=False,
        snmp_timeout=snmp_timeout,
        snmp_retries=snmp_retries,
        temperature_oids=[],
        mib_dir=None,
        mib_modules=mib_modules,
    )

    with _db_write_lock:
        device = Device.query.get(device_id)
        if not device:
            db.session.rollback()
            return
        result = apply_device_poll_result(
            device,
            poll_data,
            record_snmp=True,
            update_fields=False,
            ping_enabled=True,
            sample_type="ping",
        )
        device.status = _resolve_ping_cycle_status(
            device,
            result.status,
            bool(poll_data.ping_success),
        )
        device.last_updated = datetime.utcnow()
        commit_ok = _commit_with_retry(app, "ping poll")
        if commit_ok:
            emit_device_update(device_id, "ping")


def _execute_snmp_task(app, device_id: int) -> None:
    device = Device.query.get(device_id)
    if not device:
        db.session.rollback()
        return
    device_context = (
        f"device_id={device_id} "
        f"hostname={(device.hostname or '').strip() or 'n/a'} "
        f"ip={(device.ip_address or '').strip() or 'n/a'}"
    )
    logger.debug("SNMP poll task starting. %s", device_context)
    snapshot = build_poll_snapshot(device)
    # Avoid holding a pooled DB connection during network I/O.
    db.session.remove()
    ping_timeout = float(app.config.get("PING_TIMEOUT_SECONDS", 1) or 1)
    snmp_timeout = int(app.config.get("SNMP_TIMEOUT_SECONDS", 1))
    snmp_retries = int(app.config.get("SNMP_RETRIES", 1))
    temperature_oids = app.config.get("SNMP_TEMPERATURE_OIDS", [])
    mib_dir = app.config.get("SNMP_MIB_DIR")
    mib_modules = app.config.get("SNMP_MIB_MODULES")

    logger.debug(
        "SNMP network poll starting. %s timeout=%ss retries=%s mib_dir=%s mib_modules=%s",
        device_context,
        snmp_timeout,
        snmp_retries,
        mib_dir or "n/a",
        len(mib_modules or []),
    )
    poll_started = time.monotonic()
    try:
        poll_data = collect_device_poll(
            snapshot,
            ping_enabled=False,
            ping_timeout=ping_timeout,
            snmp_timeout=snmp_timeout,
            snmp_retries=snmp_retries,
            temperature_oids=temperature_oids,
            mib_dir=mib_dir,
            mib_modules=mib_modules,
        )
    except Exception:
        logger.exception("SNMP network poll raised exception. %s", device_context)
        raise
    poll_duration_ms = int((time.monotonic() - poll_started) * 1000)
    logger.debug(
        "SNMP network poll completed. %s duration_ms=%s snmp_success=%s error=%s diagnostics=%s",
        device_context,
        poll_duration_ms,
        poll_data.snmp_success,
        poll_data.error or "none",
        len(poll_data.snmp_diagnostics),
    )

    logger.debug("SNMP DB write starting. %s", device_context)
    commit_ok = False
    with _db_write_lock:
        device = Device.query.get(device_id)
        if not device:
            db.session.rollback()
            return
        result = apply_device_poll_result(
            device,
            poll_data,
            record_snmp=True,
            update_fields=True,
            ping_enabled=False,
            sample_type="snmp",
        )
        device.status = result.status
        device.last_updated = datetime.utcnow()
        commit_ok = _commit_with_retry(app, f"snmp poll for device {device_id}")
        if commit_ok:
            _set_last_snmp_poll(device_id, datetime.utcnow())
            emit_device_update(device_id, "snmp")
    logger.debug(
        "SNMP DB write finished. %s commit_ok=%s status=%s snmp_success=%s error=%s",
        device_context,
        commit_ok,
        result.status,
        result.snmp_success,
        result.error or "none",
    )
    if not commit_ok:
        logger.warning("SNMP DB write commit failed. %s", device_context)
    if result.snmp_success:
        logger.debug("SNMP poll succeeded. %s", device_context)
    else:
        logger.warning(
            "SNMP poll failed. %s error=%s",
            device_context,
            result.error or "Unknown error",
        )


def _execute_walk_task(app, device_id: int) -> None:
    device = Device.query.get(device_id)
    if not device:
        db.session.rollback()
        return
    snapshot = build_poll_snapshot(device)
    # Avoid holding a pooled DB connection during network I/O.
    db.session.remove()
    roots = app.config.get("SNMP_WALK_ROOT_OIDS", [])
    snmp_timeout = int(app.config.get("SNMP_TIMEOUT_SECONDS", 1))
    snmp_retries = int(app.config.get("SNMP_RETRIES", 1))
    max_oids = int(app.config.get("SNMP_WALK_MAX_OIDS", 0)) or None
    mib_dir = app.config.get("SNMP_MIB_DIR")
    mib_modules = app.config.get("SNMP_MIB_MODULES")
    resolve_mib = app.config.get("SNMP_MIB_RESOLUTION_ENABLED", True)

    walk_data = collect_snmp_walk_data(
        snapshot,
        roots,
        snmp_timeout=snmp_timeout,
        snmp_retries=snmp_retries,
        max_oids=max_oids,
        mib_dir=mib_dir,
        mib_modules=mib_modules,
        resolve_mib=resolve_mib,
    )

    with _db_write_lock:
        device = Device.query.get(device_id)
        if not device:
            db.session.rollback()
            return
        success, _walk, _error = apply_snmp_walk_data(device, walk_data)
        if _commit_with_retry(app, "snmp walk") and success:
            _set_last_walk(device_id, datetime.utcnow())
            emit_device_update(device_id, "walk")


def run_ping_cycle(app) -> None:
    if _stop_event.is_set() or not app.config.get("SNMP_SCHEDULER_ENABLED", True):
        return
    with app.app_context():
        device_ids = [
            device_id
            for (device_id,) in Device.query.with_entities(Device.id)
            .order_by(Device.id)
            .all()
        ]

    if not device_ids:
        return
    logger.debug("Ping cycle enqueuing %s device(s).", len(device_ids))

    now = datetime.utcnow()
    for device_id in device_ids:
        if _stop_event.is_set():
            logger.info("Ping cycle interrupted by shutdown request.")
            break
        enqueue_poll_job(
            app,
            device_id,
            "ping",
            "ping",
            scheduled_for=now,
            priority=-10,
        )


def run_scrape_cycle(app) -> None:
    global _last_maintenance_skip_log_key
    if _stop_event.is_set() or not app.config.get("SNMP_SCHEDULER_ENABLED", True):
        return
    with app.app_context():
        snmp_interval_seconds = max(
            1,
            int(app.config.get("SNMP_SCRAPE_INTERVAL", 30)),
        )
        retention_days = int(app.config.get("SNMP_DATA_RETENTION_DAYS", 14))
        walk_retention = int(app.config.get("SNMP_WALK_RETENTION_DAYS", 7))
        max_gb = int(app.config.get("SNMP_DATA_MAX_GB", 0) or 0)
        max_records = int(app.config.get("SNMP_MAX_RECORDS", 0))
        maintenance_needed = (
            retention_days > 0
            or walk_retention > 0
            or max_gb > 0
            or max_records > 0
        )

        run_maintenance, maintenance_reason, maintenance_window_start = (
            _maintenance_run_decision(app)
        )
        if maintenance_needed and not run_maintenance:
            skip_key = (maintenance_reason, maintenance_window_start)
            if _last_maintenance_skip_log_key != skip_key:
                logger.info(
                    "Maintenance cleanup skipped. reason=%s window_start=%s retention_days=%s walk_retention_days=%s max_gb=%s max_records=%s",
                    maintenance_reason,
                    maintenance_window_start.isoformat()
                    if maintenance_window_start
                    else "n/a",
                    retention_days,
                    walk_retention,
                    max_gb,
                    max_records,
                )
                _last_maintenance_skip_log_key = skip_key
        maintenance_ok = True
        if run_maintenance and maintenance_needed:
            with _db_write_lock:
                retention_metrics: dict[str, int] = {
                    "deleted_ping_samples": 0,
                    "deleted_snmp_samples": 0,
                    "deleted_interface_samples": 0,
                    "deleted_walk_samples": 0,
                    "deleted_size_cap_records": 0,
                    "deleted_record_cap_records": 0,
                }
                if retention_days > 0:
                    cutoff = datetime.utcnow() - timedelta(days=retention_days)
                    retention_metrics["deleted_ping_samples"] = int(
                        DevicePingSample.query.filter(
                        DevicePingSample.collected_at < cutoff
                    ).delete(synchronize_session=False)
                    )
                    retention_metrics["deleted_snmp_samples"] = int(
                        DeviceSnmpSample.query.filter(
                        DeviceSnmpSample.collected_at < cutoff
                    ).delete(synchronize_session=False)
                    )
                    retention_metrics["deleted_interface_samples"] = int(
                        DeviceInterfaceSample.query.filter(
                        DeviceInterfaceSample.collected_at < cutoff
                    ).delete(synchronize_session=False)
                    )

                if walk_retention > 0:
                    walk_cutoff = datetime.utcnow() - timedelta(days=walk_retention)
                    retention_metrics["deleted_walk_samples"] = int(
                        DeviceSnmpWalk.query.filter(
                        DeviceSnmpWalk.collected_at < walk_cutoff
                    ).delete(synchronize_session=False)
                    )

                if max_gb > 0:
                    retention_metrics["deleted_size_cap_records"] = (
                        _enforce_snmp_size_limit(app, max_gb)
                    )

                if max_records > 0:
                    retention_metrics["deleted_record_cap_records"] = (
                        _enforce_snmp_record_limit(max_records)
                    )

                if _commit_with_retry(app, "retention cleanup"):
                    logger.info(
                        "Maintenance cleanup completed. window_start=%s metrics=%s",
                        maintenance_window_start.isoformat()
                        if maintenance_window_start
                        else "n/a",
                        retention_metrics,
                    )
                    _last_maintenance_skip_log_key = None
                else:
                    logger.warning(
                        "Maintenance cleanup failed during commit. attempted_metrics=%s",
                        retention_metrics,
                    )
                    maintenance_ok = False
        if run_maintenance:
            try:
                policy_signals = _log_security_policy_signals(app)
                archive_ok = bool(
                    ((policy_signals.get("audit_archive") or {}).get("ok", False))
                )
                if not archive_ok:
                    maintenance_ok = False
                    logger.warning(
                        "Maintenance security policy checks did not complete successfully. "
                        "window_start=%s policy=%s",
                        maintenance_window_start.isoformat()
                        if maintenance_window_start
                        else "n/a",
                        policy_signals,
                    )
            except Exception:
                maintenance_ok = False
                logger.exception("Security policy check failed during maintenance.")
            if maintenance_ok:
                _mark_maintenance_window_completed(maintenance_window_start)
                _last_maintenance_skip_log_key = None
            else:
                logger.warning(
                    "Maintenance window left open for retry due to incomplete tasks. "
                    "window_start=%s",
                    maintenance_window_start.isoformat()
                    if maintenance_window_start
                    else "n/a",
                )

        device_rows = (
            Device.query.with_entities(Device.id, Device.alive_check_method)
            .order_by(Device.id)
            .all()
        )

    if not device_rows:
        return

    now = datetime.utcnow()
    enqueued = 0
    for device_id, method in device_rows:
        if _stop_event.is_set():
            logger.info("SNMP cycle interrupted by shutdown request.")
            break
        if (method or "ping").lower() not in {"snmpv2", "snmpv3"}:
            continue
        last_polled = _get_last_snmp_poll(device_id)
        if last_polled:
            elapsed_seconds = (now - last_polled).total_seconds()
            if elapsed_seconds < snmp_interval_seconds:
                continue

        enqueue_poll_job(
            app,
            device_id,
            "snmp",
            "snmp",
            scheduled_for=now,
            priority=10,
        )
        enqueued += 1

    if enqueued:
        logger.debug(
            "SNMP cycle enqueued %s job(s). interval=%ss",
            enqueued,
            snmp_interval_seconds,
        )

    try:
        run_ipam_scan_cycle(app)
    except Exception:
        logger.exception("IPAM scan cycle failed.")

    # max_records is enforced during maintenance window in the block above.


def run_walk_cycle(app) -> None:
    # Scheduled walks are disabled; walks run on-demand only.
    return


def run_ipam_scan_cycle(app) -> None:
    if _stop_event.is_set():
        return
    interval_seconds = max(60, int(app.config.get("IPAM_SCAN_INTERVAL_SECONDS", 3600)))
    timeout_seconds = max(
        2.0,
        float(app.config.get("IPAM_PING_TIMEOUT_SECONDS", 2) or 2),
    )
    max_workers = max(1, int(app.config.get("IPAM_SCAN_MAX_WORKERS", 64) or 64))
    ping_attempts = max(1, int(app.config.get("IPAM_PING_ATTEMPTS", 2) or 2))
    success_threshold = max(
        1,
        int(app.config.get("IPAM_PING_SUCCESS_THRESHOLD", ping_attempts) or ping_attempts),
    )
    retry_delay_seconds = max(
        0.0,
        float(app.config.get("IPAM_PING_RETRY_DELAY_SECONDS", 0.35) or 0.35),
    )
    with app.app_context():
        now = datetime.utcnow()
        state = PollerState.query.get(1)
        if state and state.last_ipam_scan_at:
            elapsed = (now - state.last_ipam_scan_at).total_seconds()
            if elapsed < interval_seconds:
                return
        network_ids = [
            network_id
            for (network_id,) in IpamNetwork.query.with_entities(IpamNetwork.id)
            .order_by(IpamNetwork.id.asc())
            .all()
        ]
    if not network_ids:
        with app.app_context():
            _touch_poller_state(app, "ipam")
        return

    scanned_hosts_total = 0
    warnings_total = 0
    for network_id in network_ids:
        if _stop_event.is_set():
            logger.info("IPAM scan cycle interrupted by shutdown request.")
            break
        with app.app_context():
            network = IpamNetwork.query.get(network_id)
            if not network:
                db.session.rollback()
                continue
            network_cidr = network.cidr
            db.session.remove()
            results = scan_network_hosts(
                network_cidr,
                timeout_seconds=timeout_seconds,
                max_workers=max_workers,
                ping_attempts=ping_attempts,
                success_threshold=success_threshold,
                retry_delay_seconds=retry_delay_seconds,
            )
            scanned_hosts_total += len(results)
            with _db_write_lock:
                current_network = IpamNetwork.query.get(network_id)
                if not current_network:
                    db.session.rollback()
                    continue
                summary = apply_scan_results(
                    current_network,
                    results,
                    now=datetime.utcnow(),
                )
                warnings_total += int(summary.get("warnings", 0))
                if not _commit_with_retry(app, "ipam scan update"):
                    db.session.rollback()
                    continue
    with app.app_context():
        _touch_poller_state(app, "ipam")
    logger.debug(
        "IPAM scan cycle completed. networks=%s hosts=%s warnings=%s",
        len(network_ids),
        scanned_hosts_total,
        warnings_total,
    )


def _enforce_snmp_record_limit(max_records: int) -> int:
    deleted_total = 0
    if max_records <= 0:
        return deleted_total
    ping_count = DevicePingSample.query.count()
    sample_count = _count_snmp_samples()
    walk_count = DeviceSnmpWalk.query.count()
    total_count = ping_count + sample_count + walk_count
    if total_count <= max_records:
        return deleted_total

    excess = total_count - max_records
    oldest_ping_samples = (
        DevicePingSample.query.order_by(DevicePingSample.collected_at.asc())
        .limit(excess)
        .all()
    )
    oldest_samples = _collect_oldest_snmp_samples(excess)
    oldest_walks = (
        DeviceSnmpWalk.query.order_by(DeviceSnmpWalk.collected_at.asc())
        .limit(excess)
        .all()
    )
    combined = sorted(
        oldest_ping_samples + oldest_samples + oldest_walks,
        key=lambda row: row.collected_at,
    )[:excess]
    for record in combined:
        db.session.delete(record)
    deleted_total = len(combined)
    return deleted_total
