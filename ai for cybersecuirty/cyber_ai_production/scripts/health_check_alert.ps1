# ============================================================
# 🛡️ CYBER AI - Health Check Alert Script
# ============================================================
# Monitors service health and sends email alerts on failure
# Schedule with Task Scheduler to run every 1-5 minutes
# ============================================================

param(
    [string]$HealthUrl = "http://127.0.0.1:5000/health",
    [int]$TimeoutSeconds = 10,
    [int]$MaxRetries = 2
)

# --------------------------------------------------------
# Configuration - Update these values!
# --------------------------------------------------------
# For security, use Windows Credential Manager or Azure KeyVault
# instead of storing credentials in the script

$Config = @{
    SmtpServer   = $env:SMTP_SERVER   # e.g., "smtp.gmail.com"
    SmtpPort     = if ($env:SMTP_PORT) { [int]$env:SMTP_PORT } else { 587 }
    SmtpUser     = $env:SMTP_USER
    SmtpPassword = $env:SMTP_PASSWORD
    EmailTo      = $env:ALERT_EMAIL_TO      # e.g., "ops@company.com"
    EmailFrom    = $env:ALERT_EMAIL_FROM    # e.g., "alerts@company.com"
}

# State file to prevent alert flooding
$StateFile = "$PSScriptRoot\.health_state"
$AlertCooldownMinutes = 15

# --------------------------------------------------------
# Functions
# --------------------------------------------------------

function Write-Log {
    param([string]$Message, [string]$Level = "INFO")
    $timestamp = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
    $logLine = "[$timestamp] [$Level] $Message"
    Write-Host $logLine
    
    # Also write to log file
    $logFile = "$PSScriptRoot\..\logs\health_monitor.log"
    if (Test-Path (Split-Path $logFile -Parent)) {
        Add-Content -Path $logFile -Value $logLine
    }
}

function Test-ServiceHealth {
    param([int]$Retries = 2)
    
    for ($i = 1; $i -le $Retries; $i++) {
        try {
            $response = Invoke-RestMethod -Uri $HealthUrl -Method GET -TimeoutSec $TimeoutSeconds
            if ($response.status -eq "healthy") {
                return @{
                    Healthy = $true
                    Response = $response
                }
            } else {
                return @{
                    Healthy = $false
                    Error = "Status: $($response.status)"
                    Response = $response
                }
            }
        } catch {
            if ($i -eq $Retries) {
                return @{
                    Healthy = $false
                    Error = $_.Exception.Message
                }
            }
            Start-Sleep -Seconds 2
        }
    }
}

function Send-AlertEmail {
    param(
        [string]$Subject,
        [string]$Body
    )
    
    # Check if SMTP is configured
    if (-not $Config.SmtpServer -or -not $Config.EmailTo) {
        Write-Log "SMTP not configured. Skipping email alert." "WARN"
        Write-Log "Set environment variables: SMTP_SERVER, SMTP_USER, SMTP_PASSWORD, ALERT_EMAIL_TO, ALERT_EMAIL_FROM" "WARN"
        return $false
    }
    
    try {
        $securePassword = ConvertTo-SecureString $Config.SmtpPassword -AsPlainText -Force
        $credential = New-Object System.Management.Automation.PSCredential($Config.SmtpUser, $securePassword)
        
        $mailParams = @{
            To         = $Config.EmailTo
            From       = $Config.EmailFrom
            Subject    = $Subject
            Body       = $Body
            SmtpServer = $Config.SmtpServer
            Port       = $Config.SmtpPort
            UseSsl     = $true
            Credential = $credential
        }
        
        Send-MailMessage @mailParams
        Write-Log "Alert email sent to $($Config.EmailTo)" "INFO"
        return $true
        
    } catch {
        Write-Log "Failed to send email: $($_.Exception.Message)" "ERROR"
        return $false
    }
}

function Should-SendAlert {
    # Check cooldown to prevent alert flooding
    if (Test-Path $StateFile) {
        $lastAlert = Get-Content $StateFile | ConvertFrom-Json
        $lastAlertTime = [DateTime]::Parse($lastAlert.LastAlertTime)
        $cooldownExpired = (Get-Date) -gt $lastAlertTime.AddMinutes($AlertCooldownMinutes)
        
        if (-not $cooldownExpired -and $lastAlert.Status -eq "DOWN") {
            Write-Log "Alert cooldown active. Last alert: $($lastAlert.LastAlertTime)" "INFO"
            return $false
        }
    }
    return $true
}

function Update-State {
    param([string]$Status)
    
    $state = @{
        Status = $Status
        LastCheck = (Get-Date).ToString("o")
        LastAlertTime = if ($Status -eq "DOWN") { (Get-Date).ToString("o") } else { $null }
    }
    
    $state | ConvertTo-Json | Set-Content $StateFile
}

# --------------------------------------------------------
# Main Execution
# --------------------------------------------------------

Write-Log "Starting health check for: $HealthUrl" "INFO"

$result = Test-ServiceHealth -Retries $MaxRetries

if ($result.Healthy) {
    Write-Log "Service is HEALTHY" "INFO"
    
    # Check if we're recovering from a down state
    if (Test-Path $StateFile) {
        $previousState = Get-Content $StateFile | ConvertFrom-Json
        if ($previousState.Status -eq "DOWN") {
            Write-Log "Service recovered! Sending recovery notification." "INFO"
            
            $subject = "✅ CyberAI RECOVERED on $env:COMPUTERNAME - $(Get-Date -Format 'yyyy-MM-dd HH:mm')"
            $body = @"
The CyberAI service has recovered and is now healthy.

Host: $env:COMPUTERNAME
Time: $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')
URL: $HealthUrl

Service Details:
- Status: $($result.Response.status)
- Version: $($result.Response.version)
- Uptime: $($result.Response.uptime_seconds) seconds
- Total Queries: $($result.Response.total_queries)
"@
            Send-AlertEmail -Subject $subject -Body $body
        }
    }
    
    Update-State -Status "UP"
    
} else {
    Write-Log "Service is DOWN: $($result.Error)" "ERROR"
    
    if (Should-SendAlert) {
        $subject = "🚨 CyberAI DOWN on $env:COMPUTERNAME - $(Get-Date -Format 'yyyy-MM-dd HH:mm')"
        $body = @"
ALERT: The CyberAI service health check failed!

Host: $env:COMPUTERNAME
Time: $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')
URL: $HealthUrl
Error: $($result.Error)

Please investigate immediately.

Troubleshooting steps:
1. Check if the service is running: Get-Service CyberAI
2. Check logs: Get-Content C:\Users\Dell\Desktop\ai for cybersecuirty\cyber_ai_production\logs\*.log -Tail 50
3. Restart service: nssm restart CyberAI

This alert will not repeat for $AlertCooldownMinutes minutes.
"@
        Send-AlertEmail -Subject $subject -Body $body
    }
    
    Update-State -Status "DOWN"
    exit 1
}

exit 0
