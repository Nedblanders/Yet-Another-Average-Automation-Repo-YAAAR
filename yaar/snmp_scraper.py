import json
import logging
import os
import socket
import threading
import time
import uuid
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from pathlib import Path

from flask import current_app
from sqlalchemy import func, or_, text
from sqlalchemy.exc import OperationalError

from yaar.app_config import apply_app_config, configure_logging, load_config
from yaar.extensions import db
from yaar.health_checks import (
    _resolve_inventory_snmp_runtime,
    apply_device_poll_result,
    apply_device_inventory_result,
    apply_snmp_walk_data,
    build_poll_snapshot,
    collect_device_poll,
    collect_device_inventory,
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
    ScriptExecution,
    PollJob,
    PollJobRun,
    PollerCommand,
    PollerLease,
    PollerNode,
    SecretStore,
)
from yaar.socketio_events import emit_device_update

logger = logging.getLogger(__name__)

_scrape_thread = None
_ping_thread = None
_inventory_thread = None
_ipam_thread = None
_job_runner_thread = None
_stop_event = threading.Event()

_executors: dict[str, ThreadPoolExecutor] = {}
_executor_lock = threading.Lock()
_active_tasks = 0
_active_tasks_by_pool: dict[str, int] = {"default": 0, "ping": 0}
_active_tasks_lock = threading.Lock()

_db_write_lock = threading.Lock()
_device_task_locks: dict[int, dict[str, threading.Lock]] = {}
_device_task_locks_lock = threading.Lock()

_poll_schedule_lock = threading.Lock()
_poll_schedule_cache: dict[str, dict[str, object]] = {}
_last_cleanup_window_start: datetime | None = None
_last_maintenance_skip_log_key: tuple[str, datetime | None] | None = None
_last_node_heartbeat_at: datetime | None = None
_last_stale_recovery_at: datetime | None = None


def _normalize_poller_role(value: object) -> str:
    role = str(value or "all").strip().lower()
    if role not in {"all", "scheduler", "worker"}:
        return "all"
    return role


def _resolve_poller_node_id(app) -> str:
    configured = str(app.config.get("POLLER_NODE_ID", "") or "").strip()
    if configured:
        return configured
    hostname = socket.gethostname().strip().lower() or "poller"
    return hostname


def _resolve_poller_node_name(app) -> str:
    configured = str(app.config.get("POLLER_NODE_NAME", "") or "").strip()
    if configured:
        return configured
    return _resolve_poller_node_id(app)


def _resolve_poller_groups(app) -> set[str]:
    configured_groups = app.config.get("POLLER_GROUPS") or []
    groups = {
        str(item or "").strip()
        for item in configured_groups
        if str(item or "").strip()
    }
    default_group = str(app.config.get("POLLER_GROUP", "default") or "default").strip()
    if default_group:
        groups.add(default_group)
    if not groups:
        groups.add("default")
    return groups


def _poller_role_can_schedule(app) -> bool:
    return _normalize_poller_role(app.config.get("POLLER_ROLE")) in {"all", "scheduler"}


def _poller_role_can_work(app) -> bool:
    return _normalize_poller_role(app.config.get("POLLER_ROLE")) in {"all", "worker"}


def _task_dispatch_lane(task_key: str | None) -> str:
    if (task_key or "").strip().lower() == "ping":
        return "ping"
    return "default"


def _get_device_task_lock(device_id: int, task_key: str) -> threading.Lock:
    lane = _task_dispatch_lane(task_key)
    with _device_task_locks_lock:
        device_locks = _device_task_locks.get(device_id)
        if device_locks is None:
            device_locks = {}
            _device_task_locks[device_id] = device_locks
        lock = device_locks.get(lane)
        if lock is None:
            lock = threading.Lock()
            device_locks[lane] = lock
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
    snmp_loop_running = bool(
        (_scrape_thread and _scrape_thread.is_alive())
        or (_inventory_thread and _inventory_thread.is_alive())
    )
    with _device_task_locks_lock:
        for task_locks in _device_task_locks.values():
            ping_lock = task_locks.get("ping")
            if ping_lock and ping_lock.locked():
                ping_active += 1
            default_lock = task_locks.get("default")
            if default_lock and default_lock.locked():
                snmp_active += 1
    with _executor_lock:
        worker_max = sum(
            int(getattr(executor, "_max_workers", 0) or 0)
            for executor in _executors.values()
        )
        if worker_max <= 0:
            worker_max = None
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
        heartbeat_interval = max(
            5,
            int(current_app.config.get("POLLER_HEARTBEAT_SECONDS", 15) or 15),
        )
        healthy_window = max(15, heartbeat_interval * 2)
        ping_cutoff = datetime.utcnow() - timedelta(seconds=healthy_window)
        snmp_cutoff = datetime.utcnow() - timedelta(seconds=healthy_window)
        latest_node = (
            PollerNode.query.order_by(
                PollerNode.last_heartbeat_at.desc(),
                PollerNode.updated_at.desc(),
            ).first()
        )
        if latest_node and latest_node.last_heartbeat_at:
            if not ping_loop_running:
                ping_loop_running = latest_node.last_heartbeat_at >= ping_cutoff
            if not snmp_loop_running:
                snmp_loop_running = latest_node.last_heartbeat_at >= snmp_cutoff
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


def _executor_pool_name(task_key: str | None) -> str:
    return _task_dispatch_lane(task_key)


def _executor_capacity(app, device_count: int, pool_name: str) -> int:
    config_key = "PING_MAX_WORKERS" if pool_name == "ping" else "POLL_MAX_WORKERS"
    max_workers = int(app.config.get(config_key, 0) or 0)
    if max_workers <= 0:
        auto_workers = max(4, (os.cpu_count() or 4) * 4)
        max_workers = min(max(4, device_count), max(8, auto_workers))
    global_max, _per_device = _get_poll_limits(app)
    if global_max > 0:
        max_workers = min(max_workers, global_max)
    return max(1, max_workers)


def _active_task_count_for_pool(pool_name: str) -> int:
    with _active_tasks_lock:
        return int(_active_tasks_by_pool.get(pool_name, 0) or 0)


def _increment_active_task_count(pool_name: str) -> None:
    global _active_tasks
    with _active_tasks_lock:
        _active_tasks += 1
        _active_tasks_by_pool[pool_name] = int(
            _active_tasks_by_pool.get(pool_name, 0) or 0
        ) + 1


def _decrement_active_task_count(pool_name: str) -> None:
    global _active_tasks
    with _active_tasks_lock:
        _active_tasks = max(0, _active_tasks - 1)
        _active_tasks_by_pool[pool_name] = max(
            0,
            int(_active_tasks_by_pool.get(pool_name, 0) or 0) - 1,
        )


def _available_dispatch_slots(app, device_count: int, pool_name: str) -> int:
    return max(
        0,
        _executor_capacity(app, device_count, pool_name)
        - _active_task_count_for_pool(pool_name),
    )


def _ensure_executor(
    app, device_count: int, pool_name: str = "default"
) -> ThreadPoolExecutor:
    with _executor_lock:
        executor = _executors.get(pool_name)
        if executor:
            return executor
        max_workers = _executor_capacity(app, device_count, pool_name)
        executor = ThreadPoolExecutor(
            max_workers=max_workers,
            thread_name_prefix=f"poller-{pool_name}",
        )
        _executors[pool_name] = executor
        return executor


def _reset_executor() -> None:
    _shutdown_executor(wait=False, cancel_futures=False)


def _shutdown_executor(*, wait: bool, cancel_futures: bool) -> None:
    previous_executors: list[ThreadPoolExecutor] = []
    with _executor_lock:
        previous_executors = list(_executors.values())
        _executors.clear()
    if not previous_executors:
        return
    for previous_executor in previous_executors:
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


def _clear_poll_schedule_cache(task_key: str | None = None) -> None:
    with _poll_schedule_lock:
        if task_key is None:
            _poll_schedule_cache.clear()
            return
        _poll_schedule_cache.pop(task_key, None)


def _get_staggered_slot_offsets(
    task_key: str,
    device_ids: list[int],
    interval_seconds: int,
) -> tuple[list[int], dict[int, int]]:
    ordered_device_ids = sorted(int(device_id) for device_id in device_ids)
    slot_count = max(1, int(interval_seconds))
    cached_schedule = None
    with _poll_schedule_lock:
        cached_schedule = _poll_schedule_cache.get(task_key)
        if (
            cached_schedule
            and cached_schedule.get("device_ids") == tuple(ordered_device_ids)
            and cached_schedule.get("slot_count") == slot_count
        ):
            return ordered_device_ids, dict(cached_schedule.get("slot_offsets", {}))
        slot_offsets = {
            device_id: index % slot_count
            for index, device_id in enumerate(ordered_device_ids)
        }
        _poll_schedule_cache[task_key] = {
            "device_ids": tuple(ordered_device_ids),
            "slot_count": slot_count,
            "slot_offsets": dict(slot_offsets),
        }
    logger.debug(
        "Rebuilt %s stagger schedule. devices=%s slots=%s shared_slots=%s",
        task_key,
        len(ordered_device_ids),
        slot_count,
        max(0, len(ordered_device_ids) - slot_count),
    )
    return ordered_device_ids, slot_offsets


def _next_staggered_cycle_start(now: datetime | None = None) -> datetime:
    cycle_start = now or datetime.utcnow()
    if cycle_start.microsecond:
        cycle_start = cycle_start.replace(microsecond=0) + timedelta(seconds=1)
    return cycle_start


def _device_active_count(device_id: int, *, lane: str | None = None) -> int:
    with _device_task_locks_lock:
        task_locks = _device_task_locks.get(device_id, {})
        if lane:
            lock = task_locks.get(lane)
            return 1 if lock and lock.locked() else 0
        return sum(1 for lock in task_locks.values() if lock.locked())


def _active_task_count() -> int:
    with _active_tasks_lock:
        return _active_tasks


def _device_running_job_count(
    device_id: int,
    *,
    now: datetime | None = None,
    lane: str | None = None,
) -> int:
    now = now or datetime.utcnow()
    query = PollJob.query.filter(
        PollJob.device_id == device_id,
        PollJob.status == "running",
        PollJob.lease_expires_at.is_not(None),
        PollJob.lease_expires_at >= now,
    )
    if lane == "ping":
        query = query.filter(PollJob.task_key == "ping")
    elif lane == "default":
        query = query.filter(PollJob.task_key != "ping")
    return query.count()


def _poll_interval_elapsed(
    last_polled_at: datetime | None,
    *,
    now: datetime,
    interval_seconds: int,
) -> bool:
    if not last_polled_at:
        return True
    return (now - last_polled_at).total_seconds() >= max(1, interval_seconds)


def _task_lease_seconds(app, task_key: str) -> int:
    base_seconds = _poll_job_lease_seconds(app)
    try:
        snmp_timeout = int(app.config.get("SNMP_TIMEOUT_SECONDS", 1) or 1)
    except (TypeError, ValueError):
        snmp_timeout = 1
    try:
        snmp_retries = int(app.config.get("SNMP_RETRIES", 1) or 1)
    except (TypeError, ValueError):
        snmp_retries = 1
    ping_timeout = float(app.config.get("PING_TIMEOUT_SECONDS", 1) or 1)
    inventory_timeout, inventory_retries = _resolve_inventory_snmp_runtime(
        snmp_timeout=snmp_timeout,
        snmp_retries=snmp_retries,
        configured_timeout=app.config.get("SNMP_INVENTORY_TIMEOUT_SECONDS", 0),
        configured_retries=app.config.get("SNMP_INVENTORY_RETRIES", -1),
    )

    task_key = (task_key or "").strip().lower()
    if task_key == "ping":
        estimated_seconds = int(max(30, round(ping_timeout * 10) + 15))
    elif task_key == "inventory":
        estimated_seconds = int(
            max(90, (inventory_timeout * max(1, inventory_retries + 1) * 12) + 60)
        )
    elif task_key == "walk":
        estimated_seconds = int(
            max(90, (snmp_timeout * max(1, snmp_retries + 1) * 12) + 60)
        )
    else:
        estimated_seconds = int(
            max(45, (snmp_timeout * max(1, snmp_retries + 1) * 6) + 30)
        )
    return max(base_seconds, estimated_seconds)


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


def _poll_job_lease_seconds(app) -> int:
    try:
        configured = int(app.config.get("POLL_JOB_LEASE_SECONDS", 300) or 300)
    except (TypeError, ValueError):
        configured = 300
    return max(30, configured)


def _heartbeat_interval_seconds(app) -> int:
    try:
        configured = int(app.config.get("POLLER_HEARTBEAT_SECONDS", 15) or 15)
    except (TypeError, ValueError):
        configured = 15
    return max(5, configured)


def _scheduler_lease_seconds(app) -> int:
    try:
        configured = int(app.config.get("SCHEDULER_LEASE_SECONDS", 45) or 45)
    except (TypeError, ValueError):
        configured = 45
    return max(10, configured)


def _release_named_lease(app, *, name: str, holder_node_id: str | None) -> None:
    if not holder_node_id:
        return
    with _db_write_lock:
        lease = PollerLease.query.get(name)
        if not lease or lease.holder_node_id != holder_node_id:
            db.session.rollback()
            return
        lease.holder_node_id = None
        lease.lease_expires_at = datetime.utcnow()
        lease.updated_at = datetime.utcnow()
        _commit_with_retry(app, f"{name} lease release")


def _recover_stale_running_jobs_if_due(app) -> tuple[int, int]:
    global _last_stale_recovery_at
    now = datetime.utcnow()
    try:
        interval_seconds = int(
            app.config.get("POLLER_STALE_RECOVERY_INTERVAL_SECONDS", 30) or 30
        )
    except (TypeError, ValueError):
        interval_seconds = 30
    interval_seconds = max(5, interval_seconds)
    if _last_stale_recovery_at and (
        now - _last_stale_recovery_at
    ).total_seconds() < interval_seconds:
        return 0, 0
    recovered_jobs, recovered_runs = _recover_incomplete_jobs(app)
    _last_stale_recovery_at = now
    return recovered_jobs, recovered_runs


def _register_poller_node(app) -> str:
    now = datetime.utcnow()
    node_id = _resolve_poller_node_id(app)
    node_name = _resolve_poller_node_name(app)
    role = _normalize_poller_role(app.config.get("POLLER_ROLE"))
    groups = sorted(_resolve_poller_groups(app))
    can_schedule = _poller_role_can_schedule(app)
    can_work = _poller_role_can_work(app)
    capabilities = {
        "scheduler": can_schedule,
        "worker": can_work,
        "ping": can_work,
        "snmp": can_work,
        "inventory": can_work,
        "walk": can_work,
        "ipam": can_schedule,
    }

    with _db_write_lock:
        node = PollerNode.query.get(node_id)
        if not node:
            node = PollerNode(
                node_id=node_id,
                node_name=node_name,
                hostname=socket.gethostname().strip() or node_name,
                role=role,
                group_names=",".join(groups),
                capabilities=capabilities,
                pid=os.getpid(),
                started_at=now,
                last_heartbeat_at=now,
            )
            db.session.add(node)
        else:
            node.node_name = node_name
            node.hostname = socket.gethostname().strip() or node_name
            node.role = role
            node.group_names = ",".join(groups)
            node.capabilities = capabilities
            node.pid = os.getpid()
            node.last_heartbeat_at = now
        node.updated_at = now
        _commit_with_retry(app, "poller node registration")
    return node_id


def _heartbeat_poller_node(app, *, force: bool = False) -> str | None:
    global _last_node_heartbeat_at
    now = datetime.utcnow()
    if not force and _last_node_heartbeat_at:
        min_interval = _heartbeat_interval_seconds(app)
        if (now - _last_node_heartbeat_at).total_seconds() < min_interval:
            return _resolve_poller_node_id(app)
    node_id = _register_poller_node(app)
    _last_node_heartbeat_at = now
    return node_id


def _acquire_named_lease(app, *, name: str, holder_node_id: str, ttl_seconds: int) -> bool:
    now = datetime.utcnow()
    expires_at = now + timedelta(seconds=max(10, ttl_seconds))
    with _db_write_lock:
        lease = PollerLease.query.get(name)
        if not lease:
            lease = PollerLease(
                name=name,
                holder_node_id=holder_node_id,
                lease_expires_at=expires_at,
                updated_at=now,
            )
            db.session.add(lease)
            return _commit_with_retry(app, f"{name} lease create")
        if (
            lease.holder_node_id == holder_node_id
            or lease.lease_expires_at is None
            or lease.lease_expires_at <= now
        ):
            lease.holder_node_id = holder_node_id
            lease.lease_expires_at = expires_at
            lease.updated_at = now
            return _commit_with_retry(app, f"{name} lease refresh")
        db.session.rollback()
        return False


def _scheduler_node_is_leader(app) -> bool:
    if not _poller_role_can_schedule(app):
        return False
    node_id = _heartbeat_poller_node(app)
    if not node_id:
        return False
    return _acquire_named_lease(
        app,
        name="scheduler",
        holder_node_id=node_id,
        ttl_seconds=_scheduler_lease_seconds(app),
    )


def _recover_incomplete_jobs(app) -> tuple[int, int]:
    """Requeue jobs whose worker lease has expired."""
    now = datetime.utcnow()
    with app.app_context():
        with _db_write_lock:
            recovery_messages: dict[int, str] = {}
            stale_jobs = PollJob.query.filter(
                PollJob.status == "running",
                or_(
                    PollJob.lease_expires_at.is_(None),
                    PollJob.lease_expires_at < now,
                ),
            ).all()
            for job in stale_jobs:
                recovery_messages[int(job.id)] = "Recovered after worker lease expired."

            active_jobs = (
                PollJob.query.filter(PollJob.status == "running")
                .order_by(
                    PollJob.device_id.asc(),
                    PollJob.started_at.desc(),
                    PollJob.id.desc(),
                )
                .all()
            )
            seen_lanes: set[tuple[int, str]] = set()
            for job in active_jobs:
                if job.id is None or job.device_id is None:
                    continue
                if int(job.id) in recovery_messages:
                    continue
                lane = _task_dispatch_lane(job.task_key)
                key = (int(job.device_id), lane)
                if key in seen_lanes:
                    recovery_messages.setdefault(
                        int(job.id),
                        "Recovered after duplicate running job detected.",
                    )
                    continue
                seen_lanes.add(key)

            if not recovery_messages:
                return 0, 0

            recovered_jobs = (
                PollJob.query.filter(PollJob.id.in_(list(recovery_messages.keys()))).all()
            )
            stale_job_ids = [int(job.id) for job in recovered_jobs if job.id is not None]
            for job in recovered_jobs:
                job.status = "queued"
                job.started_at = None
                job.scheduled_for = now
                job.claimed_by_node_id = None
                job.lease_expires_at = None
                job.claim_token = None

            recovered_runs = []
            if stale_job_ids:
                recovered_runs = (
                    PollJobRun.query.filter(
                        PollJobRun.job_id.in_(stale_job_ids),
                        PollJobRun.ended_at.is_(None),
                    ).all()
                )
                for run in recovered_runs:
                    job_id = int(run.job_id) if run.job_id is not None else None
                    run.ended_at = now
                    run.success = False
                    run.error = recovery_messages.get(
                        job_id or -1,
                        "Recovered after worker lease expired.",
                    )
            if not _commit_with_retry(app, "stale poll job recovery"):
                db.session.rollback()
                return 0, 0
            return len(recovered_jobs), len(recovered_runs)


def enqueue_poll_job(
    app,
    device_id: int,
    task_key: str,
    task_name: str,
    *,
    scheduled_for: datetime | None = None,
    priority: int = 0,
    poller_group: str | None = None,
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
            if not poller_group:
                device = Device.query.get(device_id)
                poller_group = (
                    (device.poller_group or "default").strip() if device else "default"
                )
            poller_group = (poller_group or "default").strip() or "default"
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
                queued.poller_group = poller_group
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
                    poller_group=poller_group,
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
                poller_group=poller_group,
                scheduled_for=scheduled_for,
                priority=priority,
            )
            db.session.add(job)
            return _commit_with_retry(app, "poll job enqueue")


def _enqueue_staggered_cycle_jobs(
    app,
    device_ids: list[int],
    *,
    task_key: str,
    task_name: str,
    interval_seconds: int,
    priority: int,
) -> int:
    if not device_ids:
        return 0
    cycle_start = _next_staggered_cycle_start()
    ordered_device_ids, slot_offsets = _get_staggered_slot_offsets(
        task_key,
        device_ids,
        interval_seconds,
    )
    enqueued = 0
    for device_id in ordered_device_ids:
        slot_offset = int(slot_offsets.get(device_id, 0))
        if enqueue_poll_job(
            app,
            device_id,
            task_key,
            task_name,
            scheduled_for=cycle_start + timedelta(seconds=slot_offset),
            priority=priority,
        ):
            enqueued += 1
    logger.debug(
        "%s cycle enqueued %s device(s) across %s stagger slot(s). interval=%ss cycle_start=%s",
        task_key.upper(),
        enqueued,
        min(len(ordered_device_ids), max(1, int(interval_seconds))),
        interval_seconds,
        cycle_start.isoformat(),
    )
    return enqueued


def _reserve_job(
    app,
    job_id: int,
    *,
    node_id: str,
    lease_seconds: int,
) -> tuple[int | None, str | None]:
    now = datetime.utcnow()
    lease_expires_at = now + timedelta(seconds=max(30, lease_seconds))
    claim_token = uuid.uuid4().hex
    with _db_write_lock:
        job = PollJob.query.get(job_id)
        if not job or job.status != "queued":
            db.session.rollback()
            return None, None
        job.status = "running"
        job.started_at = now
        job.attempts = (job.attempts or 0) + 1
        job.claimed_by_node_id = node_id
        job.lease_expires_at = lease_expires_at
        job.claim_token = claim_token
        run = PollJobRun(
            job_id=job.id,
            device_id=job.device_id,
            task_key=job.task_key,
            runner_node_id=node_id,
            started_at=now,
        )
        db.session.add(run)
        if not _commit_with_retry(app, "poll job reserve"):
            return None, None
        if run.id is None:
            logger.warning("Poll job %s reserved but run id was not created.", job_id)
            return None, None
        return int(run.id), claim_token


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
    claim_token: str,
    task_key: str,
    task_name: str,
    task_fn,
) -> bool:
    pool_name = _executor_pool_name(task_key)
    executor = _ensure_executor(app, device_count, pool_name)
    try:
        _increment_active_task_count(pool_name)
        future = executor.submit(
            _run_job_task,
            app,
            device_id,
            lock,
            job_id,
            run_id,
            claim_token,
            task_key,
            task_name,
            task_fn,
        )

        def _handle_completion(completed_future) -> None:
            if not completed_future.cancelled():
                return
            try:
                with app.app_context():
                    _mark_job_run_failed(
                        app,
                        job_id,
                        run_id,
                        claim_token,
                        "Task cancelled before execution.",
                    )
            except Exception:
                logger.exception(
                    "Failed to finalize cancelled job %s for device %s.",
                    job_id,
                    device_id,
                )
            finally:
                try:
                    lock.release()
                except RuntimeError:
                    pass
                _decrement_active_task_count(pool_name)

        future.add_done_callback(_handle_completion)
        return True
    except Exception:
        _decrement_active_task_count(pool_name)
        try:
            lock.release()
        except RuntimeError:
            pass
        try:
            _mark_job_run_failed(
                app,
                job_id,
                run_id,
                claim_token,
                "Task dispatch to executor failed.",
            )
        except Exception:
            logger.exception(
                "Failed to record dispatch failure for job %s.", job_id
            )
        logger.exception("Failed to dispatch job %s for device %s.", job_id, device_id)
        return False


def _dispatch_job_candidates(
    app,
    *,
    jobs,
    node_id: str,
    now: datetime,
    per_device_max: int,
    device_count: int,
    slot_limit: int,
) -> int:
    if slot_limit <= 0:
        return 0

    dispatch_map = {
        "ping": _execute_ping_task,
        "snmp": _execute_snmp_task,
        "inventory": _execute_inventory_task,
        "walk": _execute_walk_task,
    }

    dispatched = 0
    for job in jobs:
        if _stop_event.is_set() or dispatched >= slot_limit:
            break
        task_fn = dispatch_map.get(job.task_key)
        if not task_fn:
            logger.warning(
                "No task handler for job %s (%s).",
                job.id,
                job.task_key,
            )
            _defer_job(app, job.id, delay_seconds=30)
            continue
        lane = _task_dispatch_lane(job.task_key)
        lane_limit = 1 if per_device_max > 0 else 0
        if lane_limit > 0 and (
            _device_active_count(job.device_id, lane=lane) >= lane_limit
            or _device_running_job_count(job.device_id, now=now, lane=lane)
            >= lane_limit
        ):
            _defer_job(app, job.id, delay_seconds=5)
            continue
        lock = acquire_device_task_lock(job.device_id, job.task_key)
        if not lock:
            _defer_job(app, job.id, delay_seconds=5)
            continue
        run_id, claim_token = _reserve_job(
            app,
            job.id,
            node_id=node_id,
            lease_seconds=_task_lease_seconds(app, job.task_key),
        )
        if run_id is None or not claim_token:
            release_device_task_lock(lock)
            continue
        if _stop_event.is_set():
            _mark_job_run_failed(
                app,
                job.id,
                int(run_id),
                claim_token,
                "Poller shutdown requested before dispatch.",
            )
            release_device_task_lock(lock)
            continue
        submitted = _submit_job_task(
            app,
            job.device_id,
            device_count,
            lock,
            job.id,
            run_id,
            claim_token,
            job.task_key,
            job.task_name,
            task_fn,
        )
        if submitted:
            dispatched += 1
    return dispatched


def _mark_job_run_failed(
    app,
    job_id: int,
    run_id: int,
    claim_token: str,
    error: str,
) -> None:
    _finalize_job_run(
        app,
        job_id,
        run_id,
        claim_token,
        success=False,
        error=error,
        action="poll job dispatch failure",
    )


def _finalize_job_run(
    app,
    job_id: int,
    run_id: int,
    claim_token: str,
    *,
    success: bool,
    error: str | None = None,
    action: str = "poll job finalize",
) -> None:
    ended_at = datetime.utcnow()
    with _db_write_lock:
        run = PollJobRun.query.get(run_id)
        if run and run.ended_at is None:
            run.ended_at = ended_at
            run.success = success
            run.error = ((error or "")[:255] or None)
        job = PollJob.query.get(job_id)
        if job:
            if job.status != "running" or job.claim_token != claim_token:
                logger.warning(
                    "Ignoring stale job finalization. job_id=%s run_id=%s status=%s claimed_by=%s current_claim=%s finished_claim=%s",
                    job_id,
                    run_id,
                    job.status,
                    job.claimed_by_node_id,
                    job.claim_token,
                    claim_token,
                )
            else:
                db.session.delete(job)
        _commit_with_retry(app, action)


def _run_job_task(
    app,
    device_id: int,
    lock: threading.Lock,
    job_id: int,
    run_id: int,
    claim_token: str,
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
                _finalize_job_run(
                    app,
                    job_id,
                    run_id,
                    claim_token,
                    success=success,
                    error=error,
                )
        except Exception:
            logger.exception("Failed to finalize job %s.", job_id)
        try:
            db.session.remove()
        except Exception:
            pass
        try:
            lock.release()
        except RuntimeError:
            pass
        _decrement_active_task_count(_executor_pool_name(task_key))


def _dispatch_due_jobs(app) -> None:
    with app.app_context():
        if _stop_event.is_set():
            return
        if not _poller_role_can_work(app):
            return
        now = datetime.utcnow()
        node_id = _heartbeat_poller_node(app)
        if not node_id:
            return
        node_groups = sorted(_resolve_poller_groups(app))
        global_max, per_device_max = _get_poll_limits(app)
        with _active_tasks_lock:
            active_total = _active_tasks
        remaining_global = None
        if global_max > 0:
            remaining_global = max(0, global_max - active_total)
            if remaining_global <= 0:
                return

        base_query = (
            PollJob.query.filter_by(status="queued")
            .filter(PollJob.scheduled_for <= now)
            .filter(PollJob.poller_group.in_(node_groups))
        )
        device_count = Device.query.count() or 1

        ping_slots = _available_dispatch_slots(app, device_count, "ping")
        if remaining_global is not None:
            ping_slots = min(ping_slots, remaining_global)
        if ping_slots > 0:
            ping_candidate_limit = max(25, min(200, ping_slots * 4))
            ping_jobs = (
                base_query.filter(PollJob.task_key == "ping")
                .order_by(PollJob.priority.desc(), PollJob.scheduled_for.asc())
                .limit(ping_candidate_limit)
                .all()
            )
            if ping_jobs:
                dispatched_ping = _dispatch_job_candidates(
                    app,
                    jobs=ping_jobs,
                    node_id=node_id,
                    now=now,
                    per_device_max=per_device_max,
                    device_count=device_count,
                    slot_limit=ping_slots,
                )
                if remaining_global is not None:
                    remaining_global = max(0, remaining_global - dispatched_ping)
                    if remaining_global <= 0:
                        return

        other_slots = _available_dispatch_slots(app, device_count, "default")
        if remaining_global is not None:
            other_slots = min(other_slots, remaining_global)
        if other_slots <= 0:
            return

        candidate_limit = max(25, min(200, other_slots * 4))
        jobs = (
            base_query.filter(PollJob.task_key != "ping")
            .order_by(PollJob.priority.desc(), PollJob.scheduled_for.asc())
            .limit(candidate_limit)
            .all()
        )
        if not jobs:
            return

        _dispatch_job_candidates(
            app,
            jobs=jobs,
            node_id=node_id,
            now=now,
            per_device_max=per_device_max,
            device_count=device_count,
            slot_limit=other_slots,
        )


def _job_runner_loop(app) -> None:
    while not _stop_event.is_set():
        try:
            with app.app_context():
                _heartbeat_poller_node(app)
                recovered_jobs, recovered_runs = _recover_stale_running_jobs_if_due(app)
                if recovered_jobs:
                    logger.warning(
                        "Recovered stale poll jobs during runtime. jobs=%s runs=%s",
                        recovered_jobs,
                        recovered_runs,
                    )
                if _scheduler_node_is_leader(app):
                    _process_poller_commands(app)
            _dispatch_due_jobs(app)
        except Exception:
            logger.exception("Poll job dispatch loop failed.")
        _stop_event.wait(1)


def _reload_runtime_config(app) -> tuple[bool, str]:
    tracked_keys = (
        "SNMP_SCRAPE_INTERVAL",
        "SNMP_INVENTORY_INTERVAL_SECONDS",
        "PING_POLL_INTERVAL_SECONDS",
        "PING_FAILURES_OFFLINE_THRESHOLD",
        "POLL_STAGGER_ENABLED",
        "SNMP_TIMEOUT_SECONDS",
        "SNMP_RETRIES",
        "POLL_MAX_WORKERS",
        "PING_MAX_WORKERS",
        "POLL_GLOBAL_MAX_CONCURRENCY",
        "POLL_PER_DEVICE_MAX_CONCURRENCY",
        "POLLER_SHUTDOWN_TIMEOUT_SECONDS",
        "POLL_JOB_LEASE_SECONDS",
        "POLLER_STALE_RECOVERY_INTERVAL_SECONDS",
        "POLLER_HEARTBEAT_SECONDS",
        "SCHEDULER_LEASE_SECONDS",
        "POLLER_ROLE",
        "POLLER_NODE_ID",
        "POLLER_NODE_NAME",
        "POLLER_GROUP",
        "POLLER_GROUPS",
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
        _clear_poll_schedule_cache()
        _reset_executor()
        start_snmp_scraper(app, force=True)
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


def _serialize_script_execution_for_archive(run: ScriptExecution) -> dict[str, object]:
    return {
        "id": int(run.id),
        "execution_id": str(run.execution_id),
        "script_id": int(run.script_id) if run.script_id is not None else None,
        "script_version": int(run.script_version) if run.script_version is not None else None,
        "script_name": str(run.script_name),
        "requested_by_id": int(run.requested_by_id)
        if run.requested_by_id is not None
        else None,
        "status": str(run.status),
        "approval_state": str(run.approval_state or "not_required"),
        "target_count": int(run.target_count or 0),
        "command_count": int(run.command_count or 0),
        "runtime": str(run.runtime) if run.runtime else None,
        "device_targets": run.device_targets or None,
        "output_summary": run.output_summary or None,
        "stdout": run.stdout,
        "stderr": run.stderr,
        "exit_code": int(run.exit_code) if run.exit_code is not None else None,
        "duration_seconds": float(run.duration_seconds)
        if run.duration_seconds is not None
        else None,
        "approval_requested_at": run.approval_requested_at.isoformat()
        if run.approval_requested_at
        else None,
        "approval_decided_at": run.approval_decided_at.isoformat()
        if run.approval_decided_at
        else None,
        "created_at": run.created_at.isoformat() if run.created_at else None,
        "started_at": run.started_at.isoformat() if run.started_at else None,
        "completed_at": run.completed_at.isoformat() if run.completed_at else None,
    }


def _archive_due_script_execution_outputs(
    app,
    *,
    now: datetime | None = None,
    batch_size: int = 200,
) -> dict[str, object]:
    archive_now = now or datetime.utcnow()
    retention_days = max(
        1,
        int(app.config.get("SCRIPT_EXECUTION_OUTPUT_RETENTION_DAYS", 30) or 30),
    )
    archive_path = str(
        app.config.get("SCRIPT_EXECUTION_ARCHIVE_PATH", "instance/script_execution_archive")
    ).strip() or "instance/script_execution_archive"
    cutoff = archive_now - timedelta(days=retention_days)
    active_status_filter = func.lower(func.coalesce(ScriptExecution.status, "")).notin_(
        ["archive", "archived"]
    )
    due_query = ScriptExecution.query.filter(
        active_status_filter,
        ScriptExecution.created_at < cutoff,
        or_(
            ScriptExecution.stdout.isnot(None),
            ScriptExecution.stderr.isnot(None),
            ScriptExecution.output_summary.isnot(None),
        ),
    )
    due_for_archive = int(due_query.count())
    result: dict[str, object] = {
        "ok": True,
        "retention_days": retention_days,
        "archive_path": archive_path,
        "due_for_archive": due_for_archive,
        "archived_runs": 0,
        "archive_file": None,
    }
    if due_for_archive <= 0:
        return result

    archive_dir = _resolve_archive_path(app, archive_path)
    archive_dir.mkdir(parents=True, exist_ok=True)
    archive_file = archive_dir / f"script-executions-{archive_now.strftime('%Y%m%d')}.jsonl"
    result["archive_file"] = str(archive_file)

    while True:
        rows = (
            ScriptExecution.query.filter(
                active_status_filter,
                ScriptExecution.created_at < cutoff,
                or_(
                    ScriptExecution.stdout.isnot(None),
                    ScriptExecution.stderr.isnot(None),
                    ScriptExecution.output_summary.isnot(None),
                ),
            )
            .order_by(ScriptExecution.created_at.asc(), ScriptExecution.id.asc())
            .limit(max(1, int(batch_size)))
            .all()
        )
        if not rows:
            break
        with archive_file.open("a", encoding="utf-8") as handle:
            for row in rows:
                handle.write(
                    json.dumps(
                        _serialize_script_execution_for_archive(row),
                        sort_keys=True,
                    )
                )
                handle.write("\n")
                row.stdout = None
                row.stderr = None
                row.output_summary = None
                if str(row.status or "").strip().lower() not in {"archive", "archived"}:
                    row.status = "archived"
                db.session.add(row)
            handle.flush()
        if not _commit_with_retry(app, "script execution output archive retention"):
            result["ok"] = False
            break
        result["archived_runs"] = int(result["archived_runs"]) + len(rows)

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
    execution_archive_result = _archive_due_script_execution_outputs(app, now=now)
    logger.info(
        "Execution output policy check: retention_days=%s archive_path=%s due_for_archive=%s archived_runs=%s ok=%s",
        execution_archive_result.get("retention_days"),
        execution_archive_result.get("archive_path"),
        execution_archive_result.get("due_for_archive"),
        execution_archive_result.get("archived_runs"),
        execution_archive_result.get("ok"),
    )
    return {
        "rotation_days": rotation_days,
        "stale_secret_count": int(stale_secret_count),
        "audit_archive": archive_result,
        "execution_archive": execution_archive_result,
    }


def _should_start_scheduler(app, force: bool = False) -> bool:
    if force:
        return True
    if app.debug and os.environ.get("WERKZEUG_RUN_MAIN") != "true":
        return False
    return True


def start_snmp_scraper(app, force: bool = False) -> None:
    if not _should_start_scheduler(app, force=force):
        return
    global _scrape_thread, _ping_thread, _inventory_thread, _ipam_thread, _job_runner_thread
    _clear_poll_schedule_cache()
    with app.app_context():
        _heartbeat_poller_node(app, force=True)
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
            for thread in (
                _scrape_thread,
                _ping_thread,
                _inventory_thread,
                _ipam_thread,
                _job_runner_thread,
            )
        ):
            logger.warning("Poller start ignored because shutdown is still in progress.")
            return
        _stop_event.clear()
    if not _job_runner_thread or not _job_runner_thread.is_alive():
        _job_runner_thread = threading.Thread(
            target=_job_runner_loop,
            args=(app,),
            daemon=True,
            name="poll_job_runner",
        )
        _job_runner_thread.start()
    if not _poller_role_can_schedule(app):
        return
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
    if not _inventory_thread or not _inventory_thread.is_alive():
        _inventory_thread = threading.Thread(
            target=_inventory_loop,
            args=(app,),
            daemon=True,
            name="inventory_scraper",
        )
        _inventory_thread.start()
    if not _ipam_thread or not _ipam_thread.is_alive():
        _ipam_thread = threading.Thread(
            target=_ipam_loop,
            args=(app,),
            daemon=True,
            name="ipam_scraper",
        )
        _ipam_thread.start()


def stop_snmp_scraper(app, *, wait_timeout: float | None = None) -> bool:
    global _scrape_thread, _ping_thread, _inventory_thread, _ipam_thread, _job_runner_thread
    global _last_node_heartbeat_at, _last_stale_recovery_at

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
        ("ipam_scraper", _ipam_thread),
        ("inventory_scraper", _inventory_thread),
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

    with app.app_context():
        _release_named_lease(
            app,
            name="scheduler",
            holder_node_id=_resolve_poller_node_id(app),
        )
    _job_runner_thread = None
    _ipam_thread = None
    _inventory_thread = None
    _ping_thread = None
    _scrape_thread = None
    _last_node_heartbeat_at = None
    _last_stale_recovery_at = None
    return True


def _scrape_loop(app) -> None:
    while not _stop_event.is_set():
        start = time.time()
        interval = max(1, int(app.config.get("SNMP_SCRAPE_INTERVAL", 30)))
        is_leader = False
        try:
            with app.app_context():
                is_leader = _scheduler_node_is_leader(app)
            if is_leader:
                run_scrape_cycle(app)
        except Exception:
            logger.exception("SNMP scrape cycle failed.")
        elapsed = time.time() - start
        if is_leader:
            _stop_event.wait(max(0, interval - elapsed))
        else:
            _stop_event.wait(min(5, interval))


def _ping_loop(app) -> None:
    while not _stop_event.is_set():
        start = time.time()
        interval = max(2, int(app.config.get("PING_POLL_INTERVAL_SECONDS", 3)))
        is_leader = False
        try:
            with app.app_context():
                is_leader = _scheduler_node_is_leader(app)
            if is_leader:
                run_ping_cycle(app)
        except Exception:
            logger.exception("Ping scrape cycle failed.")
        elapsed = time.time() - start
        if is_leader:
            _stop_event.wait(max(0, interval - elapsed))
        else:
            _stop_event.wait(min(5, interval))


def _inventory_loop(app) -> None:
    while not _stop_event.is_set():
        start = time.time()
        interval = max(
            1, int(app.config.get("SNMP_INVENTORY_INTERVAL_SECONDS", 900) or 900)
        )
        is_leader = False
        try:
            with app.app_context():
                is_leader = _scheduler_node_is_leader(app)
            if is_leader:
                run_inventory_cycle(app)
        except Exception:
            logger.exception("SNMP inventory cycle failed.")
        elapsed = time.time() - start
        if is_leader:
            _stop_event.wait(max(0, interval - elapsed))
        else:
            _stop_event.wait(min(5, interval))


def _ipam_loop(app) -> None:
    while not _stop_event.is_set():
        start = time.time()
        interval = max(60, int(app.config.get("IPAM_SCAN_INTERVAL_SECONDS", 3600) or 3600))
        is_leader = False
        try:
            with app.app_context():
                is_leader = _scheduler_node_is_leader(app)
            if is_leader:
                run_ipam_scan_cycle(app)
        except Exception:
            logger.exception("IPAM scan cycle failed.")
        elapsed = time.time() - start
        if is_leader:
            _stop_event.wait(max(0, interval - elapsed))
        else:
            _stop_event.wait(min(5, interval))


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
        device.status = result.status
        now = datetime.utcnow()
        device.last_ping_poll_at = now
        device.last_updated = now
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
        "SNMP telemetry poll starting. %s timeout=%ss retries=%s mib_dir=%s mib_modules=%s",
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
            include_inventory=False,
        )
    except Exception:
        logger.exception("SNMP telemetry poll raised exception. %s", device_context)
        raise
    poll_duration_ms = int((time.monotonic() - poll_started) * 1000)
    logger.debug(
        "SNMP telemetry poll completed. %s duration_ms=%s snmp_success=%s error=%s diagnostics=%s",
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
        now = datetime.utcnow()
        device.last_snmp_poll_at = now
        device.last_updated = now
        commit_ok = _commit_with_retry(app, f"snmp poll for device {device_id}")
        if commit_ok:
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


def _execute_inventory_task(app, device_id: int) -> None:
    device = Device.query.get(device_id)
    if not device:
        db.session.rollback()
        return
    device_context = (
        f"device_id={device_id} "
        f"hostname={(device.hostname or '').strip() or 'n/a'} "
        f"ip={(device.ip_address or '').strip() or 'n/a'}"
    )
    logger.debug("SNMP inventory task starting. %s", device_context)
    snapshot = build_poll_snapshot(device)
    db.session.remove()
    snmp_timeout = int(app.config.get("SNMP_TIMEOUT_SECONDS", 1))
    snmp_retries = int(app.config.get("SNMP_RETRIES", 1))
    inventory_snmp_timeout, inventory_snmp_retries = _resolve_inventory_snmp_runtime(
        snmp_timeout=snmp_timeout,
        snmp_retries=snmp_retries,
        configured_timeout=app.config.get("SNMP_INVENTORY_TIMEOUT_SECONDS", 0),
        configured_retries=app.config.get("SNMP_INVENTORY_RETRIES", -1),
    )
    mib_dir = app.config.get("SNMP_MIB_DIR")
    mib_modules = app.config.get("SNMP_MIB_MODULES")

    inventory_started = time.monotonic()
    try:
        inventory_data = collect_device_inventory(
            snapshot,
            snmp_timeout=inventory_snmp_timeout,
            snmp_retries=inventory_snmp_retries,
            mib_dir=mib_dir,
            mib_modules=mib_modules,
        )
    except Exception:
        logger.exception("SNMP inventory task raised exception. %s", device_context)
        raise
    inventory_duration_ms = int((time.monotonic() - inventory_started) * 1000)
    logger.debug(
        "SNMP inventory task completed. %s duration_ms=%s error=%s interfaces=%s routes=%s",
        device_context,
        inventory_duration_ms,
        inventory_data.error or "none",
        len(inventory_data.interfaces or []),
        len(inventory_data.routes or []),
    )

    with _db_write_lock:
        device = Device.query.get(device_id)
        if not device:
            db.session.rollback()
            return
        apply_device_inventory_result(device, inventory_data)
        now = datetime.utcnow()
        device.last_inventory_poll_at = now
        if inventory_data.success:
            device.last_inventory_success_at = now
        device.last_updated = now
        commit_ok = _commit_with_retry(app, f"inventory poll for device {device_id}")
        if commit_ok:
            emit_device_update(device_id, "inventory")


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
        if success:
            device.last_updated = datetime.utcnow()
        if _commit_with_retry(app, "snmp walk") and success:
            emit_device_update(device_id, "walk")


def run_ping_cycle(app) -> None:
    if _stop_event.is_set() or not app.config.get("SNMP_SCHEDULER_ENABLED", True):
        return
    interval_seconds = max(2, int(app.config.get("PING_POLL_INTERVAL_SECONDS", 3) or 3))
    stagger_enabled = bool(app.config.get("POLL_STAGGER_ENABLED", True))
    with app.app_context():
        device_rows = (
            Device.query.with_entities(Device.id, Device.last_ping_poll_at)
            .order_by(Device.id)
            .all()
        )

    if not device_rows:
        return
    logger.debug(
        "Ping cycle enqueuing %s device(s). interval=%ss stagger=%s",
        len(device_rows),
        interval_seconds,
        stagger_enabled,
    )

    if stagger_enabled:
        _enqueue_staggered_cycle_jobs(
            app,
            [int(device_id) for device_id, _last_ping_poll_at in device_rows],
            task_key="ping",
            task_name="ping",
            interval_seconds=interval_seconds,
            priority=-10,
        )
        return

    now = datetime.utcnow()
    for device_id, last_ping_poll_at in device_rows:
        if _stop_event.is_set():
            logger.info("Ping cycle interrupted by shutdown request.")
            break
        if not _poll_interval_elapsed(
            last_ping_poll_at,
            now=now,
            interval_seconds=interval_seconds,
        ):
            continue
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
                execution_archive_ok = bool(
                    ((policy_signals.get("execution_archive") or {}).get("ok", False))
                )
                if not archive_ok or not execution_archive_ok:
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
            Device.query.with_entities(
                Device.id,
                Device.alive_check_method,
                Device.last_snmp_poll_at,
            )
            .order_by(Device.id)
            .all()
        )

    if not device_rows:
        return

    now = datetime.utcnow()
    enqueued = 0
    stagger_enabled = bool(app.config.get("POLL_STAGGER_ENABLED", True))
    eligible_device_ids = [
        int(device_id)
        for device_id, method, _last_snmp_poll_at in device_rows
        if (method or "ping").lower() in {"snmpv2", "snmpv3"}
    ]
    if stagger_enabled:
        enqueued = _enqueue_staggered_cycle_jobs(
            app,
            eligible_device_ids,
            task_key="snmp",
            task_name="snmp",
            interval_seconds=snmp_interval_seconds,
            priority=10,
        )
    else:
        for device_id, method, last_snmp_poll_at in device_rows:
            if _stop_event.is_set():
                logger.info("SNMP cycle interrupted by shutdown request.")
                break
            if (method or "ping").lower() not in {"snmpv2", "snmpv3"}:
                continue
            if not _poll_interval_elapsed(
                last_snmp_poll_at,
                now=now,
                interval_seconds=snmp_interval_seconds,
            ):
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
            "SNMP cycle enqueued %s job(s). interval=%ss stagger=%s",
            enqueued,
            snmp_interval_seconds,
            stagger_enabled,
        )

    # max_records is enforced during maintenance window in the block above.


def run_inventory_cycle(app) -> None:
    if _stop_event.is_set() or not app.config.get("SNMP_SCHEDULER_ENABLED", True):
        return
    interval_seconds = max(
        1, int(app.config.get("SNMP_INVENTORY_INTERVAL_SECONDS", 900) or 900)
    )
    stagger_enabled = bool(app.config.get("POLL_STAGGER_ENABLED", True))
    with app.app_context():
        device_rows = (
            Device.query.with_entities(
                Device.id,
                Device.alive_check_method,
                Device.last_inventory_poll_at,
            )
            .order_by(Device.id)
            .all()
        )

    if not device_rows:
        return

    eligible_device_ids = [
        int(device_id)
        for device_id, method, _last_inventory_poll_at in device_rows
        if (method or "ping").lower() in {"snmpv2", "snmpv3"}
    ]
    if not eligible_device_ids:
        return

    enqueued = 0
    if stagger_enabled:
        enqueued = _enqueue_staggered_cycle_jobs(
            app,
            eligible_device_ids,
            task_key="inventory",
            task_name="inventory",
            interval_seconds=interval_seconds,
            priority=5,
        )
    else:
        now = datetime.utcnow()
        for device_id, method, last_inventory_poll_at in device_rows:
            if _stop_event.is_set():
                logger.info("Inventory cycle interrupted by shutdown request.")
                break
            if (method or "ping").lower() not in {"snmpv2", "snmpv3"}:
                continue
            if not _poll_interval_elapsed(
                last_inventory_poll_at,
                now=now,
                interval_seconds=interval_seconds,
            ):
                continue
            enqueue_poll_job(
                app,
                device_id,
                "inventory",
                "inventory",
                scheduled_for=now,
                priority=5,
            )
            enqueued += 1

    if enqueued:
        logger.debug(
            "Inventory cycle enqueued %s job(s). interval=%ss stagger=%s",
            enqueued,
            interval_seconds,
            stagger_enabled,
        )


def run_walk_cycle(app) -> None:
    # Scheduled walks are disabled; walks run on-demand only.
    return


def run_ipam_scan_cycle(app) -> None:
    if _stop_event.is_set():
        return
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
        network_ids = [
            network_id
            for (network_id,) in IpamNetwork.query.with_entities(IpamNetwork.id)
            .order_by(IpamNetwork.id.asc())
            .all()
        ]
    if not network_ids:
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
