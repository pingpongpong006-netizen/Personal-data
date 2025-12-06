# ============================================================
# 🛡️ CYBER AI - API Token Rotation Script
# ============================================================
# Rotates the API server token and restarts the service
# Usage: .\rotate_token.ps1 -NewToken "your-new-secure-token"
# ============================================================

param(
    [Parameter(Mandatory=$false)]
    [string]$NewToken,
    
    [Parameter(Mandatory=$false)]
    [switch]$GenerateRandom,
    
    [Parameter(Mandatory=$false)]
    [string]$ServiceName = "CyberAI"
)

Write-Host ""
Write-Host "╔════════════════════════════════════════════════════════════╗" -ForegroundColor Cyan
Write-Host "║     🔑  CYBER AI - API Token Rotation                      ║" -ForegroundColor Cyan
Write-Host "╚════════════════════════════════════════════════════════════╝" -ForegroundColor Cyan
Write-Host ""

# Generate random token if requested
if ($GenerateRandom) {
    $bytes = New-Object byte[] 32
    [System.Security.Cryptography.RandomNumberGenerator]::Create().GetBytes($bytes)
    $NewToken = [Convert]::ToBase64String($bytes) -replace '[+/=]', ''
    $NewToken = $NewToken.Substring(0, 48)  # Truncate to 48 chars
    Write-Host "🎲 Generated random token: $NewToken" -ForegroundColor Yellow
    Write-Host ""
}

# Validate token provided
if (-not $NewToken) {
    Write-Host "❌ Error: No token provided" -ForegroundColor Red
    Write-Host ""
    Write-Host "Usage:" -ForegroundColor White
    Write-Host "  .\rotate_token.ps1 -NewToken 'your-new-secure-token'" -ForegroundColor Gray
    Write-Host "  .\rotate_token.ps1 -GenerateRandom" -ForegroundColor Gray
    Write-Host ""
    exit 1
}

# Validate token length
if ($NewToken.Length -lt 16) {
    Write-Host "⚠️  Warning: Token is short (< 16 chars). Consider using a longer token." -ForegroundColor Yellow
}

# Store old token for rollback
$OldToken = [Environment]::GetEnvironmentVariable("API_SERVER_TOKEN", "User")

Write-Host "📝 Setting new API_SERVER_TOKEN in User environment..." -ForegroundColor Cyan

try {
    # Set the new token
    [Environment]::SetEnvironmentVariable("API_SERVER_TOKEN", $NewToken, "User")
    Write-Host "✅ API_SERVER_TOKEN updated in User environment" -ForegroundColor Green
    
    # Also update .env file if it exists
    $envFile = "C:\Users\Dell\Desktop\ai for cybersecuirty\cyber_ai_production\.env"
    if (Test-Path $envFile) {
        $content = Get-Content $envFile -Raw
        if ($content -match 'API_SERVER_TOKEN=.*') {
            $content = $content -replace 'API_SERVER_TOKEN=.*', "API_SERVER_TOKEN=$NewToken"
            Set-Content -Path $envFile -Value $content -NoNewline
            Write-Host "✅ Updated .env file" -ForegroundColor Green
        }
    }
    
} catch {
    Write-Host "❌ Failed to set environment variable: $_" -ForegroundColor Red
    exit 1
}

# Check if service exists and restart
Write-Host ""
Write-Host "🔄 Checking for service: $ServiceName..." -ForegroundColor Cyan

$service = Get-Service -Name $ServiceName -ErrorAction SilentlyContinue

if ($service) {
    Write-Host "🔄 Restarting service to apply new token..." -ForegroundColor Cyan
    
    try {
        # Try NSSM first
        $nssmPath = "C:\tools\nssm\nssm.exe"
        if (Test-Path $nssmPath) {
            & $nssmPath restart $ServiceName
        } else {
            # Fallback to standard service restart
            Restart-Service -Name $ServiceName -Force
        }
        
        Write-Host "✅ Service restart initiated" -ForegroundColor Green
        
    } catch {
        Write-Host "⚠️  Could not restart service: $_" -ForegroundColor Yellow
        Write-Host "   Please restart the service manually" -ForegroundColor Gray
    }
} else {
    Write-Host "ℹ️  Service '$ServiceName' not found (may be running manually)" -ForegroundColor Yellow
    Write-Host "   Please restart the application to apply the new token" -ForegroundColor Gray
}

# Wait and health check
Write-Host ""
Write-Host "⏳ Waiting for service to restart..." -ForegroundColor Cyan
Start-Sleep -Seconds 5

Write-Host "🔍 Performing health check..." -ForegroundColor Cyan

$maxRetries = 3
$retryCount = 0
$healthy = $false

while ($retryCount -lt $maxRetries -and -not $healthy) {
    try {
        $health = Invoke-RestMethod -Uri "http://127.0.0.1:5000/health" -Method GET -TimeoutSec 10
        if ($health.status -eq "healthy") {
            $healthy = $true
            Write-Host "✅ Service is healthy!" -ForegroundColor Green
        }
    } catch {
        $retryCount++
        if ($retryCount -lt $maxRetries) {
            Write-Host "   Retry $retryCount/$maxRetries..." -ForegroundColor Gray
            Start-Sleep -Seconds 3
        }
    }
}

if (-not $healthy) {
    Write-Host "⚠️  Health check failed after $maxRetries retries" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Rollback option:" -ForegroundColor White
    Write-Host "  To restore previous token, run:" -ForegroundColor Gray
    if ($OldToken) {
        Write-Host "  .\rotate_token.ps1 -NewToken '$OldToken'" -ForegroundColor Gray
    }
}

Write-Host ""
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Cyan
Write-Host "Token rotation complete!" -ForegroundColor Green
Write-Host ""
Write-Host "To test the new token:" -ForegroundColor White
Write-Host '  $headers = @{ "Authorization" = "Bearer ' + $NewToken + '" }' -ForegroundColor Gray
Write-Host '  Invoke-RestMethod -Uri "http://127.0.0.1:5000/api/query" -Method POST -Headers $headers -ContentType "application/json" -Body ''{"query": "test"}''' -ForegroundColor Gray
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Cyan
