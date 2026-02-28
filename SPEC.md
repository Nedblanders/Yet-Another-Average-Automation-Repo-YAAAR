# Yet Another Automation Repository (YAAR) Project Specification

## 1) Overview
YAAR is a Flask-based network device inventory and monitoring system. It polls
devices with ICMP ping and SNMPv2c, stores time-series and inventory metadata,
and exposes a web UI for device management, SNMP walk browsing, site hierarchy,
interface analytics (throughput, utilisation, errors, availability), IPv4 IP
address management (VLSM subnetting, reservations, scans), and administration.

The goal of YAAR is to provide helpful tools that are commonly used by network engineers
and to provide an intuitive user friendly introduction to some automation functionality.
This tool has been designed using Cisco CML and is not intended for production use.

This tool automates backups, script execution for many devices and site management.
Eventually this tool will incorporate AI sentiment analysis for script execution for
intent validation, as well as display automatically generated network maps.

### 1.1 Operating Constraints (Confirmed)
- Deployment: Single-host only.
- Scale: 10-20 devices in 3 months, up to 500 devices in 12 months.
- Database: SQLite is the current backend; PostgreSQL is the target backend with a documented migration path.
- Maintenance window: User-configurable off-hours; default 10 PM to 2 AM AEST.
- Timezone: Default Australia/Brisbane; user-selectable for both timezone and business hours.
- Maintenance behavior: Retention and size-cap cleanup only run inside the maintenance window.
  If a window is missed, cleanup waits until the next window.
- UI direction: Friendly, professional, engineering-focused (not NOC-monitoring oriented).
- Containers are allowed for sandboxed automation.

## 2) Goals
### 2.1) Troubleshooting and monitoring support
- Provide near-real-time device reachability (ping) and SNMP telemetry.
- Provide historical latency information that can be used to determine link interference for PTP/wireless links.
- Maintain an inventory of device interfaces, IPs, neighbors, and routes.
- Provide interface history charts for throughput, utilisation, errors, and availability.
- Enable view of current routing table and interface details for each device.
- Distinguish admin-down vs protocol-down interface status; admin-down does not
  trigger device warning state.
- Decode SNMP/MIB values into human-friendly display values (enumerations, IPs,
  CDP capabilities, etc.) with fallback to raw when no translation is available.
- Enable modular, reusable polling to support future external pollers.
- Provide a path to SNMPv3 and PostgreSQL-based deployments.
### 2.2) Configuration Management
- Capture device changes over time (hostname, status, interface state, etc.).
- Support configurable SNMP walk collection with retention controls.
- Enable configuration management for network devices
- Enable configuration diff checking between running and startup configruations.
- Enable automated configuration backup
- Enable a path to Syslog capture for realtime error tracking
### 2.3) Network Automation/Management
- Provide SSH based script execution for one or more network devices.
- Provide routing protocol labels (static/locally connected/OSPF/etc.) and
  protocol filtering on the device routing table.
- Enable automatic network map creation.
- Provide a review and approval pipeline for automation jobs for configuration and script review
- Enable the execution of scripts and transfer of files to and from network equipment
- Enable a pathway to vendor agnostic automation in the future with YANG/NETCONF rather than pure SSH
### 2.4) IP Address Management
- Provide an IPv4 IPAM workspace for network, subnet, and address lifecycle tracking.
- Support VLSM parent/child subnet modeling and drilldown.
- Support quick reservations, DHCP range reservation, manual edits, bulk release/clear, and per-IP history.
- Support network collections and CSV export for networks and per-network addresses.
- Support ping-based scan updates for address status and warning visibility.

## 3) Architecture
### 3.1 Components
- Web server: Flask app handling UI, admin auth, and CRUD operations.
- Poller service: Separate process for ping/SNMP polling and maintenance jobs (no poll threads inside the web app).
- Job queue: SQLite-backed poll job tables for deterministic scheduling and auditability.
- Database: SQLAlchemy ORM, currently SQLite (WAL enabled). A documented migration path to PostgreSQL is required.
- MIB tooling: Optional MIB compilation and name resolution using pysmi/pysnmp. (External to the main program)
- Automation runner: Containerized execution environment for scripts/configs (planned).

### 3.2 Concurrency Model (Target)
- Poller service owns scheduling and executes jobs from the queue.
- Per-device queueing with coalescing: if a device already has a pending job for a task type,
  update the scheduled time rather than skipping.
- Ping and SNMP may overlap, but enforce per-device and global concurrency limits.
- DB write serialization + retry retained for SQLite stability.

### 3.3 Planned Decoupling
- Near-term: REST API for external pollers to submit data.
- Long-term: Pollers write directly to PostgreSQL after migration; support partitioned time-series storage.

### 3.4 Database Migration Path (Required)
- Use migrations (Alembic) even while running on SQLite.
- Keep schema and types compatible with PostgreSQL (timestamps in UTC, JSON-friendly fields).
- Document migration steps: export, import, verify, cutover, rollback.
- Add a config switch to select backend (`DATABASE_BACKEND` or `SQLALCHEMY_DATABASE_URI`).

### 3.5 Real-time UI Updates (WebSocket)
- All UI refreshes must be event-driven via WebSocket (no periodic polling loops).
- Socket.IO message queue is required for multi-process real-time updates (poller + web app).
- Dashboard/Device UI updates are triggered by `device_update` / `dashboard_update` events.
- HTTP fetches may be used only as on-demand refreshes triggered by WebSocket events
  (no fixed-interval GET polling). This ensures consistent UX without constant HTTP traffic.

## 4) Data Model (Summary)
### 4.1 Core Entities
- Device: Addressing, SNMP settings, status, metadata, and enrollment provenance/state (`enrollment_source`, `enrollment_completed`). A device represents a piece of networking or user equipment.
- Site / SiteElement: Hierarchical site structure (building/room/rack/unit).
- User: Auth and admin.
- Group / Script: Script grouping and metadata (execution flow planned).

### 4.2 Telemetry & Inventory
- DeviceSnmpSample: SNMP samples with metadata.
- DevicePingSample (Near-Term): Ping samples (currently stored in DeviceSnmpSample).
- DeviceSnmpWalk: Walk results with optional MIB name resolution. (Used to identify fields that can be monitored and as part of scanning interfaces/cdp neighbours etc.)
- DeviceMonitoredOid: Per-device monitored OIDs. (Users add specific montired OIDs to a watch list to keep track of their values.)
- DeviceInterface / Address / Neighbor: Interface and neighbor inventory.
- DeviceInterfaceSample: Time-series interface telemetry (throughput/utilisation/errors/discards/status).
- DeviceRoute: Routing table inventory.
- DeviceChange: Audit trail for changes detected by SNMP/manual edits.
- IpamNetwork / IpamAddress / IpamAddressHistory / IpamCollection: IPv4 network hierarchy, address state (including `auto_enroll_ping` opt-in), audit history, and logical operator collections.

### 4.3 Operations & Security (Planned)
- PollJob / PollJobRun: Scheduled poll jobs and execution records.
- AuditEvent: Immutable audit records for logins, script changes, and execution attempts.
- SecretStore: Local encrypted secrets (SNMPv2 community, SNMPv3 keys, automation secrets).

## 5) Polling Behavior
### 5.1 Ping Polling
- Runs on `PING_POLL_INTERVAL_SECONDS` via the poller service job queue.
- Pings every device to support latency analysis (including SNMP devices).
- Near-Term: Store ping results in `DevicePingSample` (currently in `DeviceSnmpSample`).
- Used on the Device page to show latency over time.
- Support for devices with ping disabled (per-device setting).
- IPAM auto-enrolled devices default to ping-only monitoring until onboarding is completed.

### 5.2 SNMP Polling
- Runs on `SNMP_SCRAPE_INTERVAL` via the poller service job queue.
- Polls devices using SNMPv2 or SNMPv3 based on onboarding selection.
- SNMPv3 is the default selection for new devices but not enforced.
- Collects standard OIDs + device-defined monitored OIDs.
- Updates device metadata, interface inventory, and routing inventory.
- Persists per-poll interface telemetry samples for history charts.
- Stores SNMP data in `DeviceSnmpSample`.
- Decodes SNMP values to display-friendly formats (MIB enums, IPs, CDP capabilities,
  etc.) and falls back to raw values when a translation is not available (no backfill).
- If no data is recieved for the most recent pings, data is shown as stale on the deices page.
- Devices can be quick-added using SNMP to autofill their details where applicable.

### 5.3 SNMP Walk Polling
- On-demand only (no scheduled walks).
- Used for exploration of a new device type without in-built support to manually add OIDs to track.
- Walks are initiated manually by users to discover additional OIDs.
- Stores results in `DeviceSnmpWalk` with optional MIB name resolution and display
  values for decoded output.
- Walks run via a dedicated queue/lock and are not blocked by scheduled SNMP polling.

### 5.4 Retention
- SNMP samples retained for `SNMP_DATA_RETENTION_DAYS`.
- Interface samples retained for `SNMP_DATA_RETENTION_DAYS`.
- Walks retained for `SNMP_WALK_RETENTION_DAYS`.
- Size cap: Default 5 GB (configurable) applies to time-series + walks only.
- Retention and size-cap cleanup run nightly within the user-defined maintenance window.
- If a maintenance window is missed, cleanup waits until the next window.

## 6) Configuration
Key SNMP/poller/IPAM settings (Config.ini):
- `SNMP_SCRAPE_INTERVAL` - The frequency that an SNMP poll is executed
- `PING_POLL_INTERVAL_SECONDS` - The frequency a ping is executed (min 2 seconds)
- `SNMP_WALK_SCHEDULER_INTERVAL_SECONDS` - Currently disabled, was a legacy setting for intial development
- `SNMP_TIMEOUT_SECONDS`, `SNMP_RETRIES`
- `SNMP_WALK_*` (roots, interval, retention, max OIDs)
- `POLL_MAX_WORKERS` (0 = one worker per device)
- `DB_WRITE_RETRY_*` (serialization and retry behavior)
- `POLL_GLOBAL_MAX_CONCURRENCY`, `POLL_PER_DEVICE_MAX_CONCURRENCY`
- `IPAM_SCAN_INTERVAL_SECONDS` (scheduled network ping scan cadence)
- `IPAM_PING_TIMEOUT_SECONDS`, `IPAM_SCAN_MAX_WORKERS`
- `IPAM_PING_ATTEMPTS`, `IPAM_PING_SUCCESS_THRESHOLD`, `IPAM_PING_RETRY_DELAY_SECONDS`
- `SNMP_DATA_MAX_GB` (size cap for time-series + walks; default 5 GB)
- `MAINTENANCE_WINDOW_START`, `MAINTENANCE_WINDOW_END`, `MAINTENANCE_TIMEZONE`
- `SNMP_DEFAULT_MODE` (default selection for onboarding, e.g., snmpv3)
- `SCRIPT_EXECUTION_ENABLED` (feature gate)
- `DATABASE_BACKEND` (future; SQLite now, Postgres later)

## 7) Security & Auth
- Initial admin setup required before use. (setup wizard creates admina account)
- Login required for all UI routes.
- CSRF protection enabled.
- Secrets stored in a local encrypted store (master key required; no fallback to SECRET_KEY).
- SNMP community strings and SNMPv3 keys are encrypted at rest.
- SSH host key verification required for automation.
- Audit logging required for login, configuration changes, and automation attempts.
- Script execution remains disabled until sandboxing, approvals, and audit controls are implemented.

## 8) Script Management
### 8.1) Script Manager
- Admin-only create/update/delete handled in Script Workspace; non-admin users have read-only access.
- Condensed scripts table includes creator and collapses to maximize the detail pane.
- Detail pane shows script metadata in a collapsible "Script details" section (type, name, description, status, review status, created by, last updated, reviewed by, version).
- Row-based script view with line numbers and inline comment threads stored out-of-band (JSON).
- Script status + review status fields exposed (enabled/paused/disabled, draft/in_review/approved).
- Version history snapshots on create/update; viewable in the UI.
- Default seeded scripts include "Show running config" and "Show version".
- Notifications generated for script updates and comment replies; unread count shown in the sidebar.
- Script execution is gated by `SCRIPT_EXECUTION_ENABLED` and remains disabled until security controls are implemented.
- BUG: Notifications are not working
- BUG: Comments do not persist
- BUG: Comment pop up window is cut off by side of table and the side of the screen - need to move it to the left of the comment as the comment icon is justified right.
- TODO: Implement the review and approvals tooling
- TODO: Implement an "Run Script Function" described at 8.3 Execution workflow.

### 8.2) Script Workspace
- Dedicated editing page for creating and updating scripts.
- Two editing modes: line editor (add above/below, move up/down, soft delete) and bulk editor.
- Deleted lines remain visible until save; new lines are highlighted in the line editor.
- Dynamic values use `{{variable}}` placeholders with metadata (name, description, sample value) stored alongside script metadata.
- Preview replaces placeholders with sample values to show staged output.
- Compare configuration renders side-by-side, word-level diffs against any saved version with line matching.

### 8.3) Execution Workflow
- Script launcher supports:
  - Individual devices or groups (by site or device name).
  - Scheduled execution.
- Privilege detection (enable mode) and authentication checks.
- Terminal access:
  - Live device terminal.
  - Auth validation terminal (pre-run).
- Support for dynamic values:
  - Device specific fields entered during pre-execution to support values that differ device to device.
- Execution must run inside a containerized sandbox with restricted filesystem and network egress.
- Shared service account (TACACS) is acceptable initially; optional per-device dynamic secrets are supported.
- Host key verification is mandatory.
- Command allow-lists by vendor required (block risky commands by default).
- All executions are audited (who, what, where, when, result).
- Execution is disabled until the above security controls are implemented (MVP-critical).

## 9) Configuration Management
### 9.1) Configuration Manager
- Configuration Manager mirrors Script Manager for saved configuration templates.
- Configurations can be marked as full or partial templates; inventory supports filtering and name search.
- Configuration Workspace captures vendor, applicability, target model, and configuration type metadata.
- Partial templates can be inserted into full configurations; dynamic values, comments, and diffs carry over.
- Configuration exports download as `{config_name}-{version}.txt`.
- Supports dynamic values for variable substitution using Jinja2 like format
- Preview tab to view full configuration examples.
- Long Term: Implement scratch-like generation interface

### 9.2) Configuration Generator
- Generates complete configurations for one or more devices from a template.
- Supports generating from full or partial configuration templates.
- Spreadsheet-style input table uses dynamic values as columns with a sample/default row.
- "Add rows to start" guidance with expandable, paginated previews (10 per page).
- Copy-to-all row lets users apply shared values across every row.
- CSV import from file upload or paste, with selectable header row, auto-detected delimiters, and append-only behavior.
- Export CSV template headers and export current dynamic values for reuse.
- Row completeness shows status icons with missing values highlighted in red.
- Rows with missing values are skipped during generation with a warning listing missing fields.
- Row actions include duplicate, clear, and remove to speed bulk edits.
- Generated list uses tight single-line rows that expand to show full previews.
- Filename rename uses a button that reveals a temporary input per row.
- Optional filename overrides per generated configuration; download-all uses overrides.
- Template selection uses a searchable modal list with type filtering; selected name shows in the Device values header with hover details.
- Tools menu toggles presets, copy-to-all, and sample rows (sample row auto-hides after a complete entry).
- Download all generated configurations in one action.
- Global presets for copy-to-all values stored locally.
- Generated configurations are downloadable as text files with dynamic values highlighted.
- BUG: The text in the first column is cut off
- TODO: Implement functionality to copy the config (So it can be pasted into a device)

### 9.3) IP Address Manager (IPv4)
- Dedicated IPAM page (`/ipam`) with two browser modes: network tree view and collection view.
- Network browser table includes CIDR, VRF, site, VLAN, and supports search by network metadata or IP.
- Supports VLSM hierarchy with optional parent subnet assignment during create and nested subnet expand/collapse in browser and address views.
- Network management (admin): create/edit/delete networks with VLAN, VRF, site, description, and parent subnet metadata.
- Collections (admin): create/edit collections, add/remove networks, and prompt to inherit collection membership for newly created VLSM child subnets.
- Address table supports search, allocation filter (`all`/`free`/`not_free`), pagination (25/50/100/255), and status/flag badges (gateway, DHCP, child subnet ownership, auto-ping, enrolled/pending enrollment).
- Address operations (admin): add/edit/delete address rows, reserve unallocated rows, release in-use rows, bulk release, bulk clear, quick reserve by count/start IP, and DHCP range reservation.
- IPAM-to-device auto-enrollment is opt-in per address via `auto_enroll_ping` (quick reserve and per-address edit/create); when selected, eligible rows (`in_use`, non-DHCP) are auto-added to the poller inventory as ping-only devices.
- Duplicate prevention is enforced for IPAM auto-enrollment by normalized IPv4 matching against existing devices; APIs return both created and already-enrolled counts.
- Enrollment state in IPAM is derived from linked device metadata:
  - `Enrolled`: device added manually/SNMP or IPAM device with onboarding completed.
  - `Pending Enrollment`: IPAM-created device awaiting onboarding completion.
- History modal shows per-IP timeline entries including status changes, actor, comments, flags, and ping details.
- Exports include all networks CSV and selected-network addresses CSV.
- Access control: browsing is available to authenticated users; all mutations are admin-gated (`can_manage`).

### 9.4) Device Manager Enrollment Workflow
- Device Manager includes views for `All Devices`, `Managed Devices`, and `Waiting onboarding`.
- `Waiting onboarding` contains devices with `enrollment_source = ipam` and `enrollment_completed = false`.
- `Managed Devices` contains all devices not in the waiting-onboarding state (manual, SNMP-added, and completed IPAM onboarding).
- Waiting-onboarding rows expose a `Complete enrollment` action that opens a focused form to finalize monitoring settings (including optional SNMPv2/v3 configuration).
- Completing onboarding sets `enrollment_completed = true`, keeps source provenance as IPAM, synchronizes IPAM assignment metadata, and queues an immediate monitoring job (ping or SNMP based on selected method).
- Legacy URL filter compatibility is retained: `view=ipam` maps to the waiting-onboarding tab.

### 10) AI Sentiment Analysis (Future)
- For configurations and scripts
- Assistant validates script intent vs device manuals.
- The description of the scripts function and its target device model and manufacturer are included in the prompt.
- We need to implement a parser to check for secrets before sending to AI. Or make it send example values.
- Shows a disclaimer about sensitive information such as plaintext secrets.

## 11) Backups & Config Management (Planned)
- Automated pull of running/startup configs per device.
- Error reporting for failed backups.
- Diff view for configuration changes and changes that are not written (Different startup and running config)
- Generate scripts from configuration deltas.
- Generate templates from existing configurations

## 12) History & Audit (Planned)
- Execution history for scripts (what ran, where, when, and by whom).
- Visual audit trail for device changes already tracked via DeviceChange.

### 12.1) Script/Config Audit and Review
- End-to-end generate, peer review and validation of scripts and configuration
- This should be optional and to users discretion
- Users should be able to request review of a config from a peer or manager
- There should be no extra role for that at this stage - the user shoudl be able to simply select another user
- Where no other user exists this functionality should not be allowed

## 13) Protocol Roadmap
- SNMPv2c: implemented and supported.
- SNMPv3: implemented and supported; default-selected during onboarding, not enforced.
- NETCONF support: planned.
- RESTCONF support: planned.
- YANG model support: planned.

## 14) Open Questions / Confirmations
- Q: Should tasks queue per device (vs. skip while busy) to guarantee every poll?
- A: Queue per device with coalescing. No silent skipping. Show backlog and poll delay in UI and logs.

- Q: Should per-device locking allow ping and SNMP to overlap on the same device?
- A: Yes. Ping and SNMP are independent, with per-device and global concurrency limits.

- Q: How should script execution credentials be stored and audited?
- A: Use a shared TACACS service account initially. Store secrets in a local encrypted store.
  Support per-device dynamic secrets as optional values. All executions are audited.

- Q: How should SNMP mode be selected?
- A: Onboarding provides a selection between SNMPv2 and SNMPv3. SNMPv3 is default-selected but not enforced.

- Q: When should maintenance and retention tasks run?
- A: Only during user-defined off-hours. Default window is 10 PM to 2 AM AEST
  (timezone default Australia/Brisbane). If missed, wait until the next window.

- Q: What data is subject to size-cap retention?
- A: Time-series data and SNMP walks only; size cap default 5 GB.

## 15) Implementation Roadmap (Code-Reviewed)
Phases are ordered and should be executed sequentially. All work must conform to
the operating constraints in Section 1.1.

### Phase 0 - Spec & Feature Gates
Status: Complete (code reviewed).
Code review summary:
- `Config.ini` and `yaar/app_config.py` expose `SCRIPT_EXECUTION_ENABLED`.
- `yaar/__init__.py` injects `script_execution_enabled` into template context.
- `yaar/routes/main.py` passes the flag to Script Launcher.
- UI messaging for disabled execution exists.
- Centralized execution gate helper/decorator implemented in
  `yaar/access_control.py` (`require_execution_enabled`,
  `execution_enabled_required`) and applied to execution endpoints.
- Denied execution attempts are audited (`execution_blocked`,
  `execution_attempt_denied`) and covered by tests
  (`tests/test_access_control.py`, `tests/test_execution_audit.py`).

### Phase 1 - Poller Separation & Queue (SQLite-safe)
Status: Completed
Code review summary:
- Dedicated poller process exists (`poller.py`) and starts polling loops via
  `start_snmp_scraper(..., force=True)`.
- Web app (`run.py` + `yaar/__init__.py`) does not start poll threads.
- Queue tables/models exist (`poll_jobs`, `poll_job_runs`, `poller_state`).
- Job coalescing, reservation, dispatch, per-device/global concurrency controls
  implemented in `yaar/snmp_scraper.py`.
- UI queue state uses `get_polling_status()` from `yaar/snmp_scraper.py`.
Outstanding gaps:
- No additional code-review gaps identified as of February 25, 2026.

### Phase 2 - Maintenance Window + Retention + Size Cap
Status: Completed
Code review summary:
- Config and form support exists for:
  `MAINTENANCE_WINDOW_START`, `MAINTENANCE_WINDOW_END`,
  `MAINTENANCE_TIMEZONE`, `SNMP_DATA_MAX_GB`.
- Maintenance window evaluation and retention logic implemented in
  `yaar/snmp_scraper.py` (`_should_run_maintenance`, `_in_maintenance_window`,
  retention deletes, size cap enforcement).
- Behavior to defer missed windows is implemented via window checks before cleanup.
- Structured retention metrics/log summary is emitted per cleanup run (deleted
  rows by table/category).
- Boundary tests for timezone + overnight windows are implemented in
  `tests/test_maintenance_retention.py`.
- Explicit `outside_window` skip logs are emitted.
- Maintenance completion tracking now marks a window complete only after
  maintenance tasks succeed, allowing same-window retry after failed cleanup.

### Phase 3 - Security Baseline (MVP-critical)
Status: Partial (code reviewed).
Code review summary:
- Encrypted secret storage implemented via `yaar/security.py` + `SecretStore`.
- Device now references secret IDs (`snmp_secret_id`,
  `snmp_v3_auth_secret_id`, `snmp_v3_priv_secret_id`) in `yaar/models/device.py`.
- Audit events recorded for login/logout and script CRUD paths.
- SSH host-key enrollment/approval/reject lifecycle implemented in
  `yaar/routes/settings.py` + `yaar/ssh_host_keys.py`.
- Execution-attempt audit events implemented for blocked/unimplemented execution
  paths.
- Secret rotation workflow implemented in Settings, with stale-secret policy
  signals emitted during maintenance.
- Audit-event archival execution is implemented during maintenance
  (`yaar/snmp_scraper.py`) with JSONL export and retained-row deletion.
Outstanding gaps:
- Automated scheduled secret rotation actions are removed from MVP scope and
  deferred to post-MVP hardening. Manual rotation and stale-secret policy
  checks remain in MVP scope.

### Phase 4 - SNMPv3 + Onboarding Mode Selection
Status: Complete
Code review summary:
- Onboarding accepts `snmp_mode` (`snmpv2` / `snmpv3`) in `yaar/routes/devices.py`.
- SNMPv3 credentials are captured and stored through secure secret-backed fields.
- Poll path supports v2/v3 through `yaar/health_checks.py` and
  `yaar/snmp_client.py`.
- Existing SNMPv2 path remains supported.
- Onboarding workflow tests exist for v2/v3 preview+enroll plus invalid v3 auth/privacy
  combinations (`tests/test_snmp_onboarding_workflow.py`).
- Operator UX copy for required v3 fields is present in onboarding UI
  (`yaar/templates/device_modal.html`).

### Phase 5 - Data Model Cleanup
Status: Complete
Code review summary:
- `DevicePingSample` model/table exists (`yaar/models/ping_sample.py`) and is wired
  into `Device` relationships and model exports.
- Ping samples are persisted via `DevicePingSample`; SNMP samples remain in
  `DeviceSnmpSample` with SNMP-only payload and metadata.
- Manual SNMP walk route uses dedicated `walk` lock key in
  `yaar/routes/devices.py` (decoupled from normal SNMP poll lock).
- SNMP/MIB diagnostics are persisted in sample metadata and surfaced in SNMP Data
  UI diagnostics details (`yaar/templates/device_snmp_data.html`).
- Latency/dashboard/device-manager summaries and SNMP retention/size-cap/record
  cleanup now include `DevicePingSample`.
- Regression tests cover `DevicePingSample` paths, legacy ping metadata fallback,
  and SNMP diagnostics visibility (`tests/test_phase5_regressions.py`).

### Phase 6 - Sandboxed Automation (MVP-critical)
Status: Not started (code reviewed).
Code review evidence for incomplete state:
- No execution sandbox orchestrator exists.
- No command allow-list enforcement exists.
- No approval workflow exists.
- Script execution capability remains effectively disabled for MVP security posture.

### Phase 7 - PostgreSQL Migration Path (Documented, not executed)
Status: Not started (code reviewed).
Code review evidence for incomplete state:
- No Alembic migration structure detected.
- SQLite compatibility logic exists; PostgreSQL migration tooling/runbook is not yet implemented.

### Phase 8 - UI Refinement (Engineering focus)
Status: Not started (code reviewed).
Code review evidence for incomplete state:
- Known bugs in script/config/device UX remain unresolved.
- Current pages are functional but still require refinement for engineering-first workflows.

### Phase 9 - IP Address Management (IPv4 + VLSM)
Status: Partial (code reviewed).
Code review summary:
- Dedicated IPAM UI implemented in `yaar/templates/ipam_manager.html`, including
  network/collection browser modes, search/filter controls, address pagination,
  bulk release/clear actions, quick reserve, DHCP range helper, manual ping scan
  action, CSV export actions, and IP history modal workflow.
- IPAM address workflows support opt-in ping-only auto-enrollment to device
  inventory/poller and display enrollment state badges (`Enrolled` / `Pending
  Enrollment`) in the IPAM table.
- Device Manager onboarding workflow implemented with dedicated
  `Managed Devices` and `Waiting onboarding` tabs plus `Complete enrollment`
  action/form for IPAM-created devices.
- IPAM API routes implemented in `yaar/routes/ipam.py` for network, collection,
  address lifecycle, search, history, scans, CSV export, and IPAM-triggered
  auto-enrollment with duplicate suppression.
- IPAM data models implemented (`IpamNetwork`, `IpamAddress`,
  `IpamAddressHistory`, `IpamCollection`) with VLSM and collection relationships.
- Poller includes scheduled IPAM scan cycle via `run_ipam_scan_cycle()` in
  `yaar/snmp_scraper.py` with configurable scan/ping parameters.
Outstanding gaps:
- End-to-end tests for IPAM workflows are missing.
- End-to-end tests for IPAM auto-enrollment duplicate suppression and waiting-to-managed onboarding transitions are missing.
- Runtime validation evidence for scheduled IPAM scan behavior is not recorded in this spec.
- IPv6 is not supported in current IPAM scope (IPv4 only).

## 16) Implementation Verification Snapshot (2026-02-15)
This section records what is implemented in code vs what has been runtime-validated.

Operator update:
- Services were not running at review start.
- Operator confirmed startup will now proceed (web app, poller, Redis).

### 16.1 Redis / Socket.IO Queue Status
Code implementation: Implemented.
- `Config.ini` includes `[socketio] message_queue = redis://localhost:6379/0`.
- `yaar/app_config.py` loads `SOCKETIO_MESSAGE_QUEUE`.
- `yaar/__init__.py` initializes Socket.IO with `message_queue=...`.
- `requirements.txt` includes `redis`.
- `yaar/socketio_events.py` emits `device_update` and `dashboard_update`.

Static/runtime-lite verification completed in review shell:
- `create_app()` resolves `socketio.server.manager` to `RedisManager`.
- Queue URL is loaded from config as expected.

Runtime validation still pending:
- Redis TCP service availability and end-to-end publish/subscribe behavior must
  be verified after operator startup.

### 16.2 WebSocket UI Update Model Status
Implemented (event-driven trigger model).
- Device Manager listens for `device_update`.
- Device Detail listens for `device_update`.
- Interface Analytics listens for `device_update`.
- Dashboard listens for `dashboard_update`.

Clarification against Section 3.5:
- Current implementation is event-triggered but still performs HTTP fetch/reload
  after websocket events.
- This is acceptable under current spec guidance because fetches are event-driven
  and not interval-driven.

### 16.3 Post-Startup Validation Checklist (Required Before Marking Runtime Complete)
1. Start Redis service and verify host TCP listener on configured port.
2. Start web app (`run.py`) and confirm clean startup with no queue errors.
3. Start poller (`poller.py`) and confirm no app-context/runtime exceptions.
4. Trigger a manual ping/SNMP poll and verify:
   - poller logs task execution
   - websocket events emitted
   - UI updates in Device Manager, Device Detail, Device Interfaces, Dashboard.
5. Capture validation evidence in logs and update this section from "pending"
   to "validated".

### 16.4 Phase-by-Phase Runtime Readiness
- Phase 0: Code complete; runtime-safe default posture maintained (`SCRIPT_EXECUTION_ENABLED=false`).
- Phase 1: Code complete; runtime pending startup validation.
- Phase 2: Code complete; runtime pending startup validation.
- Phase 3: Partial; security baseline present, hardening workflow pending.
- Phase 4: Code complete; runtime pending startup validation.
- Phase 5: Code complete; runtime pending startup validation.
- Phase 6: Not started.
- Phase 7: Not started.
- Phase 8: Not started.
- Phase 9: Partial; UI/API implemented, runtime scan validation and test coverage pending.

## 17) Code Review Gate: Docstrings and Return Types
Scope: static analysis over repository Python sources (excluding generated MIB modules and cache/venv paths).

### 17.1 Aggregate Results
- Total Python functions reviewed: 407
- Functions missing docstrings: 362
- Functions missing explicit return type annotations: 138
- Files with 100% function-level compliance (docstring + return type): 0

Mandatory confirmation:
- Requirement "every function has a docstring and return type" is currently **not met**.

### 17.2 High-Impact Module Findings
- `yaar/routes/devices.py`: 71 functions, 71 missing docstrings, 24 missing return types.
- `yaar/snmp_scraper.py`: 46 functions, 46 missing docstrings, 0 missing return types.
- `yaar/routes/scripts.py`: 39 functions, 39 missing docstrings, 22 missing return types.
- `yaar/health_checks.py`: 32 functions, 27 missing docstrings, 0 missing return types.
- `yaar/__init__.py`: 16 functions, 16 missing docstrings, 11 missing return types.
- `yaar/routes/main.py`: 14 functions, 14 missing docstrings, 5 missing return types.
- `yaar/app_config.py`: 9 functions, 9 missing docstrings, 0 missing return types.
- `yaar/socketio_events.py`: 4 functions, 4 missing docstrings, 1 missing return type.

### 17.3 Phase Quality Verdict (Functional vs Documentation Quality)
- Phases marked functionally complete (1, 2, 4) are **not** documentation/type complete.
- No phase can be considered quality-complete until the docstring/type backlog is addressed.

## 18) Outstanding TODO Backlog (Verbose)
This backlog supersedes ad-hoc notes and is intended for human and AI execution.

### 18.1 Runtime Validation TODOs (Redis + WebSocket)
- TODO-RT-001: Start Redis and verify listener + connectivity.
  - Accept criteria:
    - Redis process listens on configured port.
    - Redis responds to `PING`.
- TODO-RT-002: Validate Flask app queue startup path.
  - Accept criteria:
    - No queue init exception during web startup.
    - Socket.IO manager reports Redis-backed mode.
- TODO-RT-003: Validate poller publish path.
  - Accept criteria:
    - Poller logs indicate successful job dispatch and event emit.
    - No broker publish errors.
- TODO-RT-004: Validate browser subscribe/update path.
  - Accept criteria:
    - Device Manager updates on `device_update`.
    - Device Detail updates on `device_update`.
    - Interface Analytics updates on `device_update`.
    - Dashboard updates on `dashboard_update`.
- TODO-RT-005: Add broker health signal.
  - Accept criteria:
    - Endpoint or startup health check exposes broker connectivity state.

### 18.2 Phase 0 TODOs
- TODO-P0-001 through TODO-P0-002: Completed in code as of February 28, 2026.

### 18.3 Phase 1 TODOs
- TODO-P1-001 through TODO-P1-003: Completed in code on February 25, 2026.

### 18.4 Phase 2 TODOs
- TODO-P2-001 through TODO-P2-003: Completed in code as of February 28, 2026.
- TODO-P2-004: Ensure maintenance window completion is marked only after successful
  maintenance execution so failed runs can retry inside the same window.
  - Status: Completed in code as of February 28, 2026.

### 18.5 Phase 3 TODOs
- TODO-P3-001 through TODO-P3-003: Completed in code as of February 28, 2026.
- TODO-P3-004: Implement secret rotation workflow (manual + scheduled policy).
  - Status: Removed from MVP scope as of February 28, 2026. Manual rotation and
    scheduled stale-secret policy checks are implemented; automated scheduled
    rotation actions are deferred to post-MVP hardening.

### 18.6 Phase 4 TODOs
- TODO-P4-001 through TODO-P4-003: Completed in code as of February 28, 2026.

### 18.7 Phase 5 TODOs
- TODO-P5-001 through TODO-P5-004: Completed in code on February 25, 2026.
- TODO-P5-005: Add regression tests for `DevicePingSample` persistence/read paths,
  legacy ping metadata fallback reads, and SNMP diagnostics visibility in the
  SNMP Data UI.
  - Status: Completed in code as of February 28, 2026.

### 18.8 Phase 6 TODOs
- TODO-P6-001: Build containerized script execution sandbox.
- TODO-P6-002: Add vendor command allow-lists + policy enforcement.
- TODO-P6-003: Add execution approval workflow.
- TODO-P6-004: Add execution history with secret redaction.
- TODO-P6-005: Define and enforce criteria before enabling execution in production.

### 18.9 Phase 7 TODOs
- TODO-P7-001: Add Alembic baseline + migration workflow.
- TODO-P7-002: Publish SQLite-to-PostgreSQL cutover runbook.
- TODO-P7-003: Add DB-compat tests for UTC timestamps and JSON handling.
- TODO-P7-004: Add config switch/run profile documentation for backend selection.

### 18.10 Phase 8 TODOs
- TODO-P8-001: Resolve known UI bugs in BUG LIST.
- TODO-P8-002: Improve device edit UX for speed and reduced operator error.
- TODO-P8-003: Improve script/config workspace ergonomics and accessibility.

### 18.11 Phase 9 TODOs
- TODO-P9-001: Add end-to-end tests for IPAM network/collection/address workflows.
- TODO-P9-002: Add runtime validation and metrics capture for manual and scheduled IPAM scans.
- TODO-P9-003: Add performance guardrails for large subnets (scan throttling and UI paging behavior).
- TODO-P9-004: Define IPv6 roadmap and compatibility strategy for IPAM data/API.
- TODO-P9-005: Add end-to-end tests for IPAM auto-enrollment, duplicate suppression, and waiting-onboarding completion transitions.

### 18.12 Code Quality TODOs (Docstrings + Return Types)
- TODO-DQ-001: Add coding standard requiring docstrings + return types on all new/modified functions.
- TODO-DQ-002: Prioritize backfill by impact:
  - `yaar/routes/devices.py`
  - `yaar/snmp_scraper.py`
  - `yaar/routes/scripts.py`
  - `yaar/health_checks.py`
  - `yaar/__init__.py`
  - `yaar/routes/main.py`
  - `yaar/app_config.py`
  - `yaar/socketio_events.py`
- TODO-DQ-003: Add CI quality gate to fail changes that violate docstring/typing policy.
- TODO-DQ-004: Re-run static audit after each phase and publish deltas in this spec.

### 18.13 Documentation Traceability TODO
- TODO-DOC-001: Keep this roadmap synchronized with implementation reality after each merge.
- TODO-DOC-002: Record runtime validation evidence (log excerpts, checklist outcome).


# BUG LIST:
- The SNMP Data field does not show all scraped SNMP data (interfaces, CDP neighbors, routing, and related troubleshooting context).
- SNMP errors (for example unresolved MIB symbol errors) are visible in debug logs but not surfaced in SNMP Data error views.
- Some ping windows are missing samples (may correlate with host CPU/RAM pressure).
- Edit device screen cancel button is not working.
- Edit device screen interface requires redesign for speed, clarity, and lower operator error rate.
