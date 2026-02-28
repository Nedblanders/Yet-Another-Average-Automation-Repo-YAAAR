$ConfigPath = Join-Path $PSScriptRoot "Config.ini"
$LocalConfigPath = Join-Path $PSScriptRoot "Config.local.ini"

$DefaultContainerName = "yaar_redis_broker"
$DefaultRedisImage = "redis:7"
$DefaultRedisHostPort = 6379
$DefaultRedisContainerPort = 6379

$ContainerName = $DefaultContainerName
$RedisImage = $DefaultRedisImage
$RedisHostPort = $DefaultRedisHostPort
$RedisContainerPort = $DefaultRedisContainerPort

$EngineStartupTimeoutSeconds = 120
$DesktopStartupTimeoutSeconds = 60
$EngineShutdownTimeoutSeconds = 45
$PollIntervalSeconds = 2

function Write-Usage {
    Write-Host "Usage: .\docker_management.ps1 --start | --restart | --stop | --check | --init"
}

function Read-IniFile {
    param(
        [string]$Path
    )

    $result = @{}
    if (-not (Test-Path $Path)) {
        return $result
    }

    $section = ""
    foreach ($line in Get-Content -Path $Path) {
        $trimmed = $line.Trim()
        if (-not $trimmed -or $trimmed.StartsWith(";") -or $trimmed.StartsWith("#")) {
            continue
        }

        if ($trimmed -match "^\[(.+)\]$") {
            $section = $matches[1].Trim().ToLowerInvariant()
            if (-not $result.ContainsKey($section)) {
                $result[$section] = @{}
            }
            continue
        }

        if (-not $section) {
            continue
        }

        if ($line -match "^\s*([^=]+?)\s*=\s*(.*)\s*$") {
            $key = $matches[1].Trim().ToLowerInvariant()
            $value = $matches[2].Trim()
            $result[$section][$key] = $value
        }
    }

    return $result
}

function Get-IniValue {
    param(
        [hashtable]$Data,
        [string]$Section,
        [string]$Key,
        [string]$DefaultValue
    )

    $sectionKey = $Section.ToLowerInvariant()
    $valueKey = $Key.ToLowerInvariant()
    if ($Data.ContainsKey($sectionKey) -and $Data[$sectionKey].ContainsKey($valueKey)) {
        return [string]$Data[$sectionKey][$valueKey]
    }
    return $DefaultValue
}

function Get-IniValueWithOverride {
    param(
        [hashtable]$PrimaryData,
        [hashtable]$FallbackData,
        [string]$Section,
        [string]$Key,
        [string]$DefaultValue
    )

    $fallbackValue = Get-IniValue -Data $FallbackData -Section $Section -Key $Key -DefaultValue $DefaultValue
    return Get-IniValue -Data $PrimaryData -Section $Section -Key $Key -DefaultValue $fallbackValue
}

function Convert-ToPort {
    param(
        [string]$RawValue,
        [int]$DefaultValue,
        [string]$SettingName
    )

    if ([string]::IsNullOrWhiteSpace($RawValue)) {
        return $DefaultValue
    }

    $port = 0
    if (-not [int]::TryParse($RawValue, [ref]$port)) {
        Write-Warning "Invalid value for '$SettingName' in Config.ini: '$RawValue'. Using $DefaultValue."
        return $DefaultValue
    }

    if ($port -lt 1 -or $port -gt 65535) {
        Write-Warning "Out-of-range value for '$SettingName' in Config.ini: '$RawValue'. Using $DefaultValue."
        return $DefaultValue
    }

    return $port
}

function Load-DockerSettingsFromConfig {
    if (-not (Test-Path $ConfigPath) -and -not (Test-Path $LocalConfigPath)) {
        Write-Warning "No config files found at '$ConfigPath' or '$LocalConfigPath'. Using default docker settings."
        return
    }

    $baseIni = Read-IniFile -Path $ConfigPath
    $localIni = Read-IniFile -Path $LocalConfigPath
    $configuredContainerName = Get-IniValueWithOverride -PrimaryData $localIni -FallbackData $baseIni -Section "docker" -Key "container_name" -DefaultValue $DefaultContainerName
    $configuredImage = Get-IniValueWithOverride -PrimaryData $localIni -FallbackData $baseIni -Section "docker" -Key "redis_image" -DefaultValue $DefaultRedisImage
    $configuredHostPortRaw = Get-IniValueWithOverride -PrimaryData $localIni -FallbackData $baseIni -Section "docker" -Key "redis_host_port" -DefaultValue "$DefaultRedisHostPort"
    $configuredContainerPortRaw = Get-IniValueWithOverride -PrimaryData $localIni -FallbackData $baseIni -Section "docker" -Key "redis_container_port" -DefaultValue "$DefaultRedisContainerPort"

    if ([string]::IsNullOrWhiteSpace($configuredContainerName)) {
        $configuredContainerName = $DefaultContainerName
    }
    if ([string]::IsNullOrWhiteSpace($configuredImage)) {
        $configuredImage = $DefaultRedisImage
    }

    $script:ContainerName = $configuredContainerName.Trim()
    $script:RedisImage = $configuredImage.Trim()
    $script:RedisHostPort = Convert-ToPort -RawValue $configuredHostPortRaw -DefaultValue $DefaultRedisHostPort -SettingName "redis_host_port"
    $script:RedisContainerPort = Convert-ToPort -RawValue $configuredContainerPortRaw -DefaultValue $DefaultRedisContainerPort -SettingName "redis_container_port"
}

function Set-IniValue {
    param(
        [string]$Path,
        [string]$Section,
        [string]$Key,
        [string]$Value
    )

    $lines = [System.Collections.Generic.List[string]]::new()
    if (Test-Path $Path) {
        Get-Content -Path $Path | ForEach-Object {
            [void]$lines.Add($_)
        }
    }

    $sectionHeader = "[$Section]"
    $sectionHeaderLower = $sectionHeader.ToLowerInvariant()
    $sectionStart = -1
    for ($index = 0; $index -lt $lines.Count; $index++) {
        if ($lines[$index].Trim().ToLowerInvariant() -eq $sectionHeaderLower) {
            $sectionStart = $index
            break
        }
    }

    if ($sectionStart -eq -1) {
        if ($lines.Count -gt 0 -and $lines[$lines.Count - 1].Trim() -ne "") {
            [void]$lines.Add("")
        }
        [void]$lines.Add($sectionHeader)
        [void]$lines.Add("$Key = $Value")
        Set-Content -Path $Path -Value $lines -Encoding utf8
        return
    }

    $sectionEnd = $lines.Count
    for ($index = $sectionStart + 1; $index -lt $lines.Count; $index++) {
        if ($lines[$index].Trim() -match "^\[.+\]$") {
            $sectionEnd = $index
            break
        }
    }

    $keyLower = $Key.ToLowerInvariant()
    $keyLineIndex = -1
    for ($index = $sectionStart + 1; $index -lt $sectionEnd; $index++) {
        if ($lines[$index] -match "^\s*([^=]+?)\s*=") {
            $existingKey = $matches[1].Trim().ToLowerInvariant()
            if ($existingKey -eq $keyLower) {
                $keyLineIndex = $index
                break
            }
        }
    }

    $updatedLine = "$Key = $Value"
    if ($keyLineIndex -ge 0) {
        $lines[$keyLineIndex] = $updatedLine
    } else {
        $lines.Insert($sectionEnd, $updatedLine)
    }

    Set-Content -Path $Path -Value $lines -Encoding utf8
}

function Test-DockerCliAvailable {
    if (-not (Get-Command docker -ErrorAction SilentlyContinue)) {
        throw "Docker CLI was not found in PATH."
    }
}

function Test-DockerDesktopProcessRunning {
    return [bool](Get-Process -Name "Docker Desktop" -ErrorAction SilentlyContinue)
}

function Test-DockerEngineReady {
    docker info *> $null
    return $LASTEXITCODE -eq 0
}

function Wait-DockerDesktopProcess {
    param(
        [int]$TimeoutSeconds
    )

    $deadline = (Get-Date).AddSeconds($TimeoutSeconds)
    while ((Get-Date) -lt $deadline) {
        if (Test-DockerDesktopProcessRunning) {
            return
        }
        Start-Sleep -Seconds 1
    }

    throw "Timed out waiting for Docker Desktop process to start."
}

function Wait-DockerEngineReady {
    param(
        [int]$TimeoutSeconds
    )

    $deadline = (Get-Date).AddSeconds($TimeoutSeconds)
    while ((Get-Date) -lt $deadline) {
        if (Test-DockerEngineReady) {
            return
        }
        Start-Sleep -Seconds $PollIntervalSeconds
    }

    throw "Timed out waiting for Docker engine to become ready."
}

function Start-DockerEngine {
    if (Test-DockerEngineReady) {
        Write-Host "Docker engine is already running."
        return
    }

    if (-not (Test-DockerDesktopProcessRunning)) {
        Write-Host "Starting Docker Desktop..."
        docker desktop start *> $null
        if ($LASTEXITCODE -ne 0) {
            $desktopExe = Join-Path $env:ProgramFiles "Docker\Docker\Docker Desktop.exe"
            if (Test-Path $desktopExe) {
                Start-Process -FilePath $desktopExe | Out-Null
            } else {
                throw "Unable to start Docker Desktop (docker desktop start failed and Docker Desktop.exe was not found)."
            }
        }
    } else {
        Write-Host "Docker Desktop process is already running."
    }

    Write-Host "Waiting for Docker Desktop process..."
    Wait-DockerDesktopProcess -TimeoutSeconds $DesktopStartupTimeoutSeconds
    Write-Host "Waiting for Docker engine..."
    Wait-DockerEngineReady -TimeoutSeconds $EngineStartupTimeoutSeconds
    Write-Host "Docker engine is ready."
}

function Test-ContainerExists {
    param(
        [string]$Name
    )

    $containerNames = docker ps -a --filter "name=^/$Name$" --format "{{.Names}}" 2>$null
    return [bool]($containerNames -contains $Name)
}

function Get-ContainerStatus {
    param(
        [string]$Name
    )

    $status = docker inspect -f "{{.State.Status}}" $Name 2>$null
    if ($LASTEXITCODE -ne 0) {
        return $null
    }
    return ($status | Select-Object -First 1).Trim()
}

function Ensure-ContainerExists {
    param(
        [string]$Name
    )

    if (-not (Test-ContainerExists -Name $Name)) {
        throw "Container '$Name' does not exist."
    }
}

function Test-ImageExists {
    param(
        [string]$ImageReference
    )

    if (-not $ImageReference) {
        return $false
    }

    docker image inspect $ImageReference *> $null
    return $LASTEXITCODE -eq 0
}

function Get-RedisPortMappings {
    param(
        [string]$Name,
        [int]$ContainerPort
    )

    $privatePort = "$ContainerPort/tcp"
    $bindings = docker port $Name $privatePort 2>$null
    if ($LASTEXITCODE -ne 0 -or -not $bindings) {
        return @()
    }

    return @(
        $bindings | ForEach-Object {
            "$privatePort -> $($_.Trim())"
        }
    )
}

function Get-YesNo {
    param(
        [bool]$Value
    )

    if ($Value) {
        return "Yes"
    }
    return "No"
}

function Invoke-Check {
    Write-Host "Docker health check:"
    Write-Host "Config files: $ConfigPath (+ optional overrides from $LocalConfigPath)"
    Write-Host "Configured container name: $ContainerName"
    Write-Host "Configured Redis image: $RedisImage"
    Write-Host "Configured Redis ports: host=$RedisHostPort container=$RedisContainerPort"

    $overallHealthy = $true
    $dockerCommand = Get-Command docker -ErrorAction SilentlyContinue
    $dockerInstalled = [bool]$dockerCommand
    Write-Host "Docker installed and in PATH: $(Get-YesNo -Value $dockerInstalled)"
    if (-not $dockerInstalled) {
        Write-Host "Docker CLI accessible: No"
        Write-Host "Docker engine running: Unknown (Docker CLI missing)"
        Write-Host "Image created locally: Unknown (Docker CLI missing)"
        Write-Host "Container exists: Unknown (Docker CLI missing)"
        Write-Host "Container running: Unknown (Docker CLI missing)"
        Write-Host "Redis port mappings: Unknown (Docker CLI missing)"
        return 1
    }

    docker --version *> $null
    $dockerAccessible = $LASTEXITCODE -eq 0
    Write-Host "Docker CLI accessible: $(Get-YesNo -Value $dockerAccessible)"
    if (-not $dockerAccessible) {
        $overallHealthy = $false
    }

    $engineRunning = $false
    if ($dockerAccessible) {
        $engineRunning = Test-DockerEngineReady
    }
    Write-Host "Docker engine running: $(Get-YesNo -Value $engineRunning)"
    if (-not $engineRunning) {
        $overallHealthy = $false
        Write-Host "Image created locally: Unknown (engine not running)"
        Write-Host "Container exists: Unknown (engine not running)"
        Write-Host "Container running: Unknown (engine not running)"
        Write-Host "Redis port mappings: Unknown (engine not running)"
        Write-Host "Overall check status: FAIL"
        return 1
    }

    $imageExists = Test-ImageExists -ImageReference $RedisImage
    Write-Host "Image created locally ($RedisImage): $(Get-YesNo -Value $imageExists)"
    if (-not $imageExists) {
        $overallHealthy = $false
    }

    $containerExists = Test-ContainerExists -Name $ContainerName
    Write-Host "Container '$ContainerName' exists: $(Get-YesNo -Value $containerExists)"
    if (-not $containerExists) {
        $overallHealthy = $false
        Write-Host "Container running: No (container not found)"
        Write-Host "Redis port mappings: None (container not found)"
        Write-Host "Overall check status: FAIL"
        return 1
    }

    $containerStatus = Get-ContainerStatus -Name $ContainerName
    $containerRunning = $containerStatus -eq "running"
    Write-Host "Container running: $(Get-YesNo -Value $containerRunning)"
    if (-not $containerRunning) {
        $overallHealthy = $false
    }

    $redisMappings = Get-RedisPortMappings -Name $ContainerName -ContainerPort $RedisContainerPort
    if ($redisMappings.Count -gt 0) {
        Write-Host "Redis port mappings:"
        $redisMappings | ForEach-Object { Write-Host "  $_" }
    } else {
        Write-Host "Redis port mappings: none for $RedisContainerPort/tcp"
        $overallHealthy = $false
    }

    if ($overallHealthy) {
        Write-Host "Overall check status: PASS"
        return 0
    }

    Write-Host "Overall check status: FAIL"
    return 1
}

function Start-ManagedContainer {
    Start-DockerEngine
    Ensure-ContainerExists -Name $ContainerName

    $status = Get-ContainerStatus -Name $ContainerName
    if ($status -eq "running") {
        Write-Host "Container '$ContainerName' is already running."
        return
    }

    Write-Host "Starting container '$ContainerName'..."
    docker start $ContainerName *> $null
    if ($LASTEXITCODE -ne 0) {
        throw "Failed to start container '$ContainerName'."
    }
    Write-Host "Container '$ContainerName' started."
}

function Restart-ManagedContainer {
    Start-DockerEngine
    Ensure-ContainerExists -Name $ContainerName

    Write-Host "Restarting container '$ContainerName'..."
    docker restart $ContainerName *> $null
    if ($LASTEXITCODE -ne 0) {
        throw "Failed to restart container '$ContainerName'."
    }
    Write-Host "Container '$ContainerName' restarted."
}

function Stop-DockerEngineIfIdle {
    $runningIds = docker ps -q 2>$null
    if ($LASTEXITCODE -ne 0) {
        Write-Host "Docker engine is already stopped."
        return
    }

    if ($runningIds) {
        Write-Host "Docker engine will stay running because other containers are active."
        return
    }

    Write-Host "No running containers detected. Stopping Docker engine..."
    docker desktop stop *> $null
    if ($LASTEXITCODE -ne 0) {
        if (Test-DockerDesktopProcessRunning) {
            Stop-Process -Name "Docker Desktop" -Force -ErrorAction SilentlyContinue
        }
    }

    $deadline = (Get-Date).AddSeconds($EngineShutdownTimeoutSeconds)
    while ((Get-Date) -lt $deadline) {
        if (-not (Test-DockerEngineReady)) {
            Write-Host "Docker engine stopped."
            return
        }
        Start-Sleep -Seconds $PollIntervalSeconds
    }

    throw "Timed out waiting for Docker engine to stop."
}

function Stop-ManagedContainer {
    if (-not (Test-DockerEngineReady)) {
        Write-Host "Docker engine is not running."
        return
    }

    if (-not (Test-ContainerExists -Name $ContainerName)) {
        Write-Host "Container '$ContainerName' does not exist."
        Stop-DockerEngineIfIdle
        return
    }

    $status = Get-ContainerStatus -Name $ContainerName
    if ($status -eq "running") {
        Write-Host "Stopping container '$ContainerName'..."
        docker stop $ContainerName *> $null
        if ($LASTEXITCODE -ne 0) {
            throw "Failed to stop container '$ContainerName'."
        }
        Write-Host "Container '$ContainerName' stopped."
    } else {
        Write-Host "Container '$ContainerName' is not running."
    }

    Stop-DockerEngineIfIdle
}

function Initialize-ManagedContainer {
    Start-DockerEngine

    $targetContainerName = "yaar_redis_broker"
    Set-IniValue -Path $ConfigPath -Section "docker" -Key "container_name" -Value $targetContainerName
    Set-IniValue -Path $ConfigPath -Section "docker" -Key "redis_image" -Value $RedisImage
    Set-IniValue -Path $ConfigPath -Section "docker" -Key "redis_host_port" -Value "$RedisHostPort"
    Set-IniValue -Path $ConfigPath -Section "docker" -Key "redis_container_port" -Value "$RedisContainerPort"
    $script:ContainerName = $targetContainerName

    Write-Host "Updated Config.ini [docker] container_name to '$targetContainerName'."

    if (Test-ContainerExists -Name $ContainerName) {
        Write-Host "Container '$ContainerName' already exists."
        $status = Get-ContainerStatus -Name $ContainerName
        if ($status -ne "running") {
            Write-Host "Starting existing container '$ContainerName'..."
            docker start $ContainerName *> $null
            if ($LASTEXITCODE -ne 0) {
                throw "Failed to start container '$ContainerName'."
            }
            Write-Host "Container '$ContainerName' started."
        } else {
            Write-Host "Container '$ContainerName' is already running."
        }
        return
    }

    Write-Host "Container '$ContainerName' does not exist. Pulling image '$RedisImage'..."
    docker pull $RedisImage *> $null
    if ($LASTEXITCODE -ne 0) {
        throw "Failed to pull image '$RedisImage'."
    }

    $portMapping = "$RedisHostPort`:$RedisContainerPort"
    Write-Host "Creating and starting container '$ContainerName' with port mapping $portMapping..."
    docker run -d --name $ContainerName -p $portMapping $RedisImage *> $null
    if ($LASTEXITCODE -ne 0) {
        throw "Failed to initialize container '$ContainerName'."
    }

    Write-Host "Container '$ContainerName' initialized and running."
}

function Get-ActionFromArgs {
    param(
        [string[]]$Arguments
    )

    if ($Arguments.Count -ne 1) {
        return $null
    }

    $action = $Arguments[0].Trim().ToLowerInvariant()
    if ($action -in @("--start", "--restart", "--stop", "--check", "--init")) {
        return $action
    }

    return $null
}

try {
    $action = Get-ActionFromArgs -Arguments $args
    if (-not $action) {
        Write-Usage
        exit 1
    }

    Load-DockerSettingsFromConfig

    if ($action -ne "--check") {
        Test-DockerCliAvailable
    }

    switch ($action) {
        "--start" {
            Start-ManagedContainer
        }
        "--restart" {
            Restart-ManagedContainer
        }
        "--stop" {
            Stop-ManagedContainer
        }
        "--check" {
            $checkExitCode = Invoke-Check
            exit $checkExitCode
        }
        "--init" {
            Initialize-ManagedContainer
        }
    }

    exit 0
} catch {
    Write-Error $_.Exception.Message
    exit 1
}
