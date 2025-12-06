# ============================================================
# 🛡️ CYBER AI - BACKUP SCRIPT
# ============================================================
# Creates timestamped backups of:
# - FAISS vector index
# - Configuration files
# - Logs (archived)
# ============================================================

param(
    [string]$BackupRoot = "D:\backups\cyber_ai",
    [switch]$CompressOnly,
    [switch]$IncludeLogs
)

$ProjectPath = "C:\Users\Dell\Desktop\ai for cybersecuirty\cyber_ai_production"
$Timestamp = Get-Date -Format "yyyy-MM-dd_HHmmss"
$BackupDir = Join-Path $BackupRoot $Timestamp

function Write-Log {
    param([string]$Message, [string]$Level = "INFO")
    $ts = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
    $color = switch ($Level) {
        "INFO" { "Cyan" }
        "WARN" { "Yellow" }
        "ERROR" { "Red" }
        "SUCCESS" { "Green" }
        default { "White" }
    }
    Write-Host "[$ts] [$Level] $Message" -ForegroundColor $color
}

# Create backup directory
Write-Log "Creating backup directory: $BackupDir"
New-Item -ItemType Directory -Force -Path $BackupDir | Out-Null

# Backup FAISS index
$faissPath = Join-Path $ProjectPath "rag\faiss_index"
if (Test-Path $faissPath) {
    Write-Log "Backing up FAISS vector index..."
    $faissBackup = Join-Path $BackupDir "faiss_index"
    Copy-Item -Path $faissPath -Destination $faissBackup -Recurse
    Write-Log "FAISS index backed up" "SUCCESS"
} else {
    Write-Log "FAISS index not found at $faissPath" "WARN"
}

# Backup RAG data
$ragDataPath = Join-Path $ProjectPath "rag\data"
if (Test-Path $ragDataPath) {
    Write-Log "Backing up RAG data files..."
    $ragBackup = Join-Path $BackupDir "rag_data"
    Copy-Item -Path $ragDataPath -Destination $ragBackup -Recurse
    Write-Log "RAG data backed up" "SUCCESS"
}

# Backup config (excluding secrets)
$configPath = Join-Path $ProjectPath "config"
if (Test-Path $configPath) {
    Write-Log "Backing up configuration..."
    $configBackup = Join-Path $BackupDir "config"
    New-Item -ItemType Directory -Force -Path $configBackup | Out-Null
    
    # Copy all except api_keys.json
    Get-ChildItem $configPath -File | Where-Object { $_.Name -ne "api_keys.json" } | ForEach-Object {
        Copy-Item $_.FullName -Destination $configBackup
    }
    Write-Log "Config backed up (api_keys.json excluded)" "SUCCESS"
}

# Backup logs (optional, archived)
if ($IncludeLogs) {
    $logsPath = Join-Path $ProjectPath "logs"
    if (Test-Path $logsPath) {
        Write-Log "Backing up logs..."
        $logsBackup = Join-Path $BackupDir "logs"
        Copy-Item -Path $logsPath -Destination $logsBackup -Recurse
        Write-Log "Logs backed up" "SUCCESS"
    }
}

# Create compressed archive
$zipPath = "$BackupDir.zip"
Write-Log "Creating compressed archive: $zipPath"
Compress-Archive -Path $BackupDir -DestinationPath $zipPath -CompressionLevel Optimal

# Remove uncompressed backup folder
Remove-Item -Path $BackupDir -Recurse -Force
Write-Log "Backup completed: $zipPath" "SUCCESS"

# Cleanup old backups (keep last 7)
$allBackups = Get-ChildItem $BackupRoot -Filter "*.zip" | Sort-Object CreationTime -Descending
if ($allBackups.Count -gt 7) {
    Write-Log "Cleaning up old backups (keeping last 7)..."
    $allBackups | Select-Object -Skip 7 | ForEach-Object {
        Remove-Item $_.FullName -Force
        Write-Log "Deleted old backup: $($_.Name)" "INFO"
    }
}

# Summary
$zipSize = (Get-Item $zipPath).Length / 1MB
Write-Log "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
Write-Log "Backup Summary:"
Write-Log "  Location: $zipPath"
Write-Log "  Size: $([math]::Round($zipSize, 2)) MB"
Write-Log "  Timestamp: $Timestamp"
Write-Log "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
