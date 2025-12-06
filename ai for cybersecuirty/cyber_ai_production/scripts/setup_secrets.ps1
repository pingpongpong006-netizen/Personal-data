# ============================================================
# 🛡️ CYBER AI - SECRETS SETUP SCRIPT
# ============================================================
# This script securely sets up API keys as environment variables
# Run this once to configure your API keys
# ============================================================

Write-Host ""
Write-Host "╔════════════════════════════════════════════════════════════╗" -ForegroundColor Cyan
Write-Host "║     🛡️  CYBER AI - SECURE API KEYS SETUP                  ║" -ForegroundColor Cyan
Write-Host "╚════════════════════════════════════════════════════════════╝" -ForegroundColor Cyan
Write-Host ""

Write-Host "This script will set your API keys as environment variables." -ForegroundColor Yellow
Write-Host "Keys are stored securely in your Windows user profile." -ForegroundColor Yellow
Write-Host ""
Write-Host "Get free API keys from:" -ForegroundColor White
Write-Host "  VirusTotal: https://www.virustotal.com/gui/join-us" -ForegroundColor Gray
Write-Host "  AbuseIPDB:  https://www.abuseipdb.com/register" -ForegroundColor Gray
Write-Host "  Shodan:     https://account.shodan.io/register" -ForegroundColor Gray
Write-Host ""

# VirusTotal
$vtKey = Read-Host "Enter VirusTotal API Key (or press Enter to skip)"
if ($vtKey) {
    [Environment]::SetEnvironmentVariable("VIRUSTOTAL_KEY", $vtKey, "User")
    Write-Host "✅ VirusTotal key saved" -ForegroundColor Green
}

# AbuseIPDB
$abuseKey = Read-Host "Enter AbuseIPDB API Key (or press Enter to skip)"
if ($abuseKey) {
    [Environment]::SetEnvironmentVariable("ABUSEIPDB_KEY", $abuseKey, "User")
    Write-Host "✅ AbuseIPDB key saved" -ForegroundColor Green
}

# Shodan
$shodanKey = Read-Host "Enter Shodan API Key (or press Enter to skip)"
if ($shodanKey) {
    [Environment]::SetEnvironmentVariable("SHODAN_KEY", $shodanKey, "User")
    Write-Host "✅ Shodan key saved" -ForegroundColor Green
}

# API Server Token (for authentication)
Write-Host ""
Write-Host "Optional: Set an API Server Token for authentication." -ForegroundColor Yellow
Write-Host "If set, API requests will require 'Authorization: Bearer <token>' header." -ForegroundColor Gray
$serverToken = Read-Host "Enter API Server Token (or press Enter to skip)"
if ($serverToken) {
    [Environment]::SetEnvironmentVariable("API_SERVER_TOKEN", $serverToken, "User")
    Write-Host "✅ API Server Token saved" -ForegroundColor Green
}

Write-Host ""
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Cyan
Write-Host "Setup complete!" -ForegroundColor Green
Write-Host ""
Write-Host "Note: You may need to restart your terminal/IDE" -ForegroundColor Yellow
Write-Host "for the environment variables to take effect." -ForegroundColor Yellow
Write-Host ""
Write-Host "To verify, run:" -ForegroundColor White
Write-Host '  $env:VIRUSTOTAL_KEY' -ForegroundColor Gray
Write-Host '  $env:ABUSEIPDB_KEY' -ForegroundColor Gray
Write-Host '  $env:SHODAN_KEY' -ForegroundColor Gray
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Cyan
