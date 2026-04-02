# YAAR Poller Specification

## 1) Purpose
The poller is the execution plane for YAAR telemetry and inventory collection. It must be able to run on the same host as the web app for development, or on one or more separate hosts for production and OT deployments.

The design goals are:
- Separate scheduling from execution.
- Support multiple poller nodes without duplicate work.
- Allow remote pollers to operate against OT devices without requiring the web server to initiate direct OT polling.
- Keep polling stable under failure, restart, and partial outage conditions.
- Scale from a small lab deployment to hundreds of devices without code changes.

## 2) Roles
### 2.1 Scheduler
The scheduler is responsible for selecting due work and inserting poll jobs into the shared queue.

Rules:
- Only one scheduler should actively enqueue work for a given poller group at a time.
- Scheduler leadership is lease-based so another node can take over after failure.
- Scheduler logic must be idempotent; re-running a cycle must not create duplicate device work.

### 2.2 Worker
Workers claim queued jobs, execute them, and write results back to the database.

Rules:
- Workers must not assume they are the only consumer.
- Claims must be lease-based and recoverable if a worker dies mid-job.
- Jobs must be safe to retry after lease expiry.

### 2.3 Poller Node
A poller node is a runtime instance with a stable node id, heartbeat, role, and group membership.

Node metadata:
- `node_id`
- `node_name`
- `hostname`
- `role`
- `groups`
- `capabilities`
- `last_heartbeat_at`

## 3) Topology
### 3.1 Single-host development
The web app and one poller process may run on the same machine.

### 3.2 Split deployment
The web app may run independently from one or more poller hosts.

### 3.3 OT deployment
An OT site may host a poller node that polls only devices in its local group. The web server should not need network reachability into the OT segment if the OT poller can reach the devices and write back to the shared database.

### 3.4 Multiple pollers
Multiple pollers may run at the same time as long as:
- Each job is claimed by exactly one worker at a time.
- Group membership constrains which poller may claim a job.
- Scheduler leadership is leased.

## 4) Queue Model
The queue is database-backed and must be safe under concurrency and process restarts.

Required queue fields:
- `status`
- `task_key`
- `device_id`
- `poller_group`
- `scheduled_for`
- `attempts`
- `claimed_by_node_id`
- `lease_expires_at`
- `claim_token`

Required execution record fields:
- `runner_node_id`
- `started_at`
- `ended_at`
- `success`
- `error`

Behavior:
- Queued jobs may be coalesced by device and task type.
- Running jobs must be recoverable if a lease expires.
- Stale leases must be reclaimed automatically.
- Finalization must be idempotent.

## 5) Polling Cadence
### 5.1 Ping
Ping is the fastest cycle and is used for reachability and latency history.

### 5.2 SNMP telemetry
SNMP telemetry should be a lightweight cycle that captures current operational state and device metadata.

Telemetry cycle responsibilities:
- SNMP GET-based status collection.
- Monitored OID reads.
- Device status updates.
- Ping-aligned health evaluation where relevant.
- Successful SNMP telemetry should prevent an `Offline` result even if recent ping failures exist; that conflict state is `Warning`.

Telemetry cycle must not require a full interface or route discovery walk to succeed.

### 5.3 Inventory
Inventory is a separate, slower cadence.

Inventory cycle responsibilities:
- Interface inventory.
- IP addressing inventory.
- Neighbor discovery.
- Routing table inventory.
- Any other walk-heavy topology data.
- Use SNMP GETBULK for walk-heavy inventory where the device/protocol supports it.

Inventory must not block telemetry freshness.

### 5.4 Walks
Manual SNMP walks remain on-demand and are not part of the scheduled telemetry loop.

## 6) Reliability
The poller must handle:
- Worker crashes.
- Scheduler crashes.
- Lease expiry and recovery.
- Database contention.
- Temporary device unreachability.
- Partial poll success.

Failure policy:
- A failed telemetry job should not erase previously known inventory.
- A failed inventory job should not invalidate successful telemetry.
- The system should keep the last known good state until a newer successful result replaces it.
- Device availability should be derived from cached per-device ping state, not by scanning raw ping history on page render.
- The default offline threshold is 3 consecutive ping failures.

## 7) Scaling
The poller should scale by:
- Running more worker processes or hosts.
- Partitioning devices by poller group.
- Keeping scheduler work lightweight.
- Avoiding long-running work inside the scheduler loop.
- Bounding per-device and global concurrency.

Avoid:
- In-memory-only queue state.
- Per-device threads that scale linearly with fleet size.
- Full inventory walks on every telemetry cycle.
- Web-server-bound polling for remote sites.

## 8) Database Target
PostgreSQL is the production target.

SQLite is acceptable for local development and single-host testing, but it is not the preferred production datastore for multi-poller deployments.

Required database qualities:
- Durable job leasing.
- Safe concurrent writes from multiple pollers.
- UTC timestamps.
- JSON-friendly metadata.
- Indexes that support queue claims and recovery.

## 9) Configuration
Recommended poller settings:
- `POLLER_ROLE`
- `POLLER_NODE_ID`
- `POLLER_NODE_NAME`
- `POLLER_GROUP`
- `POLLER_GROUPS`
- `POLL_JOB_LEASE_SECONDS`
- `SCHEDULER_LEASE_SECONDS`
- `POLLER_HEARTBEAT_SECONDS`
- `POLLER_STALE_RECOVERY_INTERVAL_SECONDS`
- `SNMP_SCRAPE_INTERVAL`
- `SNMP_INVENTORY_INTERVAL_SECONDS`
- `PING_POLL_INTERVAL_SECONDS`
- `PING_FAILURES_OFFLINE_THRESHOLD`
- `POLL_GLOBAL_MAX_CONCURRENCY`
- `POLL_PER_DEVICE_MAX_CONCURRENCY`

## 10) Acceptance Criteria
The redesign is complete when:
- One or more poller nodes can run without duplicate job execution.
- Remote pollers can be assigned device groups.
- Telemetry continues when inventory is delayed or failing.
- Poller runtime health is heartbeat-based and idle time between cycles is not reported as failure.
- Stale jobs are reclaimed automatically.
- The web server is no longer required to execute direct device polling.
- PostgreSQL is documented and supported as the production backend.
