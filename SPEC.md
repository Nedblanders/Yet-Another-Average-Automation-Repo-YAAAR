# Yet Another Automation Repository (YAAR) Project Specification

## 1) Overview
YAAR is a Flask-based network device inventory and monitoring system. It polls
devices with ICMP ping and SNMP (v2c/v3), stores time-series and inventory metadata,
and exposes a web UI for device management, SNMP walk browsing, site hierarchy,
interface analytics (throughput, utilisation, errors, availability), IPv4 IP
address management (VLSM subnetting, reservations, scans), and administration.

The goal of YAAR is to provide helpful tools that are commonly used by network engineers
and to provide an intuitive, user-friendly introduction to some automation functionality.
The codebase is intended to evolve into a production-capable platform, including
multi-poller deployments and a PostgreSQL-backed control plane.

This tool automates site and device management workflows, polling, and inventory updates.
Script execution workflows are implemented with a Docker-backed Cisco sandbox worker, dry-run
validation, audit/history capture, and host-key controls. Host-side SSH execution is not part
of the app runtime. Network configuration backup automation is still in development.
Eventually this tool will incorporate AI sentiment analysis for script execution for
intent validation, as well as display automatically generated network maps.

### 1.1 Operating Constraints (Confirmed)
- Deployment: Web app and poller may run on the same host for development, or on separate hosts for production and OT/IT split deployments.
- Scale: 10-20 devices in 3 months, up to 500 devices in 12 months.
- Database: SQLite is acceptable for local development; PostgreSQL is the production target backend.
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
- Enable modular, reusable polling with scheduler/worker separation and support for remote poller nodes.
- Maintain SNMPv2c/v3 support and provide a path to PostgreSQL-based deployments.
### 2.2) Configuration Management
- Capture device changes over time (hostname, status, interface state, etc.).
- Support configurable SNMP walk collection with retention controls.
- Enable configuration management for network devices
- Enable configuration diff checking between running and startup configurations.
- Enable automated configuration backup
- Enable a path to Syslog capture for real-time error tracking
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
- Support IPAM auto-enrollment into poller groups for remote or segmented deployments.

## 3) Architecture
### 3.1 Components
- Web server: Flask app handling UI, admin auth, and CRUD operations.
- Poller service: One or more separate poller processes for scheduling and execution.
- Job queue: Database-backed poll job tables for deterministic scheduling and auditability.
- Database: SQLAlchemy ORM with SQLite for development and PostgreSQL for production.
- MIB tooling: Optional MIB compilation and name resolution using pysmi/pysnmp. (External to the main program)
- Automation runner: Docker-backed sandboxed execution for scripts (Cisco SSH worker implemented
  inside the container); host-side SSH execution is removed from the web app runtime.

### 3.2 Poller Architecture
- Poller behavior, leases, node registration, and remote group selection are defined in [POLLER_SPEC.md](POLLER_SPEC.md).
- Scheduling and worker execution are split so the scheduler can be isolated from the device-facing execution plane.
- Per-device queueing with coalescing is required: if a device already has a pending job for a task type, update the scheduled time rather than duplicating work.
- Ping, SNMP telemetry, and inventory may be separate cycles with different cadences.

### 3.3 Database Migration Path (Required)
- Use migrations even while running on SQLite.
- Keep schema and types compatible with PostgreSQL (timestamps in UTC, JSON-friendly fields).
- Document migration steps: export, import, verify, cutover, rollback.
- Use `SQLALCHEMY_DATABASE_URI` as the backend selection switch.

### 3.5 Real-time UI Updates (WebSocket)
- All UI refreshes must be event-driven via WebSocket (no periodic polling loops).
- Socket.IO message queue is required for multi-process real-time updates (poller + web app).
- Dashboard/Device UI updates are triggered by `device_update` / `dashboard_update` events.
- HTTP fetches may be used only as on-demand refreshes triggered by WebSocket events
  (no fixed-interval GET polling). This ensures consistent UX without constant HTTP traffic.

## 4) Data Model (Summary)
### 4.1 Core Entities
- Device: Addressing, SNMP settings, status, metadata, enrollment provenance/state (`enrollment_source`, `enrollment_completed`), and cached poll health (`last_ping_result_at`, `last_ping_success`, `last_ping_latency_ms`, `consecutive_ping_failures`, `last_inventory_success_at`). A device represents a piece of networking or user equipment.
- Site / SiteElement: Hierarchical site structure (building/room/rack/unit).
- User: Auth and admin.
- Group / Script: Script grouping and metadata (execution flow planned).

### 4.2 Telemetry & Inventory
- DeviceSnmpSample: SNMP samples with metadata.
- DevicePingSample: Ping samples.
- DeviceSnmpWalk: Walk results with optional MIB name resolution. (Used to identify fields that can be monitored and as part of scanning interfaces/cdp neighbours etc.)
- DeviceMonitoredOid: Per-device monitored OIDs. (Users add specific monitored OIDs to a watch list to keep track of their values.)
- DeviceInterface / Address / Neighbor: Interface and neighbor inventory.
- DeviceInterfaceSample: Time-series interface telemetry (throughput/utilisation/errors/discards/status).
- DeviceRoute: Routing table inventory.
- DeviceChange: Audit trail for changes detected by SNMP/manual edits.
- IpamNetwork / IpamAddress / IpamAddressHistory / IpamCollection: IPv4 network hierarchy, address state (including `auto_enroll_ping` opt-in), audit history, and logical operator collections.

### 4.3 Operations & Security
- PollJob / PollJobRun: Scheduled poll jobs and execution records.
- AuditEvent: Immutable audit records for logins, script changes, and execution attempts.
- SecretStore: Local encrypted secrets (SNMPv2 community, SNMPv3 keys, automation secrets).

## 5) Polling Behavior
### 5.1 Ping Polling
- Runs on `PING_POLL_INTERVAL_SECONDS` via the poller service job queue.
- Pings every managed device to support reachability and latency analysis (including SNMP devices).
- Stores raw ping results in `DevicePingSample` for history and updates cached per-device ping state on the `Device` row for fast health/UI reads.
- Used on the Device page to show latency over time.
- Device availability uses cached ping state:
  - Successful recent ping => reachable/online.
  - 1 or 2 consecutive recent ping failures => degraded/warning, not offline.
  - `PING_FAILURES_OFFLINE_THRESHOLD` consecutive recent ping failures => offline.
- IPAM auto-enrolled devices default to ping-only monitoring until onboarding is completed.
- Maintenance devices are still polled, but polling does not overwrite the `Maintenance` status.

### 5.2 SNMP Polling
- Runs on `SNMP_SCRAPE_INTERVAL` via the poller service job queue.
- Polls devices using SNMPv2 or SNMPv3 based on onboarding selection.
- SNMPv3 is the default selection for new devices but not enforced.
- Collects standard OIDs + device-defined monitored OIDs.
- Updates device metadata on each SNMP telemetry cycle.
- Telemetry must remain lightweight and must not depend on a full inventory walk completing.
- Stores SNMP data in `DeviceSnmpSample`.
- SNMP success with a recent ping failure condition degrades to `Warning`, not `Offline`, because the device is still proven alive by telemetry.
- SNMP failure with recent ping success degrades to `Warning`.
- Decodes SNMP values to display-friendly formats (MIB enums, IPs, CDP capabilities,
  etc.) and falls back to raw values when a translation is not available (no backfill).
- If no data is received for the most recent pings, data is shown as stale on the devices page.
- Devices can be quick-added using SNMP to autofill their details where applicable.

### 5.3 Inventory Polling
- Runs on `SNMP_INVENTORY_INTERVAL_SECONDS` via the poller service job queue.
- Refreshes interfaces, addresses, neighbors (CDP/LLDP where supported), and routes.
- Persists per-poll interface telemetry samples for history charts.
- Inventory should be slower cadence than telemetry and must not block telemetry freshness.
- Interface freshness is based on the last successful inventory refresh, not the lightweight telemetry cadence.
- Failed inventory does not erase last-known-good interface or route state.

### 5.4 SNMP Walk Polling
- On-demand only (no scheduled walks).
- Used for exploration of a new device type without in-built support to manually add OIDs to track.
- Walks are initiated manually by users to discover additional OIDs.
- Stores results in `DeviceSnmpWalk` with optional MIB name resolution and display
  values for decoded output.
- Where supported by the target/protocol version, inventory and manual walks should use SNMP GETBULK rather than GETNEXT.
- Walks are currently on-demand only and protected by lock coordination; scheduled walk execution is disabled in the poller runtime.
- Scheduled walk execution is disabled in the poller runtime.

### 5.5 Retention
- SNMP samples retained for `SNMP_DATA_RETENTION_DAYS`.
- Interface samples retained for `SNMP_DATA_RETENTION_DAYS`.
- Walks retained for `SNMP_WALK_RETENTION_DAYS`.
- Size cap: Default 5 GB (configurable) applies to time-series + walks only.
- Retention and size-cap cleanup run nightly within the user-defined maintenance window.
- If a maintenance window is missed, cleanup waits until the next window.

## 6) Configuration
Key SNMP/poller/IPAM settings (Config.ini):
- `SNMP_SCRAPE_INTERVAL` - The frequency that an SNMP poll is executed
- `SNMP_INVENTORY_INTERVAL_SECONDS` - The frequency that inventory walks are executed
- `PING_POLL_INTERVAL_SECONDS` - The frequency a ping is executed (min 2 seconds)
- `PING_FAILURES_OFFLINE_THRESHOLD` - Consecutive ping failures required before a device is considered offline
- `SNMP_WALK_SCHEDULER_INTERVAL_SECONDS` - Legacy/deprecated; scheduled walks are disabled and walks are on-demand
- `SNMP_TIMEOUT_SECONDS`, `SNMP_RETRIES`
- `SNMP_WALK_*` (roots, interval, retention, max OIDs)
- `POLL_MAX_WORKERS` (bounded worker pool size)
- `DB_WRITE_RETRY_*` (serialization and retry behavior)
- `POLL_GLOBAL_MAX_CONCURRENCY`, `POLL_PER_DEVICE_MAX_CONCURRENCY`
- `POLLER_ROLE`, `POLLER_NODE_ID`, `POLLER_NODE_NAME`
- `POLLER_GROUP`, `POLLER_GROUPS`
- `POLL_JOB_LEASE_SECONDS`, `SCHEDULER_LEASE_SECONDS`, `POLLER_HEARTBEAT_SECONDS`, `POLLER_STALE_RECOVERY_INTERVAL_SECONDS`
- `IPAM_SCAN_INTERVAL_SECONDS` (scheduled network ping scan cadence)
- `IPAM_PING_TIMEOUT_SECONDS`, `IPAM_SCAN_MAX_WORKERS`
- `IPAM_PING_ATTEMPTS`, `IPAM_PING_SUCCESS_THRESHOLD`, `IPAM_PING_RETRY_DELAY_SECONDS`
- `SNMP_DATA_MAX_GB` (size cap for time-series + walks; default 5 GB)
- `MAINTENANCE_WINDOW_START`, `MAINTENANCE_WINDOW_END`, `MAINTENANCE_TIMEZONE`
- `SNMP_DEFAULT_MODE` (default selection for onboarding, e.g., snmpv3)
- `SCRIPT_EXECUTION_ENABLED` (feature gate)
- `SCRIPT_SANDBOX_RUNTIME`, `SCRIPT_SANDBOX_DRY_RUN` (execution runtime and mode;
  the launcher runs only inside the Docker-backed sandbox and no longer supports host-side SSH execution)
- `SCRIPT_SANDBOX_REQUIRE_HOST_KEY_APPROVAL` (strict approved-key enforcement vs TOFU)
- `SCRIPT_SANDBOX_IMAGE`, `SCRIPT_SANDBOX_NETWORK_MODE`, `SCRIPT_SANDBOX_TIMEOUT_SECONDS`,
  `SCRIPT_SANDBOX_PIDS_LIMIT`, `SCRIPT_SANDBOX_MEMORY_LIMIT_MB`, `SCRIPT_SANDBOX_CPU_LIMIT`
  (container hardening profile settings used by the Docker sandbox runtime)
- `SQLALCHEMY_DATABASE_URI` (backend selector; SQLite for dev, PostgreSQL for production)
- Settings UI requirement: all runtime-affecting SNMP/poller controls above must be editable from Settings and must enqueue a poller config reload command after save.

### 6.1 Poller Health UI
- Poller health notifications should show an error only when poller heartbeats indicate the runtime is actually offline.
- Idle periods between polling cycles are normal and must not be treated as a poller failure.

## 7) Security & Auth
- Initial admin setup required before use. (setup wizard creates admin account)
- Login required for all UI routes.
- CSRF protection enabled.
- Secrets stored in a local encrypted store (master key required; no fallback to SECRET_KEY).
- SNMP community strings and SNMPv3 keys are encrypted at rest.
- SSH host key verification is enforced by default for automation.
  Optional first-connection TOFU auto-learning is available when
  `SCRIPT_SANDBOX_REQUIRE_HOST_KEY_APPROVAL = false`.
- Audit logging required for login, configuration changes, and automation attempts.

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
- Script execution is gated by `SCRIPT_EXECUTION_ENABLED` (defaults to disabled in app config).
- BUG: Comment pop up window is cut off by side of table and the side of the screen - need to move it to the left of the comment as the comment icon is justified right.
- Review and approval tooling is implemented for both script documents and execution requests.

### 8.2) Script Workspace
- Dedicated editing page for creating and updating scripts.
- Two editing modes: line editor (add above/below, move up/down, soft delete) and bulk editor.
- Deleted lines remain visible until save; new lines are highlighted in the line editor.
- Dynamic values use `{{variable}}` placeholders with metadata (name, description, sample value) stored alongside script metadata.
- Preview replaces placeholders with sample values to show staged output.
- Compare configuration renders side-by-side, word-level diffs against any saved version with line matching.

### 8.3) Execution Workflow
- Script launcher supports manual multi-device execution for devices with
  `script_execution_enabled = true`.
- Script selection is restricted to Cisco-destined scripts that are enabled and approved.
- Script launcher shows command preview prior to execution.
- Execution runs inside a Docker-backed sandbox container.
  - The current sandbox worker is Cisco SSH execution running inside the container.
  - Host-side SSH execution has been removed from the app runtime.
- Runtime status and execution mode are shown in launcher; admin users can toggle dry-run/production mode.
- SSH credentials can be supplied per run (shared across selected targets) and optionally
  persisted to selected devices (encrypted at rest).
- Dry-run performs SSH auth/connect validation per endpoint from inside the sandbox and reports failures per target.
- Execution currently does not enforce a Cisco-focused command allow/block policy.
  - This policy was intentionally relaxed because the previous block list was too restrictive for meaningful automation tasks and may need revision in a future version if required.
- Host key behavior:
  - Default: approved SSH host key required.
  - Optional: when `SCRIPT_SANDBOX_REQUIRE_HOST_KEY_APPROVAL = false`, first-connection
    host keys are auto-learned and auto-approved (audited) inside the sandbox runtime.
- Execution output is streamed to launcher clients, and final results are persisted in execution history.
- All executions are audited (who, what, where, when, result).
- Test-only sandbox execution paths (for example, ping/probe sandbox checks) are removed;
  script execution is only available through `/api/script_launcher/execute`.
- Current limitations:
  - Scheduled execution is not implemented.
  - Group/site target selection in launcher is not implemented.
  - Only the Cisco sandbox worker is supported.

## 9) Configuration Management
### 9.1) Configuration Manager
- Configuration Manager mirrors Script Manager for saved configuration templates.
- Configurations can be marked as full or partial templates; inventory supports filtering and name search.
- Configuration Workspace captures vendor, applicability, target model, and configuration type metadata.
- Partial templates can be inserted into full configurations; dynamic values, comments, and diffs carry over.
- Configuration exports download as `{config_name}-{version}.txt`.
- Supports dynamic values for variable substitution using Jinja2-like format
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
- IPAM-to-device auto-enrollment is opt-in per address via `auto_enroll_ping` (quick reserve and per-address edit/create); when selected, eligible rows (`in_use`, non-DHCP) are auto-added to the poller inventory as ping-only devices and can later be promoted into SNMP or inventory-managed groups.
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
- Completing onboarding sets `enrollment_completed = true`, keeps source provenance as IPAM, synchronizes IPAM assignment metadata, assigns the device to the selected poller group, and queues an immediate monitoring job.
- For SNMP-selected onboarding completion, the first SNMP job should prioritize telemetry and trigger inventory refresh according to the poller policy for immediate learn-in.
- Legacy URL filter compatibility is retained: `view=ipam` maps to the waiting-onboarding tab.

### 10) AI Sentiment Analysis (Future)
- For configurations and scripts
- Assistant validates script intent vs device manuals.
- The description of the scripts function and its target device model and manufacturer are included in the prompt.
- We need to implement a parser to check for secrets before sending to AI. Or make it send example values.
- Shows a disclaimer about sensitive information such as plaintext secrets.

## 11) Backups & Config Management (Planned)
- Current implemented backup scope: manual SQLite database backup from Settings.
- Automated pull of running/startup configs per device.
- Error reporting for failed backups.
- Diff view for configuration changes and changes that are not written (Different startup and running config)
- Generate scripts from configuration deltas.
- Generate templates from existing configurations

## 12) History & Audit
- Execution history for scripts is implemented (what ran, where, when, and by whom).
- History output view renders per-device command/stdout sections and stderr.
- History supports output archiving: clears stored stdout/stderr/summary and marks run status as `archived`,
  while preserving execution metadata, script references, and target details.
- Visual audit trail for device changes already tracked via DeviceChange.

### 12.1) Script/Config Audit and Review
- End-to-end generate, peer review and validation of scripts and configuration
- This should be optional and to user discretion
- Users should be able to request review of a config from a peer or manager
- There should be no extra role for that at this stage - the user should be able to simply select another user
- Where no other user exists this functionality should not be allowed

## 13) Protocol Roadmap
- SNMPv2c: implemented and supported.
- SNMPv3: implemented and supported; default-selected during onboarding, not enforced.
- NETCONF support: planned.
- RESTCONF support: planned.
- YANG model support: planned.

## 14) Implementation Roadmap
Phases are ordered and should be executed sequentially. All work must conform to
the operating constraints in Section 1.1.

### Phase 0 - Spec & Feature Gates
Status: Complete

### Phase 1 - Poller Separation, Lease Queue, and Multi-Node Support
Status: In progress
Poller details and acceptance criteria live in [POLLER_SPEC.md](POLLER_SPEC.md).

### Phase 2 - Maintenance Window + Retention + Size Cap
Status: Complete

### Phase 3 - Security Baseline (MVP-critical)
Status: Complete

### Phase 4 - SNMPv3 + Onboarding Mode Selection
Status: Complete

### Phase 5 - Data Model Cleanup
Status: Complete

### Phase 6 - Sandboxed Automation (MVP-critical)
Status: Complete
Code review evidence:
- Docker-backed execution sandbox orchestrator exists (`yaar/execution_sandbox.py`) and
  `/api/script_launcher/execute` runs Cisco sandbox worker execution + dry-run credential validation.
- Launcher/runtime integration is implemented: runtime health/mode APIs, WebSocket status/output streaming,
  and command preview in the UI.
- Cisco-only targeting checks, encrypted SSH credential persistence, and host-key controls are implemented.
- Command-policy enforcement is present but intentionally relaxed because the previous allow/block set was too restrictive
  for meaningful automation tasks.
- Host-key controls are implemented with config-driven behavior:
  default strict approved-key enforcement, plus optional TOFU auto-learn/auto-approve mode.
- Execution history is implemented with per-device output rendering and archive workflow.
- Production runs for non-admin users require an execution approval request and admin decision before execution proceeds.
- Persisted execution output redacts sensitive command content and archives older history output using policy-driven retention.
- Production mode is blocked until the host-key, execution-approval, and output-retention safeguards are enabled.
- Test-only sandbox APIs are removed; execution flows through script launcher execution routes only.
- Script execution remains disabled by default (`SCRIPT_EXECUTION_ENABLED = false`) and sandbox defaults to dry-run.

### Phase 7 - PostgreSQL Migration Path
Status: In progress
Code review evidence for incomplete state:
- PostgreSQL is the production target and SQLite is kept for development/single-node testing.
- Migration tooling and cutover runbook need to be kept in sync with schema changes.

### Phase 8 - UI Refinement (Engineering focus)
Status: Not started
Code review evidence for incomplete state:
- Known bugs in script/config/device UX remain unresolved.
- Current pages are functional but still require refinement for engineering-first workflows.

### Phase 9 - IP Address Management (IPv4 + VLSM)
Status: Complete
- IPv6 is not supported in current IPAM scope (IPv4 only).

### 14.1 Phase 6 TODOs
- TODO-P6-001: Complete.
- TODO-P6-002: Deferred. The current command policy is intentionally relaxed; revisit if operational needs change.
- TODO-P6-003: Complete.
- TODO-P6-004: Complete.
- TODO-P6-005: Complete.

### 14.2 Phase 7 TODOs
- TODO-P7-001: Add Alembic baseline + migration workflow.
- TODO-P7-002: Publish SQLite-to-PostgreSQL cutover runbook.
- TODO-P7-003: Add DB-compat tests for UTC timestamps and JSON handling.
- TODO-P7-004: Add config switch/run profile documentation for backend selection.

### 14.3 Phase 8 TODOs
- TODO-P8-001: Resolve known UI bugs listed in Sections 8 and 9.
- TODO-P8-002: Improve device edit UX for speed and reduced operator error.
- TODO-P8-003: Improve script/config workspace ergonomics and accessibility.

### 14.4 Phase 9 TODOs
- TODO-P9-001: Add end-to-end tests for IPAM network/collection/address workflows.
- TODO-P9-002: Add runtime validation and metrics capture for manual and scheduled IPAM scans.
- TODO-P9-003: Add performance guardrails for large subnets (scan throttling and UI paging behavior).
- TODO-P9-004: Define IPv6 roadmap and compatibility strategy for IPAM data/API.
- TODO-P9-005: Add end-to-end tests for IPAM auto-enrollment, duplicate suppression, and waiting-onboarding completion transitions.

### 14.5 Code Quality TODOs (Docstrings + Return Types)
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

### 14.6 Documentation Traceability TODO
- TODO-DOC-001: Keep this roadmap synchronized with implementation reality after each merge.
- TODO-DOC-002: Record runtime validation evidence (log excerpts, checklist outcome).
