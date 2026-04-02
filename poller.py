from pathlib import Path
import logging
import os
import sys
import time

from sqlalchemy import text

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from yaar import create_app
from yaar.app_config import configure_logging, load_config
from yaar.extensions import db
from yaar.models import PollJob
from yaar.snmp_scraper import start_snmp_scraper, stop_snmp_scraper

logger = logging.getLogger("yaar.poller")


def _is_redis_broker_unreachable(error_message: str) -> bool:
    message = (error_message or "").lower()
    if "redis broker health check failed" not in message:
        return False
    return any(
        marker in message
        for marker in (
            "timeout",
            "timed out",
            "connection refused",
            "no route to host",
            "name or service not known",
            "temporary failure in name resolution",
            "cannot assign requested address",
            "network is unreachable",
        )
    )


def _run_startup_smoke_check(app) -> tuple[bool, str]:
    try:
        with app.app_context():
            db.session.execute(text("SELECT 1"))
            queued_jobs = PollJob.query.filter_by(status="queued").count()
            running_jobs = PollJob.query.filter_by(status="running").count()
        return (
            True,
            f"Database check passed. queued_jobs={queued_jobs} running_jobs={running_jobs}",
        )
    except Exception as exc:
        logger.exception("Poller startup smoke-check failed.")
        return False, str(exc)


def _shutdown_timeout_seconds(app) -> float:
    try:
        timeout_seconds = float(
            app.config.get("POLLER_SHUTDOWN_TIMEOUT_SECONDS", 0) or 0
        )
    except (TypeError, ValueError):
        timeout_seconds = 0.0
    if timeout_seconds <= 0:
        try:
            timeout_seconds = float(app.config.get("SNMP_TIMEOUT_SECONDS", 1) or 1)
        except (TypeError, ValueError):
            timeout_seconds = 1.0
    return max(1.0, timeout_seconds)


def _force_exit(status: int) -> None:
    logging.shutdown()
    os._exit(status)


def main() -> int:
    config = load_config()
    configure_logging(config)
    try:
        app = create_app()
    except RuntimeError as exc:
        error_message = str(exc)
        if _is_redis_broker_unreachable(error_message):
            logger.error(
                "Poller startup failed: Redis server is not reachable. %s",
                error_message,
            )
            return 1
        logger.error("Poller failed during app initialization: %s", error_message)
        return 1
    except Exception:
        logger.exception("Poller failed during app initialization.")
        return 1

    logger.info("Poller starting (pid=%s).", os.getpid())
    ok, message = _run_startup_smoke_check(app)
    if not ok:
        logger.error("Poller startup smoke-check failed: %s", message)
        return 1
    logger.info("Poller startup smoke-check passed: %s", message)
    try:
        start_snmp_scraper(app, force=True)
        logger.info("Poller loops started.")
    except Exception:
        logger.exception("Poller failed to start scraper loops.")
        return 1
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        timeout_seconds = _shutdown_timeout_seconds(app)
        logger.info(
            "Poller shutdown requested. Waiting up to %.1fs for active polls.",
            timeout_seconds,
        )
        try:
            clean_shutdown = stop_snmp_scraper(app, wait_timeout=timeout_seconds)
        except Exception:
            logger.exception("Poller shutdown sequence failed.")
            clean_shutdown = False
        if clean_shutdown:
            logger.info("Poller shutdown completed cleanly.")
            return 0
        logger.error(
            "Poller shutdown timed out after %.1fs. Forcing worker termination.",
            timeout_seconds,
        )
        _force_exit(1)
    except Exception:
        logger.exception("Poller crashed.")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
