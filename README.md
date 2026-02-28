# YAAR Run Instructions

## Prerequisites
- Python 3.11+ (recommended)
- Optional: Docker (for Redis, recommended)

## 1) Create and activate the virtual environment
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

## 2) Install dependencies
```powershell
pip install -r requirements.txt
```

## 3) Configure secrets
YAAR requires a master key to encrypt/decrypt SNMP secrets.

Option A: Environment variable (recommended)
```powershell
$env:YAAR_MASTER_KEY="PASTE_FERNET_KEY"
```

Option B: Config.ini
```ini
[snmp]
community_key = PASTE_FERNET_KEY
```

Option C: Config.local.ini (local-only overrides)
```ini
[snmp]
community_key = PASTE_FERNET_KEY
```
`Config.local.ini` is loaded after `Config.ini`, so it overrides matching keys and stays local (already git-ignored).

To generate a key:
```powershell
python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
```

## 4) Configure Socket.IO message queue (required for real-time updates)
Real-time UI updates require a Redis message queue.

### Configure `Config.ini` or `Config.local.ini`
```ini
[docker]
container_name = yaar_redis_broker
redis_image = redis:7
redis_host_port = 6379
redis_container_port = 6379

[socketio]
message_queue = redis://localhost:6379/0
require_message_queue = true
healthcheck_timeout_seconds = 2
```
If you change `redis_host_port`, update `socketio.message_queue` to match that host port.

### Initialize and manage Redis (Docker)
Use `docker_management.ps1` to bootstrap and manage the Redis container.

Initialize once (creates container if missing, updates `container_name` to `yaar_redis_broker`):
```powershell
.\docker_management.ps1 --init
```

Check Docker, engine, image, container, and Redis port mappings:
```powershell
.\docker_management.ps1 --check
```

Start, restart, or stop:
```powershell
.\docker_management.ps1 --start
.\docker_management.ps1 --restart
.\docker_management.ps1 --stop
```

Optional environment overrides:
```powershell
$env:SOCKETIO_MESSAGE_QUEUE="redis://localhost:6379/0"
$env:SOCKETIO_REQUIRE_MESSAGE_QUEUE="true"
$env:SOCKETIO_HEALTHCHECK_TIMEOUT_SECONDS="2"
```

## 5) Run the web app
```powershell
python .\run.py
```

## 6) Run the poller (separate terminal)
```powershell
python .\poller.py
```

## Troubleshooting
- SNMP decrypt warnings: ensure `YAAR_MASTER_KEY` or `community_key` is set.
- Real-time UI not updating: run `.\docker_management.ps1 --check` and confirm Redis container is running and port mapping exists.
- Broker health check: `GET /api/health/broker` returns `200` when healthy, `503` when unhealthy.
- Increase logging detail:
```ini
[logging]
level = DEBUG
```

## Optional: Adjust poll intervals
```ini
[snmp]
scrape_interval_seconds = 20
timeout_seconds = 4
retries = 1
```
