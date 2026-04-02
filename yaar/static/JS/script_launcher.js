(() => {
  const config = window.YAAR_SCRIPT_LAUNCHER_CONFIG || {};
  const scripts = Array.isArray(config.scripts) ? config.scripts : [];
  const devices = Array.isArray(config.devices) ? config.devices : [];
  const runtimeState = config.runtimeState && typeof config.runtimeState === "object" ? config.runtimeState : {};
  const csrfToken = String(config.csrfToken || "");
  const scriptExecutionEnabled = Boolean(config.scriptExecutionEnabled);
  const currentUserIsAdmin = Boolean(config.currentUserIsAdmin);
  const canToggleMode = Boolean(config.canToggleMode) && scriptExecutionEnabled;
  const approversEndpoint = String(config.approversEndpoint || "");
  const statusEndpoint = String(config.statusEndpoint || "");
  const executeEndpoint = String(config.executeEndpoint || "");
  const testCredentialsEndpoint = String(config.testCredentialsEndpoint || "");
  const modeEndpoint = String(config.modeEndpoint || "");
  const approvalDecisionEndpointTemplate = String(
    config.approvalDecisionEndpointTemplate || "/api/history/0/approval_decision",
  );
  const approvalQueueStorageKey = String(
    config.approvalQueueStorageKey || "yaar.scriptLauncherExecutionApprovals",
  );

  const scriptMap = new Map(scripts.map((item) => [String(item.id), item]));
  const deviceMap = new Map(devices.map((item) => [Number(item.id), item]));

  const elements = {
    alert: document.getElementById("launcherAlert"),
    executionModeBadge: document.getElementById("executionModeBadge"),
    toggleModeBtn: document.getElementById("toggleModeBtn"),
    refreshRuntimeBtn: document.getElementById("refreshRuntimeBtn"),
    runtimeStatusBadge: document.getElementById("runtimeStatusBadge") || document.getElementById("dockerStatusBadge"),
    runtimeStatusMessage: document.getElementById("runtimeStatusMessage") || document.getElementById("dockerStatusMessage"),
    executionStateText: document.getElementById("executionStateText"),
    executionStateDetail: document.getElementById("executionStateDetail"),
    executionProgressBar: document.getElementById("executionProgressBar"),
    runtimeUpdatedAt: document.getElementById("runtimeUpdatedAt"),
    selectedScriptChip: document.getElementById("selectedScriptChip"),
    selectedDeviceChip: document.getElementById("selectedDeviceChip"),
    workflowSummaryText: document.getElementById("workflowSummaryText"),
    stageButtons: Array.from(document.querySelectorAll("[data-stage-btn]")),
    stagePanels: Array.from(document.querySelectorAll("[data-stage-panel]")),
    scriptTableBody: document.getElementById("scriptTableBody"),
    scriptDetailName: document.getElementById("scriptDetailName"),
    scriptDetailMeta: document.getElementById("scriptDetailMeta"),
    scriptApprovalBadge: document.getElementById("scriptApprovalBadge"),
    scriptVersionValue: document.getElementById("scriptVersionValue"),
    scriptWrapperValue: document.getElementById("scriptWrapperValue"),
    scriptCategoryValue: document.getElementById("scriptCategoryValue"),
    scriptUpdatedValue: document.getElementById("scriptUpdatedValue"),
    scriptContentMeta: document.getElementById("scriptContentMeta"),
    scriptPreviewOutput: document.getElementById("scriptPreviewOutput"),
    deviceSearchInput: document.getElementById("deviceSearchInput"),
    deviceSelectionFilter: document.getElementById("deviceSelectionFilter"),
    deviceSiteFilter: document.getElementById("deviceSiteFilter"),
    deviceManufacturerFilter: document.getElementById("deviceManufacturerFilter"),
    deviceConnectivityFilter: document.getElementById("deviceConnectivityFilter"),
    devicePageSize: document.getElementById("devicePageSize"),
    deviceTableBody: document.getElementById("deviceTableBody"),
    deviceTablePagination: document.getElementById("deviceTablePagination"),
    deviceTablePageInfo: document.getElementById("deviceTablePageInfo"),
    deviceSelectionSummary: document.getElementById("deviceSelectionSummary"),
    toggleVisibleDevicesBtn: document.getElementById("toggleVisibleDevicesBtn"),
    sshPortInput: document.getElementById("sshPortInput"),
    sshUsernameInput: document.getElementById("sshUsernameInput"),
    sshPasswordInput: document.getElementById("sshPasswordInput"),
    saveSshCredentialsInput: document.getElementById("saveSshCredentialsInput"),
    testCredentialsBtn: document.getElementById("testCredentialsBtn"),
    credentialTestSummary: document.getElementById("credentialTestSummary"),
    credentialTableSummary: document.getElementById("credentialTableSummary"),
    credentialTableBody: document.getElementById("credentialTableBody"),
    concurrencyAll: document.getElementById("concurrencyAll"),
    concurrencySingle: document.getElementById("concurrencySingle"),
    concurrencyLimited: document.getElementById("concurrencyLimited"),
    concurrencyLimitInput: document.getElementById("concurrencyLimitInput"),
    executeScriptBtn: document.getElementById("executeScriptBtn"),
    executionPlanSummary: document.getElementById("executionPlanSummary"),
    approvalWorkflowSummary: document.getElementById("approvalWorkflowSummary"),
    approvalWorkflowBadge: document.getElementById("approvalWorkflowBadge"),
    approvalWorkflowDetails: document.getElementById("approvalWorkflowDetails"),
    approvalReviewerSearch: document.getElementById("approvalReviewerSearch"),
    approvalReviewerResults: document.getElementById("approvalReviewerResults"),
    approvalReviewerSelected: document.getElementById("approvalReviewerSelected"),
    approvalMessage: document.getElementById("approvalMessage"),
    approvalMessageHelp: document.getElementById("approvalMessageHelp"),
    executionSummary: document.getElementById("executionSummary"),
    executionResultBadge: document.getElementById("executionResultBadge"),
    outputDeviceFilter: document.getElementById("outputDeviceFilter"),
    copyOutputBtn: document.getElementById("copyOutputBtn"),
    downloadOutputBtn: document.getElementById("downloadOutputBtn"),
    executionTerminalOutput: document.getElementById("executionTerminalOutput"),
    progressTableSummary: document.getElementById("progressTableSummary"),
    progressTableBody: document.getElementById("progressTableBody"),
  };

  const state = {
    activeStage: 1,
    selectedScriptId: null,
    selectedDeviceIds: new Set(),
    devicePage: 1,
    expandedProgressRows: new Set(),
    deviceOverrides: new Map(),
    credentialTests: new Map(),
    outputFilter: "all",
    currentExecutionId: null,
    currentExecutionText: {
      all: "",
      byDevice: new Map(),
    },
    executionStatuses: new Map(),
    executionResults: new Map(),
    lastExecutionStdout: "",
    lastExecutionStderr: "",
    resultKind: "idle",
    pendingApproval: null,
    isTesting: false,
    isExecuting: false,
    concurrencyMode: "all-at-once",
    concurrencyLimit: 3,
    approvalReviewer: null,
    approvalReviewerQuery: "",
  };

  const escapeHtml = (value) =>
    String(value ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/\"/g, "&quot;")
      .replace(/'/g, "&#39;");

  const sanitizeFilename = (value) =>
    String(value || "script-output")
      .replace(/[<>:"/\\\\|?*]+/g, "_")
      .replace(/\s+/g, "_")
      .replace(/_+/g, "_")
      .replace(/^_+|_+$/g, "")
      .slice(0, 80) || "script-output";

  const downloadText = (filename, text, mimeType = "text/plain;charset=utf-8") => {
    const blob = new Blob([text], { type: mimeType });
    const link = document.createElement("a");
    link.href = URL.createObjectURL(blob);
    link.download = filename;
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
    URL.revokeObjectURL(link.href);
  };

  const copyTextToClipboard = async (text) => {
    const content = text === undefined || text === null ? "" : String(text);
    if (navigator.clipboard && window.isSecureContext) {
      await navigator.clipboard.writeText(content);
      return;
    }
    const textArea = document.createElement("textarea");
    textArea.value = content;
    textArea.setAttribute("readonly", "true");
    textArea.style.position = "fixed";
    textArea.style.top = "-9999px";
    textArea.style.left = "-9999px";
    document.body.appendChild(textArea);
    textArea.focus();
    textArea.select();
    const copied = document.execCommand("copy");
    document.body.removeChild(textArea);
    if (!copied) {
      throw new Error("Copy to clipboard failed.");
    }
  };

  const showAlert = (message, type = "danger") => {
    if (!elements.alert) {
      return;
    }
    elements.alert.className = `alert alert-${type}`;
    elements.alert.textContent = message;
  };

  const clearAlert = () => {
    if (!elements.alert) {
      return;
    }
    elements.alert.className = "d-none";
    elements.alert.textContent = "";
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

  const formatStatusBadge = (kind) => {
    if (kind === "success") {
      return { className: "badge text-bg-success", label: "Completed" };
    }
    if (kind === "approval_pending") {
      return { className: "badge text-bg-warning", label: "Approval pending" };
    }
    if (kind === "failed") {
      return { className: "badge text-bg-danger", label: "Failed" };
    }
    if (kind === "running") {
      return { className: "badge text-bg-primary", label: "Running" };
    }
    return { className: "badge text-bg-secondary", label: "Idle" };
  };

  // Keep legacy docker-prefixed fields working while the backend transitions to
  // generic runtime/sandbox naming. This shim should be removed once the API is
  // standardized everywhere.
  const readRuntimeField = (statePayload, keys, fallback = null) => {
    for (const key of keys) {
      if (statePayload && Object.prototype.hasOwnProperty.call(statePayload, key) && statePayload[key] !== undefined && statePayload[key] !== null) {
        return statePayload[key];
      }
    }
    return fallback;
  };

  const getRuntimeConnectionState = (statePayload) =>
    readRuntimeField(statePayload, [
      "runtime_connected",
      "sandbox_connected",
      "execution_runtime_connected",
      "docker_connected",
    ]);

  const getRuntimeStatusMessage = (statePayload) =>
    String(
      readRuntimeField(statePayload, [
        "runtime_message",
        "sandbox_message",
        "execution_runtime_message",
        "docker_message",
      ], "Not checked."),
    );

  const getRuntimeLabel = (statePayload) =>
    String(
      readRuntimeField(statePayload, [
        "runtime_name",
        "sandbox_runtime",
        "execution_runtime",
        "runtime",
      ], "sandbox"),
    ).trim() || "sandbox";

  const getSelectedScript = () =>
    state.selectedScriptId !== null ? scriptMap.get(String(state.selectedScriptId)) || null : null;

  const isScriptExecutable = (script) =>
    Boolean(script)
    && Boolean(script.approved_for_execution)
    && String(script.status || "").trim().toLowerCase() === "enabled";

  const getSelectedDevices = () =>
    Array.from(state.selectedDeviceIds)
      .map((deviceId) => deviceMap.get(Number(deviceId)))
      .filter(Boolean)
      .sort((left, right) => String(left.hostname || "").localeCompare(String(right.hostname || "")));

  const clearDeviceRuntimeState = (deviceId) => {
    state.credentialTests.delete(deviceId);
    state.executionStatuses.delete(deviceId);
    state.executionResults.delete(deviceId);
    state.currentExecutionText.byDevice.delete(deviceId);
    state.expandedProgressRows.delete(deviceId);
    if (String(state.outputFilter) === String(deviceId)) {
      state.outputFilter = "all";
    }
  };

  const getDeviceStatusMarkup = (device) => {
    const connectivity = String(device?.connectivity_state || "unknown");
    return `
      <span class="launcher-device-status">
        <span class="launcher-device-status-dot is-${escapeHtml(connectivity)}"></span>
        <span>${escapeHtml(device?.connectivity_label || "Unknown")}</span>
      </span>
    `;
  };

  const setTerminalText = (element, text) => {
    if (!element) {
      return;
    }
    const nextText = String(text || "").trim() || "(no output yet)";
    const stickToBottom = element.scrollHeight - element.scrollTop - element.clientHeight < 30;
    if (element.textContent !== nextText) {
      element.textContent = nextText;
    }
    if (stickToBottom) {
      element.scrollTop = element.scrollHeight;
    }
  };

  const appendLine = (existing, line) => {
    const text = String(line || "");
    if (!text) {
      return existing || "";
    }
    if (!existing) {
      return text;
    }
    return `${existing}\n${text}`;
  };

  const combineStdoutStderr = (stdout, stderr) => {
    let text = String(stdout || "").trim();
    const stderrLines = String(stderr || "")
      .split(/\r?\n/)
      .map((line) => String(line || "").trim())
      .filter(Boolean)
      .map((line) => `[stderr] ${line}`);
    if (stderrLines.length) {
      text = text ? `${text}\n${stderrLines.join("\n")}` : stderrLines.join("\n");
    }
    return text;
  };

  const readApprovalQueue = () => {
    if (!approvalQueueStorageKey || !window.localStorage) {
      return [];
    }
    try {
      const raw = window.localStorage.getItem(approvalQueueStorageKey);
      const parsed = JSON.parse(raw || "[]");
      return Array.isArray(parsed) ? parsed.filter((item) => item && typeof item === "object") : [];
    } catch (_error) {
      return [];
    }
  };

  const writeApprovalQueue = (items) => {
    if (!approvalQueueStorageKey || !window.localStorage) {
      return;
    }
    try {
      window.localStorage.setItem(approvalQueueStorageKey, JSON.stringify(items));
    } catch (_error) {
      return;
    }
  };

  const upsertApprovalQueueItem = (item) => {
    const executionRowId = Number.parseInt(String(item?.execution_row_id || ""), 10);
    const executionId = String(item?.execution_id || "").trim();
    if (!executionRowId && !executionId) {
      return;
    }
    const queue = readApprovalQueue();
    const nextQueue = queue.filter((entry) => {
      const entryRowId = Number.parseInt(String(entry?.execution_row_id || ""), 10);
      const entryExecutionId = String(entry?.execution_id || "").trim();
      if (executionRowId && entryRowId && executionRowId === entryRowId) {
        return false;
      }
      if (executionId && entryExecutionId && executionId === entryExecutionId) {
        return false;
      }
      return true;
    });
    nextQueue.unshift({
      ...item,
      execution_row_id: executionRowId || null,
      execution_id: executionId || null,
      updated_at: new Date().toISOString(),
    });
    writeApprovalQueue(nextQueue);
  };

  const removeApprovalQueueItem = (executionRowId, executionId = "") => {
    const queue = readApprovalQueue();
    const nextQueue = queue.filter((entry) => {
      const entryRowId = Number.parseInt(String(entry?.execution_row_id || ""), 10);
      const entryExecutionId = String(entry?.execution_id || "").trim();
      if (executionRowId && entryRowId && executionRowId === entryRowId) {
        return false;
      }
      if (executionId && entryExecutionId && executionId === entryExecutionId) {
        return false;
      }
      return true;
    });
    writeApprovalQueue(nextQueue);
    return nextQueue;
  };

  const getExecutionMode = () =>
    String(runtimeState?.execution_mode || "dry-run").trim().toLowerCase() || "dry-run";

  const isProductionMode = () => getExecutionMode() === "production";

  const requiresApprovalForCurrentRun = () => Boolean(
    scriptExecutionEnabled && isProductionMode() && !currentUserIsAdmin,
  );

  const getApprovalDecisionEndpoint = (executionRowId) =>
    approvalDecisionEndpointTemplate.replace(
      /\/0\/approval_decision$/,
      `/${String(Number(executionRowId) || 0)}/approval_decision`,
    );

  const setApprovalReviewer = (reviewer) => {
    state.approvalReviewer = reviewer && typeof reviewer === "object" ? reviewer : null;
    if (elements.approvalReviewerSelected) {
      if (state.approvalReviewer) {
        elements.approvalReviewerSelected.textContent = `Selected reviewer: ${String(state.approvalReviewer.display_name || state.approvalReviewer.username || "Admin")}`;
      } else {
        elements.approvalReviewerSelected.textContent = "No reviewer selected.";
      }
    }
  };

  const renderApprovalReviewerResults = (reviewers) => {
    if (!elements.approvalReviewerResults) {
      return;
    }
    elements.approvalReviewerResults.innerHTML = "";
    if (!reviewers.length) {
      elements.approvalReviewerResults.classList.add("d-none");
      return;
    }
    reviewers.forEach((reviewer) => {
      const button = document.createElement("button");
      button.type = "button";
      button.className = "list-group-item list-group-item-action";
      button.textContent = `${String(reviewer.display_name || reviewer.username || "Admin")} (${String(reviewer.username || "unknown")})`;
      button.addEventListener("click", () => {
        setApprovalReviewer(reviewer);
        if (elements.approvalReviewerSearch) {
          elements.approvalReviewerSearch.value = String(reviewer.display_name || reviewer.username || "");
        }
        elements.approvalReviewerResults?.classList.add("d-none");
      });
      elements.approvalReviewerResults.appendChild(button);
    });
    elements.approvalReviewerResults.classList.remove("d-none");
  };

  const fetchApprovers = async (query = "") => {
    if (!approversEndpoint) {
      return [];
    }
    const response = await fetch(`${approversEndpoint}?q=${encodeURIComponent(String(query || ""))}`, {
      headers: { Accept: "application/json" },
    });
    const data = await response.json();
    if (!response.ok || !data.ok) {
      throw new Error(data.error || "Unable to load approvers.");
    }
    return Array.isArray(data.approvers) ? data.approvers : [];
  };

  const getApprovalMessage = () => String(elements.approvalMessage?.value || "").trim();

  const buildExecutionApprovalPayload = (executionId) => ({
    approval_requested: requiresApprovalForCurrentRun(),
    reviewer_id: state.approvalReviewer ? Number(state.approvalReviewer.id) : null,
    approval_reviewer_id: state.approvalReviewer ? Number(state.approvalReviewer.id) : null,
    approval_reviewer_username: state.approvalReviewer ? String(state.approvalReviewer.username || "") : "",
    approval_message: getApprovalMessage(),
    approval_mode: requiresApprovalForCurrentRun() ? "request" : "none",
    execution_id: executionId,
  });

  const renderApprovalWorkflow = () => {
    const approvalRequired = requiresApprovalForCurrentRun();
    if (elements.approvalWorkflowBadge) {
      elements.approvalWorkflowBadge.className = `badge ${approvalRequired ? "text-bg-warning" : "text-bg-secondary"}`;
      elements.approvalWorkflowBadge.textContent = approvalRequired ? "Approval required" : "Not required";
    }
    if (elements.approvalWorkflowSummary) {
      elements.approvalWorkflowSummary.textContent = approvalRequired
        ? "Production runs from non-admin users require approval before they can proceed."
        : "Approval is optional for this run.";
    }
    if (elements.approvalWorkflowDetails) {
      elements.approvalWorkflowDetails.textContent = approvalRequired
        ? "Select an admin reviewer if you want to route the request directly, then add any context you want attached to the approval."
        : "Approval fields remain available for documentation, but this run can be executed directly.";
    }
    const approvalInputsDisabled = !scriptExecutionEnabled || state.isExecuting;
    if (elements.approvalReviewerSearch) {
      elements.approvalReviewerSearch.disabled = approvalInputsDisabled;
    }
    if (elements.approvalMessage) {
      elements.approvalMessage.disabled = approvalInputsDisabled;
    }
  };

  const getGlobalCredentialValues = () => ({
    sshPort: Number.parseInt(String(elements.sshPortInput?.value || "22"), 10) || 22,
    username: String(elements.sshUsernameInput?.value || "").trim(),
    password: String(elements.sshPasswordInput?.value || ""),
    save: Boolean(elements.saveSshCredentialsInput?.checked),
  });

  const getDeviceOverride = (deviceId) => {
    if (!state.deviceOverrides.has(deviceId)) {
      state.deviceOverrides.set(deviceId, {
        enabled: false,
        username: "",
        password: "",
      });
    }
    return state.deviceOverrides.get(deviceId);
  };

  const getEffectiveCredentialState = (device) => {
    const globalCredentials = getGlobalCredentialValues();
    const override = getDeviceOverride(device.id);
    const usesOverride = Boolean(override.enabled) && Boolean(override.username || override.password);
    const hasStoredCredentials = Boolean(device.ssh_username || device.has_ssh_password);
    const username = usesOverride
      ? override.username || globalCredentials.username || String(device.ssh_username || "")
      : globalCredentials.username || String(device.ssh_username || "");
    const hasPassword = usesOverride
      ? Boolean(override.password || globalCredentials.password || device.has_ssh_password)
      : Boolean(globalCredentials.password || device.has_ssh_password);
    let sourceLabel = "Missing";
    let sourceClass = "text-bg-danger";
    if (usesOverride) {
      sourceLabel = "Device override";
      sourceClass = "text-bg-warning";
    } else if (globalCredentials.username || globalCredentials.password) {
      sourceLabel = "Global / stored fallback";
      sourceClass = "text-bg-primary";
    } else if (hasStoredCredentials) {
      sourceLabel = "Stored on device";
      sourceClass = "text-bg-secondary";
    }
    return {
      username,
      hasPassword,
      ready: Boolean(username && hasPassword),
      sourceLabel,
      sourceClass,
    };
  };

  const buildDeviceCredentialPayload = () => {
    const payload = [];
    state.deviceOverrides.forEach((override, deviceId) => {
      if (!override) {
        return;
      }
      if (!override.enabled && !override.username && !override.password) {
        return;
      }
      payload.push({
        device_id: Number(deviceId),
        enabled: Boolean(override.enabled),
        username: String(override.username || ""),
        password: String(override.password || ""),
      });
    });
    return payload;
  };

  const buildExecutionPayload = (executionId = null) => {
    const selectedScript = getSelectedScript();
    const globalCredentials = getGlobalCredentialValues();
    return {
      execution_id: executionId,
      script_id: selectedScript ? selectedScript.id : null,
      device_ids: getSelectedDevices().map((device) => Number(device.id)),
      ssh_port: globalCredentials.sshPort,
      ssh_username: globalCredentials.username,
      ssh_password: globalCredentials.password,
      save_ssh_credentials: globalCredentials.save,
      device_credentials: buildDeviceCredentialPayload(),
      concurrency_mode: state.concurrencyMode,
      concurrency_limit: state.concurrencyLimit,
    };
  };

  const renderPagination = (target, currentPage, totalPages, onPageChange) => {
    if (!target) {
      return;
    }
    target.innerHTML = "";
    if (totalPages <= 1) {
      return;
    }
    const createButton = (label, page, disabled = false, active = false) => {
      const item = document.createElement("li");
      item.className = `page-item${disabled ? " disabled" : ""}${active ? " active" : ""}`;
      const button = document.createElement("button");
      button.type = "button";
      button.className = "page-link";
      button.textContent = label;
      button.disabled = disabled;
      button.addEventListener("click", () => {
        if (!disabled && page !== currentPage) {
          onPageChange(page);
        }
      });
      item.appendChild(button);
      return item;
    };

    target.appendChild(createButton("Previous", Math.max(1, currentPage - 1), currentPage === 1));
    let startPage = Math.max(1, currentPage - 2);
    let endPage = Math.min(totalPages, startPage + 4);
    startPage = Math.max(1, endPage - 4);
    for (let page = startPage; page <= endPage; page += 1) {
      target.appendChild(createButton(String(page), page, false, page === currentPage));
    }
    target.appendChild(createButton("Next", Math.min(totalPages, currentPage + 1), currentPage === totalPages));
  };

  const renderScriptTable = () => {
    if (!elements.scriptTableBody) {
      return;
    }
    if (!scripts.length) {
      elements.scriptTableBody.innerHTML = '<tr><td colspan="4" class="text-center text-muted py-4">No launcher-compatible scripts are available.</td></tr>';
      return;
    }
    elements.scriptTableBody.innerHTML = scripts
      .map((script) => {
        const selected = Number(script.id) === Number(state.selectedScriptId);
        const approvalLabel = script.approved_for_execution ? "Approved" : String(script.review_status || "draft").replaceAll("_", " ");
        const approvalClass = script.approved_for_execution ? "text-bg-success" : "text-bg-warning";
        const statusClass = String(script.status || "").trim().toLowerCase() === "enabled" ? "text-bg-success" : "text-bg-secondary";
        return `
          <tr class="launcher-script-row${selected ? " is-selected" : ""}" data-script-id="${Number(script.id)}">
            <td><div class="fw-semibold">${escapeHtml(script.name)}</div><div class="small text-muted">${escapeHtml(script.description || "No description")}</div></td>
            <td class="text-nowrap">v${escapeHtml(script.version)}</td>
            <td><span class="badge ${approvalClass}">${escapeHtml(approvalLabel)}</span></td>
            <td><span class="badge ${statusClass}">${escapeHtml(script.status || "Unknown")}</span></td>
          </tr>
        `;
      })
      .join("");
  };

  const updateScriptPreview = () => {
    const selectedScript = getSelectedScript();
    if (!selectedScript) {
      elements.scriptDetailName.textContent = "No script selected";
      elements.scriptDetailMeta.textContent = "Choose a script from the table to inspect its contents and approval state.";
      elements.scriptApprovalBadge.className = "badge text-bg-secondary";
      elements.scriptApprovalBadge.textContent = "Not selected";
      elements.scriptVersionValue.textContent = "-";
      elements.scriptWrapperValue.textContent = "-";
      elements.scriptCategoryValue.textContent = "-";
      elements.scriptUpdatedValue.textContent = "-";
      elements.scriptContentMeta.textContent = "0 lines";
      setTerminalText(elements.scriptPreviewOutput, "(select a script to preview contents)");
      return;
    }
    const reviewLabel = String(selectedScript.review_status || "draft").replaceAll("_", " ");
    elements.scriptDetailName.textContent = String(selectedScript.name || "Unnamed script");
    elements.scriptDetailMeta.textContent = `Review: ${reviewLabel}. ${isScriptExecutable(selectedScript) ? "Approved for launcher execution." : "Execution is blocked until this script is enabled and approved."}`;
    elements.scriptApprovalBadge.className = `badge ${selectedScript.approved_for_execution ? "text-bg-success" : "text-bg-warning"}`;
    elements.scriptApprovalBadge.textContent = selectedScript.approved_for_execution ? "Approved" : "Review required";
    elements.scriptVersionValue.textContent = `v${selectedScript.version || "-"}`;
    elements.scriptWrapperValue.textContent = String(selectedScript.wrapper_name || "cisco");
    elements.scriptCategoryValue.textContent = String(selectedScript.category || "Uncategorised");
    elements.scriptUpdatedValue.textContent = formatTimestamp(selectedScript.updated_at);
    elements.scriptContentMeta.textContent = `${Number(selectedScript.line_count || 0)} lines | ${Number(selectedScript.command_count || 0)} commands`;
    setTerminalText(elements.scriptPreviewOutput, selectedScript.commands_preview || "(script has no commands)");
  };

  const populateDeviceFilterOptions = () => {
    const sites = Array.from(new Set(devices.map((item) => String(item.site || "Unassigned").trim()).filter(Boolean)))
      .sort((left, right) => left.localeCompare(right, undefined, { sensitivity: "base" }));
    const manufacturers = Array.from(new Set(devices.map((item) => String(item.manufacturer || "Unknown").trim()).filter(Boolean)))
      .sort((left, right) => left.localeCompare(right, undefined, { sensitivity: "base" }));
    sites.forEach((site) => {
      const option = document.createElement("option");
      option.value = site.toLowerCase();
      option.textContent = site;
      elements.deviceSiteFilter?.appendChild(option);
    });
    manufacturers.forEach((manufacturer) => {
      const option = document.createElement("option");
      option.value = manufacturer.toLowerCase();
      option.textContent = manufacturer;
      elements.deviceManufacturerFilter?.appendChild(option);
    });
  };

  const getFilteredDevices = () => {
    const query = String(elements.deviceSearchInput?.value || "").trim().toLowerCase();
    const selection = String(elements.deviceSelectionFilter?.value || "").trim().toLowerCase();
    const site = String(elements.deviceSiteFilter?.value || "").trim().toLowerCase();
    const manufacturer = String(elements.deviceManufacturerFilter?.value || "").trim().toLowerCase();
    const connectivity = String(elements.deviceConnectivityFilter?.value || "").trim().toLowerCase();
    return devices.filter((device) => {
      const isSelected = state.selectedDeviceIds.has(Number(device.id));
      if (query && !String(device.search_text || "").includes(query)) {
        return false;
      }
      if (selection === "selected" && !isSelected) {
        return false;
      }
      if (selection === "unselected" && isSelected) {
        return false;
      }
      if (site && String(device.site || "Unassigned").trim().toLowerCase() !== site) {
        return false;
      }
      if (manufacturer && String(device.manufacturer || "Unknown").trim().toLowerCase() !== manufacturer) {
        return false;
      }
      if (connectivity && String(device.connectivity_state || "unknown").trim().toLowerCase() !== connectivity) {
        return false;
      }
      return true;
    });
  };

  const updateWorkflowSummary = () => {
    const selectedScript = getSelectedScript();
    const selectedDevices = getSelectedDevices();
    elements.selectedScriptChip.textContent = selectedScript ? `${selectedScript.name} v${selectedScript.version}` : "No script selected";
    elements.selectedDeviceChip.textContent = `${selectedDevices.length} device${selectedDevices.length === 1 ? "" : "s"} selected`;
    const summaryParts = [
      selectedScript ? `Script: ${selectedScript.name} v${selectedScript.version}` : "No script selected",
      `${selectedDevices.length} device${selectedDevices.length === 1 ? "" : "s"} selected`,
    ];
    if (state.currentExecutionId) {
      summaryParts.push(`Execution: ${state.currentExecutionId}`);
    }
    if (requiresApprovalForCurrentRun()) {
      summaryParts.push("Approval required");
    }
    if (selectedScript && !isScriptExecutable(selectedScript)) {
      summaryParts.push("Script not executable");
    }
    elements.workflowSummaryText.textContent = summaryParts.join(" | ");
  };

  const canOpenStage = (stage) => {
    if (!scriptExecutionEnabled) {
      return stage === 1;
    }
    if (stage >= 2 && !getSelectedScript()) {
      return false;
    }
    if (stage >= 3 && state.selectedDeviceIds.size === 0) {
      return false;
    }
    return true;
  };

  const setActiveStage = (stage) => {
    state.activeStage = stage;
    elements.stageButtons.forEach((button) => {
      const targetStage = Number(button.getAttribute("data-stage-btn") || "1");
      button.classList.toggle("is-active", targetStage === stage);
      button.disabled = !scriptExecutionEnabled || (!canOpenStage(targetStage) && targetStage !== stage);
    });
    elements.stagePanels.forEach((panel) => {
      panel.classList.toggle("is-active", Number(panel.getAttribute("data-stage-panel") || "1") === stage);
    });
  };

  const goToStage = (stage) => {
    if (!canOpenStage(stage)) {
      if (stage === 2) {
        showAlert("Select a script in Stage 1 before continuing.", "warning");
      } else if (stage >= 3) {
        showAlert("Select at least one device in Stage 2 before continuing.", "warning");
      }
      return;
    }
    clearAlert();
    setActiveStage(stage);
  };

  const renderDeviceTable = () => {
    const filteredDevices = getFilteredDevices();
    const pageSize = Number.parseInt(String(elements.devicePageSize?.value || "10"), 10) || 10;
    const totalPages = Math.max(1, Math.ceil(Math.max(filteredDevices.length, 1) / pageSize));
    if (state.devicePage > totalPages) {
      state.devicePage = totalPages;
    }
    const startIndex = (state.devicePage - 1) * pageSize;
    const visibleDevices = filteredDevices.slice(startIndex, startIndex + pageSize);
    if (!elements.deviceTableBody) {
      return;
    }
    if (!visibleDevices.length) {
      elements.deviceTableBody.innerHTML = '<tr><td colspan="6" class="text-center text-muted py-4">No matching devices found.</td></tr>';
    } else {
      elements.deviceTableBody.innerHTML = visibleDevices
        .map((device) => {
          const isChecked = state.selectedDeviceIds.has(Number(device.id));
          return `
            <tr>
              <td><input class="form-check-input" type="checkbox" value="${Number(device.id)}" data-device-checkbox ${isChecked ? "checked" : ""} ${!scriptExecutionEnabled ? "disabled" : ""}></td>
              <td>${getDeviceStatusMarkup(device)}</td>
              <td><div class="fw-semibold">${escapeHtml(device.hostname)}</div><div class="small text-muted">${escapeHtml(device.model || "Unknown model")}</div></td>
              <td class="text-nowrap">${escapeHtml(device.ip_address)}</td>
              <td>${escapeHtml(device.manufacturer || "Unknown")}</td>
              <td>${escapeHtml(device.site || "Unassigned")}</td>
            </tr>
          `;
        })
        .join("");
    }
    const allVisibleSelected = visibleDevices.length > 0 && visibleDevices.every((device) => state.selectedDeviceIds.has(Number(device.id)));
    elements.toggleVisibleDevicesBtn.textContent = allVisibleSelected ? "Clear visible page" : "Select visible page";
    elements.deviceSelectionSummary.textContent = `${state.selectedDeviceIds.size} selected | ${filteredDevices.length} match current filters`;
    elements.deviceTablePageInfo.textContent = filteredDevices.length
      ? `Showing ${startIndex + 1}-${Math.min(startIndex + visibleDevices.length, filteredDevices.length)} of ${filteredDevices.length}`
      : "Showing 0 devices";
    renderPagination(elements.deviceTablePagination, state.devicePage, totalPages, (page) => {
      state.devicePage = page;
      renderDeviceTable();
    });
    updateWorkflowSummary();
  };

  const updateCredentialTestSummary = () => {
    const selectedDevices = getSelectedDevices();
    if (!selectedDevices.length) {
      elements.credentialTestSummary.textContent = "Select devices in Stage 2 to prepare authorization testing.";
      return;
    }
    let okCount = 0;
    let failedCount = 0;
    let pendingCount = 0;
    selectedDevices.forEach((device) => {
      const result = state.credentialTests.get(Number(device.id));
      if (!result) {
        pendingCount += 1;
        return;
      }
      if (result.ok) {
        okCount += 1;
      } else {
        failedCount += 1;
      }
    });
    if (!okCount && !failedCount) {
      elements.credentialTestSummary.textContent = "No authorization test has been run yet.";
      return;
    }
    elements.credentialTestSummary.textContent = `${okCount} passed | ${failedCount} failed | ${pendingCount} not tested`;
  };

  const renderCredentialTable = () => {
    const selectedDevices = getSelectedDevices();
    elements.credentialTableSummary.textContent = `${selectedDevices.length} selected device${selectedDevices.length === 1 ? "" : "s"}`;
    if (!elements.credentialTableBody) {
      return;
    }
    if (!selectedDevices.length) {
      elements.credentialTableBody.innerHTML = '<tr><td colspan="6" class="text-center text-muted py-4">Select devices in Stage 2 to configure credentials.</td></tr>';
      updateCredentialTestSummary();
      return;
    }
    elements.credentialTableBody.innerHTML = selectedDevices
      .map((device) => {
        const override = getDeviceOverride(device.id);
        const effective = getEffectiveCredentialState(device);
        const testResult = state.credentialTests.get(Number(device.id));
        let testBadgeClass = "text-bg-secondary";
        let testLabel = effective.ready ? "Not tested" : "Missing credentials";
        let testMessage = "";
        if (testResult) {
          testBadgeClass = testResult.ok ? "text-bg-success" : "text-bg-danger";
          testLabel = testResult.ok ? "Passed" : "Failed";
          testMessage = String(testResult.message || testResult.error || "");
        }
        return `
          <tr>
            <td><div class="fw-semibold">${escapeHtml(device.hostname)}</div><div class="small text-muted">${escapeHtml(device.ip_address)} | ${escapeHtml(device.site || "Unassigned")}</div></td>
            <td><span class="badge ${escapeHtml(effective.sourceClass)}">${escapeHtml(effective.sourceLabel)}</span></td>
            <td><div class="form-check"><input class="form-check-input" type="checkbox" data-override-enabled="${Number(device.id)}" ${override.enabled ? "checked" : ""}><label class="form-check-label small">Use override</label></div></td>
            <td><input type="text" class="form-control form-control-sm" value="${escapeHtml(override.username || "")}" data-override-username="${Number(device.id)}" ${override.enabled ? "" : "disabled"}></td>
            <td><input type="password" class="form-control form-control-sm" value="${escapeHtml(override.password || "")}" data-override-password="${Number(device.id)}" ${override.enabled ? "" : "disabled"}></td>
            <td><span class="badge ${testBadgeClass}">${escapeHtml(testLabel)}</span><div class="small text-muted mt-1">${escapeHtml(testMessage || (effective.ready ? "Ready for testing." : "Provide a username and password before testing."))}</div></td>
          </tr>
        `;
      })
      .join("");
    updateCredentialTestSummary();
  };

  const setExecutionResultState = (kind, detail = "") => {
    state.resultKind = kind;
    const badge = formatStatusBadge(kind);
    elements.executionResultBadge.className = badge.className;
    elements.executionResultBadge.textContent = badge.label;
    elements.executionSummary.textContent = detail || (kind === "idle" ? "No execution yet." : elements.executionSummary.textContent);
  };

  const getProgressStatusMeta = (status) => {
    const normalized = String(status || "pending").trim().toLowerCase();
    if (normalized === "completed") {
      return { className: "badge text-bg-success", label: "Completed" };
    }
    if (normalized === "failed") {
      return { className: "badge text-bg-danger", label: "Error" };
    }
    if (normalized === "running" || normalized === "connecting") {
      return { className: "badge text-bg-primary", label: "In progress" };
    }
    if (normalized === "queued") {
      return { className: "badge text-bg-secondary", label: "Queued" };
    }
    if (normalized === "approval_pending") {
      return { className: "badge text-bg-warning", label: "Approval pending" };
    }
    return { className: "badge text-bg-secondary", label: "Pending" };
  };

  const buildFallbackDeviceOutput = (deviceId) => {
    const result = state.executionResults.get(Number(deviceId));
    const device = deviceMap.get(Number(deviceId));
    if (!result) {
      return "";
    }
    const lines = [];
    const hostname = String(result.hostname || device?.hostname || `Device ${deviceId}`);
    const commands = Array.isArray(result.commands) ? result.commands : [];
    commands.forEach((entry) => {
      lines.push(`[${hostname}]$ ${String(entry.command || "(command)")}`);
      const output = String(entry.output || "").trim();
      if (output) {
        output.split(/\r?\n/).forEach((line) => lines.push(line));
      }
    });
    if (!commands.length && result.message) {
      lines.push(`[result] ${String(result.message)}`);
    }
    if (result.error) {
      lines.push(`[stderr] ${String(result.error)}`);
    }
    return lines.join("\n");
  };

  const getDeviceOutputText = (deviceId) => {
    const liveText = String(state.currentExecutionText.byDevice.get(Number(deviceId)) || "");
    if (liveText.trim()) {
      return liveText;
    }
    return buildFallbackDeviceOutput(deviceId);
  };

  const getAllOutputText = () => {
    const liveText = String(state.currentExecutionText.all || "");
    if (liveText.trim()) {
      return liveText;
    }
    const deviceBlocks = getSelectedDevices()
      .map((device) => getDeviceOutputText(device.id))
      .filter((text) => String(text || "").trim());
    if (deviceBlocks.length) {
      return deviceBlocks.join("\n\n");
    }
    return combineStdoutStderr(state.lastExecutionStdout, state.lastExecutionStderr);
  };

  const renderExecutionTerminal = () => {
    const filterValue = String(state.outputFilter || "all");
    const text = filterValue === "all" ? getAllOutputText() : getDeviceOutputText(Number(filterValue));
    setTerminalText(elements.executionTerminalOutput, text || "(no output yet)");
  };

  const renderOutputDeviceFilter = () => {
    if (!elements.outputDeviceFilter) {
      return;
    }
    const selectedDevices = getSelectedDevices();
    const nextOptions = [
      '<option value="all">All devices</option>',
      ...selectedDevices.map((device) => `<option value="${Number(device.id)}">${escapeHtml(device.hostname)} (${escapeHtml(device.ip_address)})</option>`),
    ];
    elements.outputDeviceFilter.innerHTML = nextOptions.join("");
    const hasCurrentFilter = state.outputFilter === "all" || selectedDevices.some((device) => String(device.id) === String(state.outputFilter));
    if (!hasCurrentFilter) {
      state.outputFilter = "all";
    }
    elements.outputDeviceFilter.value = String(state.outputFilter || "all");
    renderExecutionTerminal();
  };

  const renderProgressTable = () => {
    const selectedDevices = getSelectedDevices();
    elements.progressTableSummary.textContent = `${selectedDevices.length} selected device${selectedDevices.length === 1 ? "" : "s"}`;
    if (!elements.progressTableBody) {
      return;
    }
    if (!selectedDevices.length) {
      elements.progressTableBody.innerHTML = '<tr><td colspan="6" class="text-center text-muted py-4">Select devices in Stage 2 to view execution progress.</td></tr>';
      return;
    }
    elements.progressTableBody.innerHTML = selectedDevices
      .map((device) => {
        const statusState = state.executionStatuses.get(Number(device.id)) || {};
        const statusMeta = getProgressStatusMeta(statusState.status);
        const effective = getEffectiveCredentialState(device);
        const outputText = getDeviceOutputText(device.id);
        const result = state.executionResults.get(Number(device.id)) || {};
        const isExpanded = state.expandedProgressRows.has(Number(device.id));
        const lastUpdate = statusState.updatedAt ? formatTimestamp(statusState.updatedAt) : "-";
        const detailMessage = String(result.message || statusState.message || "No result details recorded yet.");
        return `
          <tr class="launcher-progress-row${isExpanded ? " is-expanded" : ""}" data-progress-row="${Number(device.id)}" aria-expanded="${isExpanded ? "true" : "false"}">
            <td><div class="fw-semibold">${escapeHtml(device.hostname)}</div><div class="small text-muted">${escapeHtml(device.ip_address)} | ${escapeHtml(device.manufacturer || "Unknown")}</div></td>
            <td><span class="${statusMeta.className}">${escapeHtml(statusMeta.label)}</span><div class="small text-muted mt-1">${escapeHtml(statusState.message || "")}</div></td>
            <td>${escapeHtml(device.site || "Unassigned")}</td>
            <td><span class="badge ${escapeHtml(effective.sourceClass)}">${escapeHtml(effective.sourceLabel)}</span></td>
            <td class="small text-muted">${escapeHtml(lastUpdate)}</td>
            <td class="text-end"><button type="button" class="btn btn-sm btn-outline-secondary" data-progress-toggle="${Number(device.id)}">${isExpanded ? "Collapse" : "Inspect"}</button></td>
          </tr>
          <tr class="${isExpanded ? "" : "d-none"}" data-progress-detail-row="${Number(device.id)}">
            <td colspan="6" class="bg-light">
              <div class="launcher-progress-detail">
                <div class="d-flex flex-column flex-md-row justify-content-between align-items-start gap-3">
                  <div>
                    <div class="small text-uppercase text-muted">Result</div>
                    <div class="fw-semibold">${escapeHtml(detailMessage)}</div>
                    <div class="small text-muted mt-1">${escapeHtml(result.error || "")}</div>
                  </div>
                  <div class="d-flex flex-wrap gap-2">
                    <button type="button" class="btn btn-sm btn-outline-secondary" data-progress-copy="${Number(device.id)}">Copy output</button>
                    <button type="button" class="btn btn-sm btn-outline-secondary" data-progress-download="${Number(device.id)}">Download output</button>
                  </div>
                </div>
                <pre class="launcher-terminal launcher-terminal--detail mb-0">${escapeHtml(outputText || "(no output yet)")}</pre>
              </div>
            </td>
          </tr>
        `;
      })
      .join("");
  };

  const renderExecutionPlan = () => {
    const selectedScript = getSelectedScript();
    const selectedDevices = getSelectedDevices();
    const approvalRequired = requiresApprovalForCurrentRun();
    const concurrencyLabel = state.concurrencyMode === "one-at-a-time"
      ? "one at a time"
      : state.concurrencyMode === "x-at-a-time"
      ? `${state.concurrencyLimit} at a time`
      : "all at once";
    if (!selectedScript) {
      elements.executionPlanSummary.textContent = "Select a script in Stage 1 before launching.";
    } else if (!isScriptExecutable(selectedScript)) {
      elements.executionPlanSummary.textContent = `${selectedScript.name} is visible for review, but it cannot be executed until it is enabled and approved.`;
    } else if (!selectedDevices.length) {
      elements.executionPlanSummary.textContent = `Script ${selectedScript.name} is ready. Select one or more devices in Stage 2.`;
    } else if (approvalRequired) {
      elements.executionPlanSummary.textContent = `${selectedScript.name} is ready, but this production run requires approval before execution can continue.`;
    } else {
      elements.executionPlanSummary.textContent = `${selectedScript.name} will run against ${selectedDevices.length} device(s), scheduled ${concurrencyLabel}.`;
    }
    elements.executeScriptBtn.disabled = !scriptExecutionEnabled || state.isExecuting || !selectedScript || !isScriptExecutable(selectedScript) || !selectedDevices.length;
    elements.executeScriptBtn.textContent = state.isExecuting
      ? (approvalRequired ? "Submitting..." : "Executing...")
      : approvalRequired
      ? "Request approval"
      : "Execute script";
    elements.executeScriptBtn.className = `btn ${approvalRequired ? "btn-warning" : "btn-primary"}`;
    renderApprovalWorkflow();
  };

  const updateRuntimeStatusBar = (statePayload) => {
    const connected = getRuntimeConnectionState(statePayload);
    const runtimeLabel = getRuntimeLabel(statePayload);
    if (connected === true) {
      elements.runtimeStatusBadge.className = "badge text-bg-success";
      elements.runtimeStatusBadge.textContent = "Ready";
    } else if (connected === false) {
      elements.runtimeStatusBadge.className = "badge text-bg-danger";
      elements.runtimeStatusBadge.textContent = "Unavailable";
    } else {
      elements.runtimeStatusBadge.className = "badge text-bg-secondary";
      elements.runtimeStatusBadge.textContent = "Unknown";
    }
    elements.runtimeStatusMessage.textContent = `${runtimeLabel}: ${getRuntimeStatusMessage(statePayload)}`;

    const executionMode = String(statePayload?.execution_mode || "dry-run").toLowerCase();
    const isDryRunMode = executionMode !== "production";
    elements.executionModeBadge.className = `badge align-self-center ${isDryRunMode ? "text-bg-warning" : "text-bg-success"}`;
    elements.executionModeBadge.textContent = `Mode: ${isDryRunMode ? "Dry-run" : "Production"}`;
    if (elements.toggleModeBtn) {
      elements.toggleModeBtn.className = `btn btn-sm ${isDryRunMode ? "btn-outline-warning" : "btn-outline-success"}`;
      elements.toggleModeBtn.textContent = isDryRunMode ? "Switch to production" : "Switch to dry-run";
      elements.toggleModeBtn.disabled = !canToggleMode;
    }

    const selectedDevices = getSelectedDevices();
    const trackedStatuses = selectedDevices.map((device) => state.executionStatuses.get(Number(device.id)) || {});
    const completedCount = trackedStatuses.filter((item) => String(item.status || "").toLowerCase() === "completed").length;
    const failedCount = trackedStatuses.filter((item) => String(item.status || "").toLowerCase() === "failed").length;
    const settledCount = completedCount + failedCount;
    const totalCount = selectedDevices.length;
    const percent = totalCount > 0 ? Math.round((settledCount / totalCount) * 100) : 0;
    const executionState = String(statePayload?.execution_state || "idle");
    const executionId = state.currentExecutionId || statePayload?.execution_id || null;
    const executionLabel = executionId ? ` (${executionId})` : "";

    if (executionState === "running" || state.isExecuting) {
      elements.executionStateText.textContent = `Running${executionLabel}`;
      elements.executionStateDetail.textContent = totalCount ? `${settledCount} of ${totalCount} device(s) complete.` : `Script: ${statePayload?.execution_script_name || "unknown"}`;
      elements.executionProgressBar.className = "progress-bar progress-bar-striped progress-bar-animated bg-primary";
      elements.executionProgressBar.style.width = `${Math.max(percent, totalCount ? 8 : 0)}%`;
      elements.executionProgressBar.setAttribute("aria-valuenow", String(Math.max(percent, totalCount ? 8 : 0)));
    } else if (executionState === "approval_pending" || state.resultKind === "approval_pending") {
      elements.executionStateText.textContent = `Approval pending${executionLabel}`;
      elements.executionStateDetail.textContent = state.pendingApproval?.reviewer_name
        ? `Waiting for ${state.pendingApproval.reviewer_name} to approve the request.`
        : "Waiting for an administrator to approve the request.";
      elements.executionProgressBar.className = "progress-bar bg-warning";
      elements.executionProgressBar.style.width = "100%";
      elements.executionProgressBar.setAttribute("aria-valuenow", "100");
    } else if (executionState === "completed" || state.resultKind === "success") {
      elements.executionStateText.textContent = `Completed${executionLabel}`;
      elements.executionStateDetail.textContent = totalCount ? `${completedCount} succeeded, ${failedCount} failed.` : `Script: ${statePayload?.execution_script_name || "unknown"}`;
      elements.executionProgressBar.className = "progress-bar bg-success";
      elements.executionProgressBar.style.width = "100%";
      elements.executionProgressBar.setAttribute("aria-valuenow", "100");
    } else if (executionState === "failed" || state.resultKind === "failed") {
      elements.executionStateText.textContent = `Failed${executionLabel}`;
      elements.executionStateDetail.textContent = totalCount ? `${completedCount} succeeded, ${failedCount} failed.` : `Script: ${statePayload?.execution_script_name || "unknown"}`;
      elements.executionProgressBar.className = "progress-bar bg-danger";
      elements.executionProgressBar.style.width = totalCount ? "100%" : "0%";
      elements.executionProgressBar.setAttribute("aria-valuenow", totalCount ? "100" : "0");
    } else {
      elements.executionStateText.textContent = "Idle";
      elements.executionStateDetail.textContent = requiresApprovalForCurrentRun()
        ? "No active execution. Approval will be required for production runs."
        : "No active execution.";
      elements.executionProgressBar.className = "progress-bar";
      elements.executionProgressBar.style.width = "0%";
      elements.executionProgressBar.setAttribute("aria-valuenow", "0");
    }
    elements.runtimeUpdatedAt.textContent = `Updated: ${statePayload?.updated_at || "-"}`;
    renderApprovalWorkflow();
    renderExecutionPlan();
  };

  const refreshRuntimeStatus = async (refresh = false) => {
    const url = refresh ? `${statusEndpoint}?refresh=1` : statusEndpoint;
    const response = await fetch(url, { headers: { Accept: "application/json" } });
    const data = await response.json();
    if (!response.ok || !data.ok) {
      throw new Error(data.error || "Failed to load sandbox status.");
    }
    Object.assign(runtimeState, data.status || {});
    updateRuntimeStatusBar(runtimeState);
  };

  const resetExecutionState = (executionId) => {
    state.currentExecutionId = executionId;
    state.pendingApproval = null;
    state.currentExecutionText = {
      all: "",
      byDevice: new Map(),
    };
    state.executionStatuses = new Map();
    state.executionResults = new Map();
    state.expandedProgressRows = new Set();
    state.lastExecutionStdout = "";
    state.lastExecutionStderr = "";
    getSelectedDevices().forEach((device) => {
      state.executionStatuses.set(Number(device.id), {
        status: "queued",
        message: "Queued for execution.",
        updatedAt: new Date().toISOString(),
      });
      state.currentExecutionText.byDevice.set(Number(device.id), "");
    });
    state.outputFilter = "all";
    renderOutputDeviceFilter();
    renderProgressTable();
    renderExecutionTerminal();
  };

  const hydrateExecutionResults = (summary) => {
    const targets = Array.isArray(summary?.targets) ? summary.targets : [];
    targets.forEach((target) => {
      const deviceId = Number.parseInt(String(target?.device_id || ""), 10);
      if (!Number.isFinite(deviceId)) {
        return;
      }
      state.executionResults.set(deviceId, target);
      state.executionStatuses.set(deviceId, {
        status: target?.ok ? "completed" : "failed",
        message: String(target?.message || target?.error || ""),
        updatedAt: new Date().toISOString(),
      });
      const currentText = String(state.currentExecutionText.byDevice.get(deviceId) || "");
      if (!currentText.trim()) {
        state.currentExecutionText.byDevice.set(deviceId, buildFallbackDeviceOutput(deviceId));
      }
    });
    if (!String(state.currentExecutionText.all || "").trim()) {
      state.currentExecutionText.all = getSelectedDevices()
        .map((device) => getDeviceOutputText(device.id))
        .filter((text) => String(text || "").trim())
        .join("\n\n");
    }
  };

  const setApprovalPendingState = (payload) => {
    state.resultKind = "approval_pending";
    state.pendingApproval = payload && typeof payload === "object" ? payload : null;
    getSelectedDevices().forEach((device) => {
      state.executionStatuses.set(Number(device.id), {
        status: "approval_pending",
        message: "Waiting for approval.",
        updatedAt: new Date().toISOString(),
      });
    });
    const badge = formatStatusBadge("approval_pending");
    elements.executionResultBadge.className = badge.className;
    elements.executionResultBadge.textContent = badge.label;
    const executionId = String(payload?.execution_id || state.currentExecutionId || "").trim();
    const summary = payload?.reviewer_name
      ? `Approval request ${executionId ? `(${executionId}) ` : ""}submitted to ${payload.reviewer_name}.`
      : `Approval request ${executionId ? `(${executionId}) ` : ""}submitted and is awaiting review.`;
    elements.executionSummary.textContent = summary;
    state.currentExecutionText.all = summary;
    if (payload?.execution_row_id) {
      upsertApprovalQueueItem({
        ...payload,
        queued_at: payload.queued_at || new Date().toISOString(),
      });
    }
    renderExecutionTerminal();
    renderProgressTable();
    renderApprovalWorkflow();
  };

  const applyCredentialTestResults = (summary) => {
    state.credentialTests = new Map();
    const targets = Array.isArray(summary?.targets) ? summary.targets : [];
    targets.forEach((target) => {
      const deviceId = Number.parseInt(String(target?.device_id || ""), 10);
      if (!Number.isFinite(deviceId)) {
        return;
      }
      state.credentialTests.set(deviceId, {
        ok: Boolean(target?.ok),
        message: String(target?.message || ""),
        error: String(target?.error || ""),
        updatedAt: new Date().toISOString(),
      });
    });
    renderCredentialTable();
  };

  const testCredentials = async () => {
    clearAlert();
    if (!canOpenStage(3)) {
      showAlert("Select a script and at least one device before testing credentials.", "warning");
      return;
    }
    const payload = buildExecutionPayload();
    if (!Number.isInteger(payload.ssh_port) || payload.ssh_port < 1 || payload.ssh_port > 65535) {
      showAlert("SSH port must be between 1 and 65535.", "danger");
      return;
    }
    state.isTesting = true;
    elements.testCredentialsBtn.disabled = true;
    elements.testCredentialsBtn.textContent = "Testing...";
    try {
      const response = await fetch(testCredentialsEndpoint, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          "X-CSRFToken": csrfToken,
        },
        body: JSON.stringify(payload),
      });
      const data = await response.json();
      if (data.output_summary) {
        applyCredentialTestResults(data.output_summary);
      }
      if (!response.ok) {
        throw new Error(data.error || "Credential test failed.");
      }
      if (data.ok) {
        showAlert("Authorization test completed successfully for all returned devices.", "success");
      } else {
        showAlert("Authorization test completed with failures. Review the per-device results below.", "warning");
      }
    } catch (error) {
      showAlert(error instanceof Error ? error.message : "Credential test failed.", "danger");
    } finally {
      state.isTesting = false;
      elements.testCredentialsBtn.disabled = !scriptExecutionEnabled;
      elements.testCredentialsBtn.textContent = "Test authorization";
      updateCredentialTestSummary();
    }
  };

  const generateExecutionId = () => {
    const suffix = Math.random().toString(16).slice(2, 10);
    return `exec-${Date.now()}-${suffix}`.slice(0, 64);
  };

  const executeScript = async () => {
    clearAlert();
    const selectedScript = getSelectedScript();
    const selectedDevices = getSelectedDevices();
    const approvalRequired = requiresApprovalForCurrentRun();
    if (!selectedScript) {
      showAlert("Select a script before executing.", "warning");
      goToStage(1);
      return;
    }
    if (!selectedDevices.length) {
      showAlert("Select at least one device before executing.", "warning");
      goToStage(2);
      return;
    }
    if (!isScriptExecutable(selectedScript)) {
      showAlert("The selected script is not enabled and approved for launcher execution.", "warning");
      goToStage(1);
      return;
    }
    const payload = buildExecutionPayload(generateExecutionId());
    Object.assign(payload, buildExecutionApprovalPayload(String(payload.execution_id || "")));
    if (!Number.isInteger(payload.ssh_port) || payload.ssh_port < 1 || payload.ssh_port > 65535) {
      showAlert("SSH port must be between 1 and 65535.", "danger");
      return;
    }
    state.isExecuting = true;
    resetExecutionState(String(payload.execution_id || ""));
    setExecutionResultState("running", approvalRequired
      ? `Submitting approval request for ${selectedScript.name} against ${selectedDevices.length} device(s)...`
      : `Running ${selectedScript.name} against ${selectedDevices.length} device(s)...`);
    updateRuntimeStatusBar(runtimeState);
    renderProgressTable();
    renderExecutionPlan();
    renderExecutionTerminal();
    try {
      const response = await fetch(executeEndpoint, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          "X-CSRFToken": csrfToken,
        },
        body: JSON.stringify(payload),
      });
      const data = await response.json();
      state.lastExecutionStdout = String(data.stdout || "");
      state.lastExecutionStderr = String(data.stderr || "");
      if (data.approval_pending) {
        const approvalPayload = {
          execution_row_id: Number.parseInt(String(data.execution_row_id || ""), 10) || null,
          execution_id: String(data.execution_id || payload.execution_id || "").trim() || null,
          script_id: Number(selectedScript.id),
          script_name: String(selectedScript.name || ""),
          reviewer_id: state.approvalReviewer ? Number(state.approvalReviewer.id) : null,
          reviewer_name: state.approvalReviewer ? String(state.approvalReviewer.display_name || state.approvalReviewer.username || "") : "",
          approval_message: getApprovalMessage(),
          approval_required: true,
          requested_at: new Date().toISOString(),
          target_count: selectedDevices.length,
          target_names: selectedDevices.map((device) => String(device.hostname || device.ip_address || device.id)),
        };
        setApprovalPendingState(approvalPayload);
        setExecutionResultState("approval_pending", `Approval requested for ${selectedScript.name}.`);
        showAlert("Approval request submitted. Check History for the pending request.", "info");
        return;
      }
      if (data.output_summary) {
        hydrateExecutionResults(data.output_summary);
      }
      const resultText = data.ok
        ? `Execution ${String(data.execution_id || payload.execution_id)} completed with exit code ${String(data.exit_code ?? "n/a")}.`
        : `Execution ${String(data.execution_id || payload.execution_id)} completed with errors.`;
      setExecutionResultState(data.ok ? "success" : "failed", resultText);
      updateRuntimeStatusBar(runtimeState);
      renderProgressTable();
      renderExecutionTerminal();
      if (!response.ok || !data.ok) {
        throw new Error(data.error || "Execution failed.");
      }
    } catch (error) {
      setExecutionResultState("failed", "Execution failed.");
      showAlert(error instanceof Error ? error.message : "Execution failed.", "danger");
    } finally {
      state.isExecuting = false;
      if (!state.pendingApproval) {
        state.currentExecutionText.all = combineStdoutStderr(state.lastExecutionStdout, state.lastExecutionStderr);
      }
      renderExecutionPlan();
      try {
        await refreshRuntimeStatus(false);
      } catch (_error) {
        // Ignore passive refresh errors after execution.
      }
    }
  };

  const toggleExecutionMode = async () => {
    if (!canToggleMode) {
      showAlert("Administrator access required to change execution mode.", "warning");
      return;
    }
    clearAlert();
    const isDryRunMode = String(runtimeState?.execution_mode || "dry-run").toLowerCase() !== "production";
    const targetMode = isDryRunMode ? "production" : "dry-run";
    elements.toggleModeBtn.disabled = true;
    elements.toggleModeBtn.textContent = "Updating...";
    try {
      const response = await fetch(modeEndpoint, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          "X-CSRFToken": csrfToken,
        },
        body: JSON.stringify({ mode: targetMode }),
      });
      const data = await response.json();
      if (!response.ok || !data.ok) {
        throw new Error(data.error || "Failed to update execution mode.");
      }
      Object.assign(runtimeState, data.status || {});
      updateRuntimeStatusBar(runtimeState);
    } catch (error) {
      showAlert(error instanceof Error ? error.message : "Failed to update execution mode.", "danger");
    } finally {
      updateRuntimeStatusBar(runtimeState);
    }
  };

  const isInteractiveClick = (target) =>
    Boolean(target.closest("a, button, input, select, textarea, label, .dropdown-menu, form, [role='button']"));

  renderScriptTable();
  updateScriptPreview();
  populateDeviceFilterOptions();
  renderDeviceTable();
  renderCredentialTable();
  renderExecutionPlan();
  renderOutputDeviceFilter();
  renderProgressTable();
  updateWorkflowSummary();
  setApprovalReviewer(null);
  renderApprovalWorkflow();
  setActiveStage(state.activeStage);
  updateRuntimeStatusBar(runtimeState || {});
  refreshRuntimeStatus(true).catch(() => null);

  elements.stageButtons.forEach((button) => {
    button.addEventListener("click", () => {
      const stage = Number(button.getAttribute("data-stage-btn") || "1");
      goToStage(stage);
    });
  });

  document.querySelectorAll("[data-stage-nav]").forEach((button) => {
    button.addEventListener("click", () => {
      const stage = Number(button.getAttribute("data-stage-nav") || "1");
      goToStage(stage);
    });
  });

  elements.scriptTableBody?.addEventListener("click", (event) => {
    const row = event.target.closest("[data-script-id]");
    if (!row) {
      return;
    }
    state.selectedScriptId = Number.parseInt(row.getAttribute("data-script-id") || "", 10);
    renderScriptTable();
    updateScriptPreview();
    updateWorkflowSummary();
    setActiveStage(state.activeStage);
    renderExecutionPlan();
  });

  elements.deviceSearchInput?.addEventListener("input", () => {
    state.devicePage = 1;
    renderDeviceTable();
    renderCredentialTable();
    renderExecutionPlan();
    renderOutputDeviceFilter();
    renderProgressTable();
  });
  elements.deviceSelectionFilter?.addEventListener("change", () => {
    state.devicePage = 1;
    renderDeviceTable();
    renderCredentialTable();
    renderExecutionPlan();
    renderOutputDeviceFilter();
    renderProgressTable();
  });
  elements.deviceSiteFilter?.addEventListener("change", () => {
    state.devicePage = 1;
    renderDeviceTable();
    renderCredentialTable();
    renderExecutionPlan();
    renderOutputDeviceFilter();
    renderProgressTable();
  });
  elements.deviceManufacturerFilter?.addEventListener("change", () => {
    state.devicePage = 1;
    renderDeviceTable();
    renderCredentialTable();
    renderExecutionPlan();
    renderOutputDeviceFilter();
    renderProgressTable();
  });
  elements.deviceConnectivityFilter?.addEventListener("change", () => {
    state.devicePage = 1;
    renderDeviceTable();
    renderCredentialTable();
    renderExecutionPlan();
    renderOutputDeviceFilter();
    renderProgressTable();
  });
  elements.devicePageSize?.addEventListener("change", () => {
    state.devicePage = 1;
    renderDeviceTable();
    renderCredentialTable();
    renderExecutionPlan();
    renderOutputDeviceFilter();
    renderProgressTable();
  });

  elements.deviceTableBody?.addEventListener("change", (event) => {
    const checkbox = event.target.closest("[data-device-checkbox]");
    if (!checkbox) {
      return;
    }
    const deviceId = Number.parseInt(checkbox.value || "", 10);
    if (!Number.isFinite(deviceId)) {
      return;
    }
    if (checkbox.checked) {
      state.selectedDeviceIds.add(deviceId);
    } else {
      state.selectedDeviceIds.delete(deviceId);
      clearDeviceRuntimeState(deviceId);
    }
    setActiveStage(state.activeStage);
    renderDeviceTable();
    renderCredentialTable();
    renderExecutionPlan();
    renderOutputDeviceFilter();
    renderProgressTable();
  });

  elements.toggleVisibleDevicesBtn?.addEventListener("click", () => {
    const filteredDevices = getFilteredDevices();
    const pageSize = Number.parseInt(String(elements.devicePageSize?.value || "10"), 10) || 10;
    const startIndex = (state.devicePage - 1) * pageSize;
    const visibleDevices = filteredDevices.slice(startIndex, startIndex + pageSize);
    const allVisibleSelected = visibleDevices.length > 0 && visibleDevices.every((device) => state.selectedDeviceIds.has(Number(device.id)));
    visibleDevices.forEach((device) => {
      if (allVisibleSelected) {
        const deviceId = Number(device.id);
        state.selectedDeviceIds.delete(deviceId);
        clearDeviceRuntimeState(deviceId);
      } else {
        state.selectedDeviceIds.add(Number(device.id));
      }
    });
    renderDeviceTable();
    renderCredentialTable();
    renderExecutionPlan();
    renderOutputDeviceFilter();
    renderProgressTable();
  });

  const clearCredentialTests = () => {
    state.credentialTests = new Map();
    updateCredentialTestSummary();
  };

  ["input", "change"].forEach((eventName) => {
    elements.sshPortInput?.addEventListener(eventName, () => {
      clearCredentialTests();
      renderCredentialTable();
      renderExecutionPlan();
      renderProgressTable();
    });
    elements.sshUsernameInput?.addEventListener(eventName, () => {
      clearCredentialTests();
      renderCredentialTable();
      renderExecutionPlan();
      renderProgressTable();
    });
    elements.sshPasswordInput?.addEventListener(eventName, () => {
      clearCredentialTests();
      renderCredentialTable();
      renderExecutionPlan();
      renderProgressTable();
    });
  });

  elements.credentialTableBody?.addEventListener("change", (event) => {
    const enabledToggle = event.target.closest("[data-override-enabled]");
    if (enabledToggle) {
      const deviceId = Number.parseInt(enabledToggle.getAttribute("data-override-enabled") || "", 10);
      if (Number.isFinite(deviceId)) {
        const override = getDeviceOverride(deviceId);
        override.enabled = Boolean(enabledToggle.checked);
        state.credentialTests.delete(deviceId);
        renderCredentialTable();
        renderExecutionPlan();
        renderProgressTable();
      }
      return;
    }
    const usernameInput = event.target.closest("[data-override-username]");
    if (usernameInput) {
      const deviceId = Number.parseInt(usernameInput.getAttribute("data-override-username") || "", 10);
      if (Number.isFinite(deviceId)) {
        const override = getDeviceOverride(deviceId);
        override.username = String(usernameInput.value || "").trim();
        state.credentialTests.delete(deviceId);
        renderCredentialTable();
        renderProgressTable();
      }
      return;
    }
    const passwordInput = event.target.closest("[data-override-password]");
    if (passwordInput) {
      const deviceId = Number.parseInt(passwordInput.getAttribute("data-override-password") || "", 10);
      if (Number.isFinite(deviceId)) {
        const override = getDeviceOverride(deviceId);
        override.password = String(passwordInput.value || "");
        state.credentialTests.delete(deviceId);
        renderCredentialTable();
        renderProgressTable();
      }
    }
  });

  document.querySelectorAll("input[name='executionConcurrency']").forEach((input) => {
    input.addEventListener("change", () => {
      if (elements.concurrencyAll?.checked) {
        state.concurrencyMode = "all-at-once";
      } else if (elements.concurrencySingle?.checked) {
        state.concurrencyMode = "one-at-a-time";
      } else {
        state.concurrencyMode = "x-at-a-time";
      }
      elements.concurrencyLimitInput.disabled = state.concurrencyMode !== "x-at-a-time";
      renderExecutionPlan();
    });
  });

  elements.concurrencyLimitInput?.addEventListener("change", () => {
    const parsed = Number.parseInt(String(elements.concurrencyLimitInput.value || "3"), 10);
    state.concurrencyLimit = Number.isFinite(parsed) && parsed > 0 ? parsed : 3;
    elements.concurrencyLimitInput.value = String(state.concurrencyLimit);
    renderExecutionPlan();
  });

  elements.testCredentialsBtn?.addEventListener("click", testCredentials);
  elements.executeScriptBtn?.addEventListener("click", executeScript);
  elements.toggleModeBtn?.addEventListener("click", toggleExecutionMode);
  let approvalReviewerSearchTimer = null;
  elements.approvalReviewerSearch?.addEventListener("input", () => {
    const query = String(elements.approvalReviewerSearch?.value || "").trim();
    state.approvalReviewerQuery = query;
    if (approvalReviewerSearchTimer) {
      window.clearTimeout(approvalReviewerSearchTimer);
    }
    if (!query) {
      elements.approvalReviewerResults?.classList.add("d-none");
      elements.approvalReviewerResults && (elements.approvalReviewerResults.innerHTML = "");
      return;
    }
    approvalReviewerSearchTimer = window.setTimeout(async () => {
      try {
        const reviewers = await fetchApprovers(query);
        renderApprovalReviewerResults(reviewers);
      } catch (error) {
        elements.approvalReviewerResults?.classList.add("d-none");
        showAlert(error instanceof Error ? error.message : "Unable to load approvers.", "danger");
      }
    }, 250);
  });
  elements.approvalMessage?.addEventListener("input", () => {
    renderExecutionPlan();
  });
  elements.approvalReviewerResults?.addEventListener("click", (event) => {
    const button = event.target.closest("button");
    if (!button) {
      return;
    }
    elements.approvalReviewerResults?.classList.add("d-none");
  });
  elements.refreshRuntimeBtn?.addEventListener("click", async () => {
    try {
      await refreshRuntimeStatus(true);
    } catch (error) {
      showAlert(error instanceof Error ? error.message : "Runtime refresh failed.", "danger");
    }
  });

  elements.outputDeviceFilter?.addEventListener("change", () => {
    state.outputFilter = String(elements.outputDeviceFilter.value || "all");
    renderExecutionTerminal();
  });

  elements.copyOutputBtn?.addEventListener("click", async () => {
    try {
      await copyTextToClipboard(state.outputFilter === "all" ? getAllOutputText() : getDeviceOutputText(Number(state.outputFilter)));
      showAlert("Output copied to clipboard.", "success");
    } catch (error) {
      showAlert(error instanceof Error ? error.message : "Unable to copy output.", "danger");
    }
  });

  elements.downloadOutputBtn?.addEventListener("click", () => {
    const selectedScript = getSelectedScript();
    const filterValue = String(state.outputFilter || "all");
    const suffix = filterValue === "all"
      ? "all-devices"
      : sanitizeFilename(deviceMap.get(Number(filterValue))?.hostname || `device-${filterValue}`);
    const filename = `${sanitizeFilename(selectedScript?.name || "script")}-${suffix}.log`;
    const text = filterValue === "all" ? getAllOutputText() : getDeviceOutputText(Number(filterValue));
    downloadText(filename, text || "(no output yet)");
  });

  elements.progressTableBody?.addEventListener("click", async (event) => {
    const copyButton = event.target.closest("[data-progress-copy]");
    if (copyButton) {
      const deviceId = Number.parseInt(copyButton.getAttribute("data-progress-copy") || "", 10);
      if (Number.isFinite(deviceId)) {
        try {
          await copyTextToClipboard(getDeviceOutputText(deviceId));
          showAlert(`Copied output for ${deviceMap.get(deviceId)?.hostname || `device ${deviceId}`}.`, "success");
        } catch (error) {
          showAlert(error instanceof Error ? error.message : "Unable to copy output.", "danger");
        }
      }
      return;
    }
    const downloadButton = event.target.closest("[data-progress-download]");
    if (downloadButton) {
      const deviceId = Number.parseInt(downloadButton.getAttribute("data-progress-download") || "", 10);
      if (Number.isFinite(deviceId)) {
        const selectedScript = getSelectedScript();
        const device = deviceMap.get(deviceId);
        const filename = `${sanitizeFilename(selectedScript?.name || "script")}-${sanitizeFilename(device?.hostname || `device-${deviceId}`)}.log`;
        downloadText(filename, getDeviceOutputText(deviceId) || "(no output yet)");
      }
      return;
    }
    const toggleButton = event.target.closest("[data-progress-toggle]");
    if (toggleButton) {
      const deviceId = Number.parseInt(toggleButton.getAttribute("data-progress-toggle") || "", 10);
      if (Number.isFinite(deviceId)) {
        if (state.expandedProgressRows.has(deviceId)) {
          state.expandedProgressRows.delete(deviceId);
        } else {
          state.expandedProgressRows.add(deviceId);
          state.outputFilter = String(deviceId);
          renderOutputDeviceFilter();
        }
        renderProgressTable();
      }
      return;
    }
    const summaryRow = event.target.closest("[data-progress-row]");
    if (!summaryRow || isInteractiveClick(event.target)) {
      return;
    }
    const deviceId = Number.parseInt(summaryRow.getAttribute("data-progress-row") || "", 10);
    if (!Number.isFinite(deviceId)) {
      return;
    }
    if (state.expandedProgressRows.has(deviceId)) {
      state.expandedProgressRows.delete(deviceId);
    } else {
      state.expandedProgressRows.add(deviceId);
      state.outputFilter = String(deviceId);
      renderOutputDeviceFilter();
    }
    renderProgressTable();
  });

  if (window.io) {
    const socket = io();
    socket.on("script_execution_status", (payload) => {
      Object.assign(runtimeState, payload || {});
      updateRuntimeStatusBar(runtimeState);
    });
    socket.on("script_execution_output", (payload) => {
      const executionId = String(payload?.execution_id || "");
      if (!executionId || executionId !== String(state.currentExecutionId || "")) {
        return;
      }
      const deviceId = Number.parseInt(String(payload?.device_id || ""), 10);
      const rawLine = String(payload?.line || "");
      if (!rawLine) {
        return;
      }
      const line = String(payload?.stream || "").toLowerCase() === "stderr" ? `[stderr] ${rawLine}` : rawLine;
      state.currentExecutionText.all = appendLine(state.currentExecutionText.all, line);
      if (Number.isFinite(deviceId)) {
        const existing = String(state.currentExecutionText.byDevice.get(deviceId) || "");
        state.currentExecutionText.byDevice.set(deviceId, appendLine(existing, line));
      }
      renderExecutionTerminal();
      renderProgressTable();
    });
    socket.on("script_execution_target_status", (payload) => {
      const executionId = String(payload?.execution_id || "");
      if (!executionId || executionId !== String(state.currentExecutionId || "")) {
        return;
      }
      const deviceId = Number.parseInt(String(payload?.device_id || ""), 10);
      if (!Number.isFinite(deviceId)) {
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
