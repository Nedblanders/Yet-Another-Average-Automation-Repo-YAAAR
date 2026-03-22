(() => {
  const config = window.YAAR_BACKUP_CONFIG || {};
  const runtimeState =
    config.runtimeState && typeof config.runtimeState === "object" ? { ...config.runtimeState } : {};
  const statusEndpoint = String(config.statusEndpoint || "");

  const elements = {
    alert: document.getElementById("backupExecutionAlert"),
    executionModal: document.getElementById("backupExecutionStatusModal"),
    refreshRuntimeBtn: document.getElementById("backupRefreshRuntimeBtn"),
    runtimeStatusBadge: document.getElementById("backupRuntimeStatusBadge"),
    runtimeStatusMessage: document.getElementById("backupRuntimeStatusMessage"),
    runtimeUpdatedAt: document.getElementById("backupRuntimeUpdatedAt"),
    executionStateText: document.getElementById("backupExecutionStateText"),
    executionStateDetail: document.getElementById("backupExecutionStateDetail"),
    executionProgressBar: document.getElementById("backupExecutionProgressBar"),
    selectedDeviceChip: document.getElementById("backupSelectedDeviceChip"),
    scopeChip: document.getElementById("backupScopeChip"),
    progressTableSummary: document.getElementById("backupProgressTableSummary"),
    progressTableBody: document.getElementById("backupProgressTableBody"),
    searchInput: document.getElementById("backupDeviceSearchInput"),
    siteFilterSelect: document.getElementById("backupDeviceSiteFilter"),
    profileFilterSelect: document.getElementById("backupDeviceProfileFilter"),
    statusFilterSelect: document.getElementById("backupDeviceStatusFilter"),
    ipFilterInput: document.getElementById("backupDeviceIpFilter"),
    pageSizeSelect: document.getElementById("backupDevicePageSize"),
    clearFiltersButton: document.getElementById("backupDeviceClearFilters"),
    summaryTarget: document.getElementById("backupDeviceTableSummary"),
    pageInfoTarget: document.getElementById("backupDeviceTablePageInfo"),
    paginationTarget: document.getElementById("backupDeviceTablePagination"),
    noResultsRow: document.getElementById("backupDeviceTableNoResults"),
    viewTabButtons: Array.from(document.querySelectorAll("[data-backup-view]")),
    form: document.getElementById("backupRunForm"),
    scopeSelect: document.getElementById("backupRunScope"),
    runSubmitButton: document.getElementById("backupRunSubmit"),
  };

  if (!elements.form) {
    return;
  }

  const tableRows = Array.from(document.querySelectorAll("[data-backup-device-row]"));
  const deviceMap = new Map();
  tableRows.forEach((row) => {
    const checkbox = row.querySelector("[data-backup-device-checkbox]");
    const deviceId = Number.parseInt(
      String(row.getAttribute("data-device-id") || checkbox?.value || ""),
      10,
    );
    if (!Number.isFinite(deviceId)) {
      return;
    }
    deviceMap.set(deviceId, {
      id: deviceId,
      row,
      checkbox,
      hostname:
        String(row.getAttribute("data-hostname") || "").trim() || `Device ${deviceId}`,
      ipAddress: String(row.getAttribute("data-ip") || "").trim() || "-",
      siteLabel: String(row.getAttribute("data-site-label") || "").trim() || "Unassigned",
      profileLabel: String(row.getAttribute("data-profile-label") || "").trim() || "Unsupported",
      statusLabel: String(row.getAttribute("data-status-label") || "").trim() || "Unknown",
      readiness: String(row.getAttribute("data-readiness") || "").trim().toLowerCase() || "blocked",
    });
  });

  const state = {
    filteredRows: [...tableRows],
    currentPage: 1,
    activeView: "ready",
    currentExecutionId:
      String(runtimeState.execution_id || "").trim() || null,
    trackedDeviceIds: [],
    launchSelectionIds: new Set(),
    executionStatuses: new Map(),
    executionOutputByDevice: new Map(),
    expandedProgressRows: new Set(),
    isExecuting: false,
    awaitingLaunch: false,
    defaultSubmitLabel:
      String(elements.runSubmitButton?.textContent || "Run config backup").trim()
      || "Run config backup",
  };

  const maxPageButtons = 5;

  const escapeHtml = (value) =>
    String(value ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");

  const appendLine = (existing, line) => {
    const current = String(existing || "");
    const next = String(line || "");
    if (!next) {
      return current;
    }
    return current ? `${current}\n${next}` : next;
  };

  const formatTimestamp = (value) => {
    const text = String(value || "").trim();
    if (!text) {
      return "-";
    }
    const parsed = new Date(text);
    if (Number.isNaN(parsed.getTime())) {
      return text;
    }
    return parsed.toLocaleString();
  };

  const showAlert = (message, type = "danger") => {
    if (!elements.alert) {
      return;
    }
    elements.alert.className = `alert alert-${type} mb-4`;
    elements.alert.textContent = String(message || "");
  };

  const clearAlert = () => {
    if (!elements.alert) {
      return;
    }
    elements.alert.className = "d-none mb-4";
    elements.alert.textContent = "";
  };

  const getExecutionModal = () => {
    if (!elements.executionModal || !window.bootstrap || !bootstrap.Modal) {
      return null;
    }
    return bootstrap.Modal.getOrCreateInstance(elements.executionModal);
  };

  const openExecutionModal = () => {
    const modal = getExecutionModal();
    if (!modal) {
      return;
    }
    modal.show();
  };

  const getRuntimeConnectionState = (payload) => {
    if (typeof payload?.runtime_connected === "boolean") {
      return payload.runtime_connected;
    }
    if (typeof payload?.sandbox_connected === "boolean") {
      return payload.sandbox_connected;
    }
    return null;
  };

  const getRuntimeStatusMessage = (payload) =>
    String(payload?.runtime_message || payload?.sandbox_message || "Not checked.");

  const getRuntimeLabel = (payload) =>
    String(payload?.runtime_name || payload?.sandbox_runtime || "sandbox").trim() || "sandbox";

  const normalizeExecutionState = (value) => {
    const normalized = String(value || "").trim().toLowerCase();
    if (["running", "completed", "failed"].includes(normalized)) {
      return normalized;
    }
    return "idle";
  };

  const getProgressStatusMeta = (status) => {
    const normalized = String(status || "").trim().toLowerCase();
    if (normalized === "queued") {
      return { className: "badge text-bg-secondary", label: "Queued" };
    }
    if (normalized === "running") {
      return { className: "badge text-bg-primary", label: "Running" };
    }
    if (normalized === "completed") {
      return { className: "badge text-bg-success", label: "Completed" };
    }
    if (normalized === "failed") {
      return { className: "badge text-bg-danger", label: "Failed" };
    }
    return { className: "badge text-bg-light text-dark", label: "Pending" };
  };

  const getPageSize = () => {
    const parsed = Number.parseInt(String(elements.pageSizeSelect?.value || "10"), 10);
    return Number.isFinite(parsed) && parsed > 0 ? parsed : 10;
  };

  const collectUniqueOptions = (valueAttribute, labelAttribute) => {
    const seen = new Map();
    tableRows.forEach((row) => {
      const value = String(row.getAttribute(valueAttribute) || "").trim().toLowerCase();
      const label = String(row.getAttribute(labelAttribute) || "").trim();
      if (!value || !label || seen.has(value)) {
        return;
      }
      seen.set(value, label);
    });
    return Array.from(seen.entries()).sort((left, right) =>
      left[1].localeCompare(right[1], undefined, { sensitivity: "base" }),
    );
  };

  const appendOptions = (select, options) => {
    if (!select) {
      return;
    }
    options.forEach(([value, label]) => {
      const option = document.createElement("option");
      option.value = value;
      option.textContent = label;
      select.appendChild(option);
    });
  };

  const createPageButton = (label, page, disabled = false, active = false) => {
    const item = document.createElement("li");
    item.className = `page-item${disabled ? " disabled" : ""}${active ? " active" : ""}`;
    const button = document.createElement("button");
    button.type = "button";
    button.className = "page-link";
    button.textContent = label;
    button.disabled = disabled;
    button.addEventListener("click", () => {
      if (disabled || page === state.currentPage) {
        return;
      }
      state.currentPage = page;
      renderTable();
    });
    item.appendChild(button);
    return item;
  };

  const renderPagination = (totalPages) => {
    if (!elements.paginationTarget) {
      return;
    }
    elements.paginationTarget.innerHTML = "";
    if (totalPages <= 1) {
      return;
    }
    elements.paginationTarget.appendChild(
      createPageButton("Previous", Math.max(1, state.currentPage - 1), state.currentPage === 1),
    );
    let startPage = Math.max(1, state.currentPage - Math.floor(maxPageButtons / 2));
    let endPage = Math.min(totalPages, startPage + maxPageButtons - 1);
    startPage = Math.max(1, endPage - maxPageButtons + 1);
    for (let page = startPage; page <= endPage; page += 1) {
      elements.paginationTarget.appendChild(
        createPageButton(String(page), page, false, page === state.currentPage),
      );
    }
    elements.paginationTarget.appendChild(
      createPageButton("Next", Math.min(totalPages, state.currentPage + 1), state.currentPage === totalPages),
    );
  };

  const getSelectedDeviceIds = () =>
    Array.from(deviceMap.values())
      .filter((device) => Boolean(device.checkbox) && Boolean(device.checkbox?.checked) && !device.checkbox?.disabled)
      .map((device) => Number(device.id));

  const hasTrackedExecution = () =>
    state.trackedDeviceIds.length > 0
    && (state.awaitingLaunch || state.isExecuting || Boolean(state.currentExecutionId));

  const getDisplayDeviceIds = () =>
    (hasTrackedExecution() ? [...state.trackedDeviceIds] : getSelectedDeviceIds()).filter(
      (deviceId, index, items) =>
        items.indexOf(deviceId) === index && deviceMap.has(Number(deviceId)),
    );

  const getTrackedDevices = () =>
    getDisplayDeviceIds()
      .map((deviceId) => deviceMap.get(Number(deviceId)))
      .filter(Boolean)
      .sort((left, right) =>
        String(left.hostname || "").localeCompare(String(right.hostname || ""), undefined, { sensitivity: "base" }),
      );

  const updateScopeChip = () => {
    if (!elements.scopeChip || !elements.scopeSelect) {
      return;
    }
    const selectedOption = elements.scopeSelect.selectedOptions?.[0];
    const label = String(
      selectedOption?.textContent
      || elements.scopeSelect.value
      || "Preferred source per vendor",
    ).trim();
    elements.scopeChip.textContent = `Scope: ${label}`;
  };

  const clearExecutionTracking = ({ clearTracked = false, clearExecutionId = false } = {}) => {
    state.executionStatuses.clear();
    state.executionOutputByDevice.clear();
    state.expandedProgressRows.clear();
    if (clearTracked) {
      state.trackedDeviceIds = [];
    }
    if (clearExecutionId) {
      state.currentExecutionId = null;
    }
  };

  const syncActiveViewUi = () => {
    elements.viewTabButtons.forEach((button) => {
      const view = String(button.getAttribute("data-backup-view") || "ready");
      button.classList.toggle("active", view === state.activeView);
      button.setAttribute("aria-selected", view === state.activeView ? "true" : "false");
    });
    if (elements.runSubmitButton) {
      const selectedCount = getSelectedDeviceIds().length;
      elements.runSubmitButton.disabled =
        state.isExecuting || state.activeView !== "ready" || selectedCount === 0;
      elements.runSubmitButton.textContent = state.isExecuting
        ? "Running backups..."
        : state.defaultSubmitLabel;
    }
  };

  const updateTableSummary = (visibleCount, start, end, totalPages) => {
    const scope = state.activeView === "blocked" ? "blocked " : "ready ";
    if (elements.summaryTarget) {
      elements.summaryTarget.textContent = `${visibleCount} matching ${scope}device${visibleCount === 1 ? "" : "s"}`;
    }
    if (!elements.pageInfoTarget) {
      return;
    }
    if (!visibleCount) {
      elements.pageInfoTarget.textContent = "Showing 0 of 0";
      return;
    }
    elements.pageInfoTarget.textContent = `Showing ${start}-${end} of ${visibleCount} (Page ${state.currentPage} of ${totalPages})`;
  };

  const renderTable = () => {
    const pageSize = getPageSize();
    const totalCount = state.filteredRows.length;
    const totalPages = Math.max(1, Math.ceil(totalCount / pageSize));
    state.currentPage = Math.min(Math.max(1, state.currentPage), totalPages);
    const startIndex = (state.currentPage - 1) * pageSize;
    const endIndex = startIndex + pageSize;
    const visibleRows = state.filteredRows.slice(startIndex, endIndex);

    tableRows.forEach((row) => row.classList.add("d-none"));
    visibleRows.forEach((row) => row.classList.remove("d-none"));
    if (elements.noResultsRow) {
      elements.noResultsRow.classList.toggle("d-none", totalCount !== 0);
    }

    const startDisplay = totalCount ? startIndex + 1 : 0;
    const endDisplay = totalCount ? Math.min(totalCount, endIndex) : 0;
    updateTableSummary(totalCount, startDisplay, endDisplay, totalPages);
    renderPagination(totalPages);
  };

  const applyFilters = (resetPage = true) => {
    const query = String(elements.searchInput?.value || "").trim().toLowerCase();
    const site = String(elements.siteFilterSelect?.value || "").trim().toLowerCase();
    const profile = String(elements.profileFilterSelect?.value || "").trim().toLowerCase();
    const status = String(elements.statusFilterSelect?.value || "").trim().toLowerCase();
    const ipQuery = String(elements.ipFilterInput?.value || "").trim().toLowerCase();

    state.filteredRows = tableRows.filter((row) => {
      const haystack = String(row.getAttribute("data-search") || row.textContent || "").toLowerCase();
      const rowSite = String(row.getAttribute("data-site") || "").trim().toLowerCase();
      const rowProfile = String(row.getAttribute("data-profile") || "").trim().toLowerCase();
      const rowStatus = String(row.getAttribute("data-status") || "").trim().toLowerCase();
      const rowReadiness = String(row.getAttribute("data-readiness") || "").trim().toLowerCase();
      const rowIp = String(row.getAttribute("data-ip") || "").trim().toLowerCase();

      const matchesSearch = !query || haystack.includes(query);
      const matchesSite = !site || rowSite === site;
      const matchesProfile = !profile || rowProfile === profile;
      const matchesStatus = !status || rowStatus === status;
      const matchesIp = !ipQuery || rowIp.includes(ipQuery);
      const matchesView = state.activeView === "blocked"
        ? rowReadiness === "blocked"
        : rowReadiness === "ready";

      return matchesSearch && matchesSite && matchesProfile && matchesStatus && matchesIp && matchesView;
    });

    if (resetPage) {
      state.currentPage = 1;
    }
    renderTable();
  };

  const updateSelectionSummary = () => {
    const selectedCount = getSelectedDeviceIds().length;
    if (elements.selectedDeviceChip) {
      elements.selectedDeviceChip.textContent = `${selectedCount} device${selectedCount === 1 ? "" : "s"} selected`;
    }
    updateScopeChip();
    syncActiveViewUi();
    if (!hasTrackedExecution()) {
      renderProgressTable();
    }
  };

  const renderProgressTable = () => {
    if (!elements.progressTableBody || !elements.progressTableSummary) {
      return;
    }
    const devices = getTrackedDevices();
    const label = hasTrackedExecution() ? "tracked" : "selected";
    elements.progressTableSummary.textContent = `${devices.length} ${label} device${devices.length === 1 ? "" : "s"}`;

    if (!devices.length) {
      if (state.currentExecutionId) {
        elements.progressTableBody.innerHTML = '<tr><td colspan="6" class="text-center text-muted py-4">The current backup execution is not being tracked from this browser session.</td></tr>';
      } else {
        elements.progressTableBody.innerHTML = '<tr><td colspan="6" class="text-center text-muted py-4">Select ready devices to view backup progress.</td></tr>';
      }
      return;
    }

    elements.progressTableBody.innerHTML = devices
      .map((device) => {
        const statusState = state.executionStatuses.get(Number(device.id)) || {};
        const statusMeta = getProgressStatusMeta(statusState.status);
        const isExpanded = state.expandedProgressRows.has(Number(device.id));
        const lastUpdate = statusState.updatedAt ? formatTimestamp(statusState.updatedAt) : "-";
        const detailMessage = String(
          statusState.message
          || (state.isExecuting || state.awaitingLaunch
            ? "Waiting for execution updates."
            : "No execution details recorded yet."),
        );
        const outputText = String(state.executionOutputByDevice.get(Number(device.id)) || "").trim();
        return `
          <tr class="backup-progress-row${isExpanded ? " is-expanded" : ""}" data-backup-progress-row="${Number(device.id)}" aria-expanded="${isExpanded ? "true" : "false"}">
            <td>
              <div class="fw-semibold">${escapeHtml(device.hostname)}</div>
              <div class="small text-muted">${escapeHtml(device.ipAddress)} | ${escapeHtml(device.statusLabel)}</div>
            </td>
            <td>
              <span class="${statusMeta.className}">${escapeHtml(statusMeta.label)}</span>
              <div class="small text-muted mt-1">${escapeHtml(statusState.message || "")}</div>
            </td>
            <td>${escapeHtml(device.siteLabel)}</td>
            <td>${escapeHtml(device.profileLabel)}</td>
            <td class="small text-muted">${escapeHtml(lastUpdate)}</td>
            <td class="text-end">
              <button type="button" class="btn btn-sm btn-outline-secondary" data-backup-progress-toggle="${Number(device.id)}">
                ${isExpanded ? "Collapse" : "Inspect"}
              </button>
            </td>
          </tr>
          <tr class="${isExpanded ? "" : "d-none"}" data-backup-progress-detail-row="${Number(device.id)}">
            <td colspan="6" class="bg-light">
              <div class="backup-progress-detail">
                <div>
                  <div class="small text-uppercase text-muted">Latest detail</div>
                  <div class="fw-semibold">${escapeHtml(detailMessage)}</div>
                </div>
                <pre class="backup-terminal backup-terminal--detail mb-0">${escapeHtml(outputText || "(no output yet)")}</pre>
              </div>
            </td>
          </tr>
        `;
      })
      .join("");
  };

  const updateRuntimeStatusBar = (payload) => {
    const connected = getRuntimeConnectionState(payload);
    const runtimeLabel = getRuntimeLabel(payload);
    if (elements.runtimeStatusBadge) {
      if (connected === true) {
        elements.runtimeStatusBadge.className = "badge text-bg-success align-self-center";
        elements.runtimeStatusBadge.textContent = "Ready";
      } else if (connected === false) {
        elements.runtimeStatusBadge.className = "badge text-bg-danger align-self-center";
        elements.runtimeStatusBadge.textContent = "Unavailable";
      } else {
        elements.runtimeStatusBadge.className = "badge text-bg-secondary align-self-center";
        elements.runtimeStatusBadge.textContent = "Unknown";
      }
    }
    if (elements.runtimeStatusMessage) {
      elements.runtimeStatusMessage.textContent = `${runtimeLabel}: ${getRuntimeStatusMessage(payload)}`;
    }
    if (elements.runtimeUpdatedAt) {
      elements.runtimeUpdatedAt.textContent = `Updated: ${formatTimestamp(payload?.updated_at)}`;
    }

    const devices = getTrackedDevices();
    const totalCount = devices.length || Number.parseInt(String(payload?.target_count || "0"), 10) || 0;
    const statusEntries = devices.map((device) => state.executionStatuses.get(Number(device.id)) || {});
    const completedCount = statusEntries.filter((entry) => String(entry.status || "").toLowerCase() === "completed").length;
    const failedCount = statusEntries.filter((entry) => String(entry.status || "").toLowerCase() === "failed").length;
    const settledCount = completedCount + failedCount;
    const percent = totalCount > 0 ? Math.round((settledCount / totalCount) * 100) : 0;
    const executionState = normalizeExecutionState(
      payload?.execution_state || (state.isExecuting ? "running" : "idle"),
    );
    const executionId = String(state.currentExecutionId || payload?.execution_id || "").trim();
    const executionLabel = executionId ? ` (${executionId})` : "";

    if (elements.executionStateText && elements.executionStateDetail && elements.executionProgressBar) {
      if (executionState === "running" || state.awaitingLaunch || state.isExecuting) {
        elements.executionStateText.textContent = `Running${executionLabel}`;
        elements.executionStateDetail.textContent = totalCount
          ? `${settledCount} of ${totalCount} device(s) complete.`
          : "Waiting for devices to report execution progress.";
        elements.executionProgressBar.className = "progress-bar progress-bar-striped progress-bar-animated bg-primary";
        const width = Math.max(percent, totalCount ? 8 : 12);
        elements.executionProgressBar.style.width = `${width}%`;
        elements.executionProgressBar.setAttribute("aria-valuenow", String(width));
      } else if (executionState === "completed") {
        elements.executionStateText.textContent = `Completed${executionLabel}`;
        elements.executionStateDetail.textContent = totalCount
          ? `${completedCount} succeeded, ${failedCount} failed.`
          : "The last backup execution completed.";
        elements.executionProgressBar.className = "progress-bar bg-success";
        elements.executionProgressBar.style.width = "100%";
        elements.executionProgressBar.setAttribute("aria-valuenow", "100");
      } else if (executionState === "failed") {
        elements.executionStateText.textContent = `${totalCount ? "Completed with issues" : "Failed"}${executionLabel}`;
        elements.executionStateDetail.textContent = totalCount
          ? `${completedCount} succeeded, ${failedCount} failed.`
          : "The backup execution failed before device progress could be recorded.";
        elements.executionProgressBar.className = "progress-bar bg-danger";
        elements.executionProgressBar.style.width = totalCount ? "100%" : "0%";
        elements.executionProgressBar.setAttribute("aria-valuenow", totalCount ? "100" : "0");
      } else {
        elements.executionStateText.textContent = "Idle";
        elements.executionStateDetail.textContent = "No active backup execution.";
        elements.executionProgressBar.className = "progress-bar";
        elements.executionProgressBar.style.width = "0%";
        elements.executionProgressBar.setAttribute("aria-valuenow", "0");
      }
    }
  };

  const refreshRuntimeStatus = async (refresh = false) => {
    if (!statusEndpoint) {
      return;
    }
    const url = refresh ? `${statusEndpoint}?refresh=1` : statusEndpoint;
    const response = await fetch(url, {
      headers: { Accept: "application/json" },
      credentials: "same-origin",
    });
    const data = await response.json().catch(() => ({}));
    if (!response.ok || !data.ok) {
      throw new Error(data.error || "Failed to load backup runtime status.");
    }
    const payload = data.status && typeof data.status === "object" ? data.status : {};
    const allowExecutionState =
      Boolean(state.currentExecutionId)
      || state.awaitingLaunch
      || !String(payload.execution_id || "").trim();
    if (allowExecutionState) {
      Object.assign(runtimeState, payload);
    } else {
      Object.assign(runtimeState, {
        runtime_connected: payload.runtime_connected,
        runtime_message: payload.runtime_message,
        runtime_name: payload.runtime_name,
        configured_runtime: payload.configured_runtime,
        updated_at: payload.updated_at,
      });
    }
    if (!state.currentExecutionId && state.awaitingLaunch && String(runtimeState.execution_id || "").trim()) {
      state.currentExecutionId = String(runtimeState.execution_id || "").trim();
    }
    updateRuntimeStatusBar(runtimeState);
  };

  const maybeClaimExecution = (payload) => {
    const executionId = String(payload?.execution_id || "").trim();
    if (!executionId) {
      return false;
    }
    if (state.currentExecutionId) {
      return executionId === String(state.currentExecutionId);
    }
    if (!state.awaitingLaunch) {
      return false;
    }
    const deviceId = Number.parseInt(String(payload?.device_id || ""), 10);
    if (!Number.isFinite(deviceId) || !state.launchSelectionIds.has(deviceId)) {
      return false;
    }
    state.currentExecutionId = executionId;
    state.trackedDeviceIds = Array.from(state.launchSelectionIds);
    return true;
  };

  const handleRunSubmit = async (event) => {
    event.preventDefault();
    clearAlert();

    const selectedIds = getSelectedDeviceIds();
    if (!selectedIds.length) {
      showAlert("Select at least one ready device to back up.", "warning");
      syncActiveViewUi();
      return;
    }
    if (state.activeView !== "ready") {
      showAlert("Switch to the ready tab before starting a backup run.", "warning");
      syncActiveViewUi();
      return;
    }

    state.awaitingLaunch = true;
    state.isExecuting = true;
    state.launchSelectionIds = new Set(selectedIds);
    clearExecutionTracking({ clearTracked: true, clearExecutionId: true });
    state.trackedDeviceIds = [...selectedIds];
    const queuedAt = new Date().toISOString();
    selectedIds.forEach((deviceId) => {
      state.executionStatuses.set(Number(deviceId), {
        status: "queued",
        message: "Queued for backup.",
        updatedAt: queuedAt,
      });
    });
    renderProgressTable();
    updateSelectionSummary();
    Object.assign(runtimeState, {
      execution_state: "running",
      execution_scope: String(elements.scopeSelect?.value || ""),
      target_count: selectedIds.length,
      updated_at: new Date().toISOString(),
    });
    updateRuntimeStatusBar(runtimeState);
    openExecutionModal();

    const formData = new FormData(elements.form);
    try {
      const response = await fetch(elements.form.action || window.location.href, {
        method: "POST",
        headers: {
          Accept: "application/json",
          "X-Requested-With": "XMLHttpRequest",
        },
        body: formData,
        credentials: "same-origin",
      });
      const data = await response.json().catch(() => ({}));

      if (!response.ok) {
        if (data.status && typeof data.status === "object") {
          Object.assign(runtimeState, data.status);
        }
        state.awaitingLaunch = false;
        state.isExecuting = false;
        state.launchSelectionIds.clear();
        if (!data.execution_id) {
          clearExecutionTracking({ clearTracked: true, clearExecutionId: true });
        }
        updateRuntimeStatusBar(runtimeState);
        renderProgressTable();
        showAlert(
          data.error || data.message || "Config backup failed.",
          response.status === 409 ? "warning" : "danger",
        );
        return;
      }

      if (data.status && typeof data.status === "object") {
        Object.assign(runtimeState, data.status);
      }
      if (String(data.execution_id || "").trim()) {
        state.currentExecutionId = String(data.execution_id || "").trim();
      }
      state.awaitingLaunch = false;
      state.isExecuting = false;
      state.launchSelectionIds.clear();
      updateRuntimeStatusBar(runtimeState);
      renderProgressTable();
      const category = String(data.category || (data.ok ? "success" : "danger")).trim().toLowerCase();
      showAlert(
        data.message || data.error || "Config backup finished.",
        category === "warning" ? "warning" : category === "danger" ? "danger" : "success",
      );
    } catch (error) {
      state.awaitingLaunch = false;
      state.isExecuting = false;
      state.launchSelectionIds.clear();
      clearExecutionTracking({ clearTracked: true, clearExecutionId: true });
      updateRuntimeStatusBar(runtimeState);
      renderProgressTable();
      showAlert(error instanceof Error ? error.message : "Config backup failed.", "danger");
    } finally {
      updateSelectionSummary();
    }
  };

  const isInteractiveClick = (target) =>
    target instanceof Element
    && Boolean(target.closest("button, a, input, label, select, option, summary"));

  if (elements.progressTableBody) {
    elements.progressTableBody.addEventListener("click", (event) => {
      if (!(event.target instanceof Element)) {
        return;
      }
      const toggleButton = event.target.closest("[data-backup-progress-toggle]");
      if (toggleButton) {
        const deviceId = Number.parseInt(
          String(toggleButton.getAttribute("data-backup-progress-toggle") || ""),
          10,
        );
        if (!Number.isFinite(deviceId)) {
          return;
        }
        if (state.expandedProgressRows.has(deviceId)) {
          state.expandedProgressRows.delete(deviceId);
        } else {
          state.expandedProgressRows.add(deviceId);
        }
        renderProgressTable();
        return;
      }

      const summaryRow = event.target.closest("[data-backup-progress-row]");
      if (!summaryRow || isInteractiveClick(event.target)) {
        return;
      }
      const deviceId = Number.parseInt(
        String(summaryRow.getAttribute("data-backup-progress-row") || ""),
        10,
      );
      if (!Number.isFinite(deviceId)) {
        return;
      }
      if (state.expandedProgressRows.has(deviceId)) {
        state.expandedProgressRows.delete(deviceId);
      } else {
        state.expandedProgressRows.add(deviceId);
      }
      renderProgressTable();
    });
  }

  [elements.searchInput, elements.ipFilterInput].forEach((input) => {
    input?.addEventListener("keydown", (event) => {
      if (event.key === "Enter") {
        event.preventDefault();
      }
    });
  });

  elements.searchInput?.addEventListener("input", () => applyFilters(true));
  elements.siteFilterSelect?.addEventListener("change", () => applyFilters(true));
  elements.profileFilterSelect?.addEventListener("change", () => applyFilters(true));
  elements.statusFilterSelect?.addEventListener("change", () => applyFilters(true));
  elements.ipFilterInput?.addEventListener("input", () => applyFilters(true));
  elements.pageSizeSelect?.addEventListener("change", () => {
    state.currentPage = 1;
    renderTable();
  });
  elements.clearFiltersButton?.addEventListener("click", () => {
    if (elements.searchInput) {
      elements.searchInput.value = "";
    }
    if (elements.siteFilterSelect) {
      elements.siteFilterSelect.value = "";
    }
    if (elements.profileFilterSelect) {
      elements.profileFilterSelect.value = "";
    }
    if (elements.statusFilterSelect) {
      elements.statusFilterSelect.value = "";
    }
    if (elements.ipFilterInput) {
      elements.ipFilterInput.value = "";
    }
    state.currentPage = 1;
    applyFilters(false);
  });
  elements.viewTabButtons.forEach((button) => {
    button.addEventListener("click", () => {
      const nextView = String(button.getAttribute("data-backup-view") || "ready");
      if (nextView === state.activeView) {
        return;
      }
      state.activeView = nextView === "blocked" ? "blocked" : "ready";
      state.currentPage = 1;
      syncActiveViewUi();
      applyFilters(false);
    });
  });
  elements.scopeSelect?.addEventListener("change", () => {
    updateScopeChip();
    updateRuntimeStatusBar(runtimeState);
  });
  elements.form.addEventListener("change", (event) => {
    if (event.target instanceof Element && event.target.matches("[data-backup-device-checkbox]")) {
      updateSelectionSummary();
    }
  });
  elements.form.addEventListener("submit", handleRunSubmit);
  elements.refreshRuntimeBtn?.addEventListener("click", async () => {
    try {
      await refreshRuntimeStatus(true);
      clearAlert();
    } catch (error) {
      showAlert(
        error instanceof Error ? error.message : "Failed to refresh sandbox status.",
        "warning",
      );
    }
  });

  appendOptions(elements.siteFilterSelect, collectUniqueOptions("data-site", "data-site-label"));
  appendOptions(elements.profileFilterSelect, collectUniqueOptions("data-profile", "data-profile-label"));
  appendOptions(elements.statusFilterSelect, collectUniqueOptions("data-status", "data-status-label"));

  syncActiveViewUi();
  applyFilters(false);
  updateSelectionSummary();
  updateRuntimeStatusBar(runtimeState);

  if (window.io) {
    const socket = io();
    socket.on("config_backup_status", (payload) => {
      const executionId = String(payload?.execution_id || "").trim();
      if (executionId) {
        if (state.currentExecutionId && executionId !== String(state.currentExecutionId)) {
          return;
        }
        if (!state.currentExecutionId && !state.awaitingLaunch) {
          return;
        }
      }
      Object.assign(runtimeState, payload || {});
      if (!state.currentExecutionId && executionId && state.awaitingLaunch) {
        state.currentExecutionId = executionId;
      }
      const executionState = normalizeExecutionState(payload?.execution_state);
      if (executionState === "running") {
        state.isExecuting = true;
      } else if (executionState === "completed" || executionState === "failed") {
        state.isExecuting = false;
        state.awaitingLaunch = false;
        state.launchSelectionIds.clear();
      }
      updateRuntimeStatusBar(runtimeState);
      renderProgressTable();
      syncActiveViewUi();
    });

    socket.on("config_backup_output", (payload) => {
      const executionId = String(payload?.execution_id || "").trim();
      if (!executionId) {
        return;
      }
      const matchesCurrentExecution =
        executionId === String(state.currentExecutionId || "") || maybeClaimExecution(payload);
      if (!matchesCurrentExecution) {
        return;
      }
      const deviceId = Number.parseInt(String(payload?.device_id || ""), 10);
      if (!Number.isFinite(deviceId) || !deviceMap.has(deviceId)) {
        return;
      }
      const rawLine = String(payload?.line || "");
      if (!rawLine) {
        return;
      }
      const line =
        String(payload?.stream || "").trim().toLowerCase() === "stderr"
          ? `[stderr] ${rawLine}`
          : rawLine;
      const existingOutput = String(state.executionOutputByDevice.get(deviceId) || "");
      state.executionOutputByDevice.set(deviceId, appendLine(existingOutput, line));
      const existingStatus = state.executionStatuses.get(deviceId) || {};
      state.executionStatuses.set(deviceId, {
        ...existingStatus,
        status: existingStatus.status || "running",
        updatedAt: String(payload?.timestamp || new Date().toISOString()),
      });
      renderProgressTable();
      updateRuntimeStatusBar(runtimeState);
    });

    socket.on("config_backup_target_status", (payload) => {
      const executionId = String(payload?.execution_id || "").trim();
      if (!executionId) {
        return;
      }
      const matchesCurrentExecution =
        executionId === String(state.currentExecutionId || "") || maybeClaimExecution(payload);
      if (!matchesCurrentExecution) {
        return;
      }
      const deviceId = Number.parseInt(String(payload?.device_id || ""), 10);
      if (!Number.isFinite(deviceId) || !deviceMap.has(deviceId)) {
        return;
      }
      state.executionStatuses.set(deviceId, {
        status: String(payload?.status || "pending"),
        message: String(payload?.message || ""),
        updatedAt: String(payload?.timestamp || new Date().toISOString()),
      });
      renderProgressTable();
      updateRuntimeStatusBar(runtimeState);
    });
  }
})();
