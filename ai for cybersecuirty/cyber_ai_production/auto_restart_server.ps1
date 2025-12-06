# ============================================================
# 🛡️ CYBER AI - AUTO RESTART & MONITORING SERVICE (IMPROVED)
# ============================================================
# This script monitors the Cyber AI server and auto-restarts
# if it crashes or becomes unresponsive.
# Includes health-check loop and graceful restart.
# ============================================================

$py = "C:\Users\Dell\Desktop\ai for cybersecuirty\.venv\Scripts\python.exe"
$wd = "C:\Users\Dell\Desktop\ai for cybersecuirty\cyber_ai_production"
$script = "main.py"
$HealthUrl = "http://127.0.0.1:5000/health"
$CheckInterval = 30  # seconds
$MaxRestarts = 10
$RestartCount = 0

function Write-Log {
    param([string]$Message, [string]$Level = "INFO")
    $timestamp = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
    $color = switch ($Level) {
        "INFO" { "Cyan" }
        "WARN" { "Yellow" }
        "ERROR" { "Red" }
        "SUCCESS" { "Green" }
        default { "White" }
    }
    Write-Host "[$timestamp] [$Level] $Message" -ForegroundColor $color
    
    # Also log to file
    $logFile = Join-Path $wd "logs\watchdog.log"
    "[$timestamp] [$Level] $Message" | Out-File -FilePath $logFile -Append -ErrorAction SilentlyContinue
}

function Test-ServerHealth {
    try {
        $response = Invoke-RestMethod -Uri $HealthUrl -TimeoutSec 10 -ErrorAction Stop
        return $response.status -eq "healthy"
    }
    catch {
        return $false
    }
}

function Start-CyberAIServer {
    Write-Log "🚀 Starting Cyber AI Server..." "INFO"
    
    # Kill existing python processes on port 5000
    try {
        $existingProcess = Get-NetTCPConnection -LocalPort 5000 -ErrorAction SilentlyContinue | 
                           Select-Object -ExpandProperty OwningProcess -ErrorAction SilentlyContinue
        
        if ($existingProcess) {
            Write-Log "⚠️ Killing existing process on port 5000 (PID: $existingProcess)" "WARN"
            Stop-Process -Id $existingProcess -Force -ErrorAction SilentlyContinue
            Start-Sleep -Seconds 2
        }
    } catch {}
    
    # Start server in hidden window
    $process = Start-Process -FilePath $py `
                             -ArgumentList "$wd\$script", "--mode", "web" `
                             -WorkingDirectory $wd `
                             -PassThru `
                             -WindowStyle Hidden
    
    Write-Log "✅ Server started with PID: $($process.Id)" "SUCCESS"
    
    # Wait for server to be ready (up to 60 seconds)
    Write-Log "Waiting for server to become healthy..." "INFO"
    for ($i = 0; $i -lt 30; $i++) {
        Start-Sleep -Seconds 2
        if (Test-ServerHealth) {
            Write-Log "✅ Server is healthy and ready!" "SUCCESS"
            return $true
        }
    }
    
    Write-Log "❌ Server failed to become healthy within timeout" "ERROR"
    return $false
}

function Show-Banner {
    Write-Host ""
    Write-Host "╔════════════════════════════════════════════════════════════╗" -ForegroundColor Cyan
    Write-Host "║     🛡️  CYBER AI - AUTO RESTART & MONITORING SERVICE      ║" -ForegroundColor Cyan
    Write-Host "╠════════════════════════════════════════════════════════════╣" -ForegroundColor Cyan
    Write-Host "║  Server URL: http://127.0.0.1:5000                         ║" -ForegroundColor White
    Write-Host "║  Check Interval: $CheckInterval seconds                               ║" -ForegroundColor White
    Write-Host "║  Max Restarts: $MaxRestarts                                        ║" -ForegroundColor White
    Write-Host "╚════════════════════════════════════════════════════════════╝" -ForegroundColor Cyan
    Write-Host ""
}

# Main Loop
Show-Banner

Write-Log "🔄 Starting monitoring loop..." "INFO"

while ($true) {
    # Start server if not running
    if (-not (Test-ServerHealth)) {
        $RestartCount++
        
        if ($RestartCount -gt $MaxRestarts) {
            Write-Log "🛑 Max restarts ($MaxRestarts) reached. Exiting..." "ERROR"
            break
        }
        
        Write-Log "🔄 Attempting restart ($RestartCount/$MaxRestarts)..." "WARN"
        $started = Start-CyberAIServer
        
        if (-not $started) {
            Write-Log "❌ Failed to start server. Waiting 30s before retry..." "ERROR"
            Start-Sleep -Seconds 30
            continue
        }
        
        # Reset restart count on successful start
        $RestartCount = 0
    }
    
    # Health monitoring loop
    while ($true) {
        Start-Sleep -Seconds $CheckInterval
        
        if (Test-ServerHealth) {
            Write-Log "✅ Server healthy" "SUCCESS"
        }
        else {
            Write-Log "❌ Health check failed! Restarting..." "ERROR"
            
            # Force kill python processes
            Stop-Process -Name python -Force -ErrorAction SilentlyContinue
            Start-Sleep -Seconds 5
            break  # Exit inner loop to restart
        }
    }
}

Write-Log "Monitoring service stopped." "INFO"
