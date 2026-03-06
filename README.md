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

## Script execution sandbox defaults
Script execution remains gated and disabled by default:

```ini
[app]
script_execution_enabled = false
script_sandbox_runtime = docker
script_sandbox_dry_run = true
script_sandbox_require_host_key_approval = false
```

When enabled for development, the launcher API uses a containerized sandbox preflight path.
Keep `script_sandbox_dry_run = true` until command policy and approval workflow controls are implemented.
The Script Launcher executes approved scripts against selected devices and stores execution history (`/history`) including stdout/stderr.
Administrators can switch execution mode directly on the Script Launcher page using the runtime mode toggle (`Dry-run` / `Production`).

## SSH host key approvals (optional gate)
If you enable `script_sandbox_require_host_key_approval = true`, script execution is blocked until each target `host:port` has an approved key.

1. Sign in as an administrator.
2. Open `Settings` -> `Security` -> `SSH Host Key Approvals`.
3. Enroll the device host key using the same host/IP and SSH port used by the launcher.
4. Approve the enrolled key in the table.
5. Re-run the script launch.

Collect a key from PowerShell (if `ssh-keyscan` is available):
```powershell
ssh-keyscan -p 22 <device-ip> 2>$null | Select-Object -First 1
```
Paste the full line (for example `ssh-ed25519 AAAA...`) into the `Public key` field.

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
