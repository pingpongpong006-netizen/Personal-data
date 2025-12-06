# ============================================================
# 🛡️ CYBER AI - NSSM Service Installation Script
# ============================================================
# Installs CyberAI as a Windows Service using NSSM
# Run with: .\nssm_install.ps1 -ExecutionPolicy Bypass
# ============================================================

param(
    [string]$ServiceName = "CyberAI",
    [string]$NssmPath = "C:\tools\nssm\nssm.exe"
)

Write-Host ""
Write-Host "╔════════════════════════════════════════════════════════════╗" -ForegroundColor Cyan
Write-Host "║     🛡️  CYBER AI - NSSM Service Installer                 ║" -ForegroundColor Cyan
Write-Host "╚════════════════════════════════════════════════════════════╝" -ForegroundColor Cyan
Write-Host ""

# Configuration
$PythonExe = "C:\Users\Dell\Desktop\ai for cybersecuirty\.venv\Scripts\python.exe"
$AppPath = "C:\Users\Dell\Desktop\ai for cybersecuirty\cyber_ai_production\main.py"
$WorkingDir = "C:\Users\Dell\Desktop\ai for cybersecuirty\cyber_ai_production"
$LogDir = "$WorkingDir\logs"

# Verify NSSM exists
if (-not (Test-Path $NssmPath)) {
    Write-Host "❌ NSSM not found at: $NssmPath" -ForegroundColor Red
    Write-Host ""
    Write-Host "Please download NSSM from: https://nssm.cc/download" -ForegroundColor Yellow
    Write-Host "Extract and place nssm.exe in C:\tools\nssm\" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Or specify custom path: .\nssm_install.ps1 -NssmPath 'C:\path\to\nssm.exe'" -ForegroundColor Gray
    exit 1
}

# Verify Python exists
if (-not (Test-Path $PythonExe)) {
    Write-Host "❌ Python not found at: $PythonExe" -ForegroundColor Red
    exit 1
}

# Verify app exists
if (-not (Test-Path $AppPath)) {
    Write-Host "❌ Application not found at: $AppPath" -ForegroundColor Red
    exit 1
}

# Create logs directory
if (-not (Test-Path $LogDir)) {
    New-Item -ItemType Directory -Path $LogDir -Force | Out-Null
    Write-Host "✅ Created logs directory: $LogDir" -ForegroundColor Green
}

# Check if service already exists
$existingService = Get-Service -Name $ServiceName -ErrorAction SilentlyContinue
if ($existingService) {
    Write-Host "⚠️  Service '$ServiceName' already exists." -ForegroundColor Yellow
    $confirm = Read-Host "Do you want to remove and reinstall? (y/N)"
    if ($confirm -eq 'y' -or $confirm -eq 'Y') {
        Write-Host "Stopping and removing existing service..." -ForegroundColor Yellow
        & $NssmPath stop $ServiceName 2>$null
        Start-Sleep -Seconds 2
        & $NssmPath remove $ServiceName confirm
        Start-Sleep -Seconds 2
    } else {
        Write-Host "Installation cancelled." -ForegroundColor Gray
        exit 0
    }
}

Write-Host ""
Write-Host "Installing service: $ServiceName" -ForegroundColor Cyan
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Gray

# Install the service
Write-Host "📦 Installing service..." -ForegroundColor White
& $NssmPath install $ServiceName $PythonExe "$AppPath --mode web"

# Configure service parameters
Write-Host "⚙️  Configuring service parameters..." -ForegroundColor White

# Set working directory
& $NssmPath set $ServiceName AppDirectory $WorkingDir

# Set log files
& $NssmPath set $ServiceName AppStdout "$LogDir\service_stdout.log"
& $NssmPath set $ServiceName AppStderr "$LogDir\service_stderr.log"

# Set log file rotation (append mode)
& $NssmPath set $ServiceName AppStdoutCreationDisposition 4
& $NssmPath set $ServiceName AppStderrCreationDisposition 4

# Set environment variables
& $NssmPath set $ServiceName AppEnvironmentExtra "PYTHONUNBUFFERED=1"

# Set restart behavior
& $NssmPath set $ServiceName AppRestartDelay 5000          # 5 second delay before restart
& $NssmPath set $ServiceName AppThrottle 10000              # 10 second throttle between restarts

# Set service description
& $NssmPath set $ServiceName DisplayName "Cyber AI Security Assistant"
& $NssmPath set $ServiceName Description "Production Cyber AI security assistant API server"

# Set startup type to automatic
& $NssmPath set $ServiceName Start SERVICE_AUTO_START

# Set failure actions (restart on failure)
& $NssmPath set $ServiceName AppExit Default Restart

Write-Host ""
Write-Host "🚀 Starting service..." -ForegroundColor Cyan
& $NssmPath start $ServiceName

# Wait for startup
Start-Sleep -Seconds 5

# Verify service is running
$service = Get-Service -Name $ServiceName -ErrorAction SilentlyContinue
if ($service -and $service.Status -eq 'Running') {
    Write-Host "✅ Service installed and running!" -ForegroundColor Green
    
    # Health check
    Write-Host ""
    Write-Host "🔍 Performing health check..." -ForegroundColor Cyan
    Start-Sleep -Seconds 3
    
    try {
        $health = Invoke-RestMethod -Uri "http://127.0.0.1:5000/health" -Method GET -TimeoutSec 10
        Write-Host "✅ Health check passed! Status: $($health.status)" -ForegroundColor Green
    } catch {
        Write-Host "⚠️  Health check pending (service may still be initializing)" -ForegroundColor Yellow
    }
} else {
    Write-Host "❌ Service failed to start. Check logs at: $LogDir" -ForegroundColor Red
}

Write-Host ""
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Cyan
Write-Host "Service Management Commands:" -ForegroundColor White
Write-Host "  Start:   nssm start $ServiceName" -ForegroundColor Gray
Write-Host "  Stop:    nssm stop $ServiceName" -ForegroundColor Gray
Write-Host "  Restart: nssm restart $ServiceName" -ForegroundColor Gray
Write-Host "  Status:  nssm status $ServiceName" -ForegroundColor Gray
Write-Host "  Remove:  nssm remove $ServiceName confirm" -ForegroundColor Gray
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Cyan
