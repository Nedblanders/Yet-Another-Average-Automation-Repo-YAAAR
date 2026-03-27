# YAAR Run Instructions

## Prerequisites
- Python 3.11+ (recommended)
- Optional: Docker (for Redis, recommended)
- PostgreSQL is the recommended production database; SQLite is fine for local development and single-host evaluation.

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

Poller deployments can also run on a separate host from the web app. In production, use `POLLER_ROLE`, `POLLER_NODE_ID`, `POLLER_NODE_NAME`, and `POLLER_GROUP` / `POLLER_GROUPS` to split scheduler and worker responsibilities and to pin remote OT devices to the correct poller group.

Recommended deployment modes:

- Development: one host, one web app, one poller.
- Production: web app on one host, one or more poller nodes on separate hosts.
- OT/IT split: deploy a poller inside the OT segment and assign devices to an OT poller group so the web server does not need direct device reachability.

## Script execution sandbox defaults
Script execution remains gated and disabled by default:

```ini
[app]
script_execution_enabled = false
script_sandbox_runtime = docker
script_sandbox_dry_run = true
script_sandbox_require_host_key_approval = true
script_sandbox_require_execution_approval = true
script_sandbox_image = yaar-script-sandbox:latest
script_sandbox_network_mode = bridge
script_sandbox_timeout_seconds = 300

[security]
script_execution_output_retention_days = 30
script_execution_archive_path = instance/script_execution_archive
```

The launcher now executes inside a Docker sandbox. Host-side SSH execution has been removed from the app runtime.
`script_sandbox_network_mode = bridge` is the practical default because the sandbox must be able to reach managed devices over SSH.
Keep `script_sandbox_dry_run = true` until you are ready to run production executions inside the container.
`script_sandbox_require_host_key_approval = true` is the safer default for real deployments; set it to `false` only if you want TOFU auto-learning.
`script_sandbox_require_execution_approval = true` gates production runs for non-admin users behind an approval request and admin decision.
The Script Launcher executes approved scripts against selected devices and stores execution history (`/history`) including stdout/stderr until retention archives older output.
Sensitive command output is redacted before it is persisted in execution history.
Administrators can switch execution mode directly on the Script Launcher page using the runtime mode toggle (`Dry-run` / `Production`).
Production mode is blocked unless host-key approval, execution approval, and output-retention safeguards are enabled.
The sandbox image is built from `Dockerfile.script-sandbox` and uses `requirements-sandbox.txt` so the web app no longer needs to ship the SSH client dependency itself.

## SSH host key approvals (optional gate)
If you enable `script_sandbox_require_host_key_approval = true`, sandbox execution is blocked until each target `host:port` has an approved key.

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
- Polling appears stale: confirm the poller node is running, the node heartbeat is updating, and device poller-group membership matches the poller host.
- Sandbox execution fails to start: confirm the sandbox image exists locally or in your registry and that Docker can run containers with the configured network mode.
- Increase logging detail:
```ini
[logging]
level = DEBUG
```

## Backups and Configs
The Backups and Configs page uses vendor-aware SSH pull profiles and stores versioned backup artifacts in the application database.

Current collection profiles:
- Cisco IOS/NX-OS: `show running-config` and `show startup-config`
- Arista EOS: `show running-config` and `show startup-config`
- Juniper Junos: `show configuration | display set | no-more`

Operational notes:
- The default strategy is pull-based CLI collection over SSH.
- SSH host-key approval follows `script_sandbox_require_host_key_approval`.
- Devices need a stored SSH username and password to be backup-ready.
- `default_scope = preferred` captures the primary source per vendor; `all_supported` captures every supported source for that profile.
- SCP/SFTP/TFTP export is not the default collector in this implementation; treat it as a future extension for vendor-specific cases.

## Optional: Adjust poll intervals
```ini
[snmp]
scrape_interval_seconds = 20
inventory_interval_seconds = 300
poll_stagger_enabled = true
timeout_seconds = 4
retries = 1
```

## Poller configuration notes
Use the poller settings in `Config.ini` or `Config.local.ini` to control runtime behavior:

- `POLLER_ROLE` - scheduler, worker, or all-in-one
- `POLLER_GROUP` and `POLLER_GROUPS` - device placement for remote or segmented sites
- `POLL_JOB_LEASE_SECONDS` - job claim lease window
- `SCHEDULER_LEASE_SECONDS` - leader lease for enqueueing cycles
- `SNMP_SCRAPE_INTERVAL` - telemetry cadence
- `SNMP_INVENTORY_INTERVAL_SECONDS` - inventory cadence
- `PING_POLL_INTERVAL_SECONDS` - reachability cadence
- `PING_FAILURES_OFFLINE_THRESHOLD` - consecutive ping failures before a device is treated as offline

For production, keep telemetry lightweight and let inventory run on a slower cadence. Inventory and manual walks now use bulk walking where the target supports it, while scalar telemetry remains GET-based. This reduces the risk that a slow walk blocks fresh SNMP status updates.
