@echo off
REM ============================================================
REM 🛡️ CYBER AI - NSSM SERVICE INSTALLER
REM ============================================================
REM Installs Cyber AI as a Windows Service using NSSM
REM 
REM Prerequisites:
REM   1. Download NSSM from https://nssm.cc/download
REM   2. Extract and add nssm.exe to PATH or place in this folder
REM ============================================================

setlocal

set SERVICE_NAME=CyberAI
set PYTHON_PATH=C:\Users\Dell\Desktop\ai for cybersecuirty\.venv\Scripts\python.exe
set PROJECT_PATH=C:\Users\Dell\Desktop\ai for cybersecuirty\cyber_ai_production
set MAIN_SCRIPT=%PROJECT_PATH%\main.py
set LOG_PATH=%PROJECT_PATH%\logs

REM Check for admin privileges
net session >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Please run this script as Administrator!
    echo Right-click and select "Run as administrator"
    pause
    exit /b 1
)

REM Check if NSSM exists
where nssm >nul 2>&1
if %errorlevel% neq 0 (
    if exist "%~dp0nssm.exe" (
        set NSSM=%~dp0nssm.exe
    ) else (
        echo [ERROR] NSSM not found!
        echo.
        echo Please download NSSM from https://nssm.cc/download
        echo and either:
        echo   1. Add nssm.exe to your PATH
        echo   2. Place nssm.exe in this folder
        echo.
        pause
        exit /b 1
    )
) else (
    set NSSM=nssm
)

echo.
echo ╔════════════════════════════════════════════════════════════╗
echo ║     🛡️  CYBER AI - WINDOWS SERVICE INSTALLER              ║
echo ╚════════════════════════════════════════════════════════════╝
echo.

REM Stop and remove existing service
echo [INFO] Checking for existing service...
%NSSM% status %SERVICE_NAME% >nul 2>&1
if %errorlevel% equ 0 (
    echo [INFO] Stopping existing service...
    %NSSM% stop %SERVICE_NAME% >nul 2>&1
    echo [INFO] Removing existing service...
    %NSSM% remove %SERVICE_NAME% confirm >nul 2>&1
)

REM Create logs directory
if not exist "%LOG_PATH%" mkdir "%LOG_PATH%"

REM Install service
echo [INFO] Installing service: %SERVICE_NAME%
%NSSM% install %SERVICE_NAME% "%PYTHON_PATH%"

REM Configure service parameters
echo [INFO] Configuring service parameters...
%NSSM% set %SERVICE_NAME% AppParameters "%MAIN_SCRIPT% --mode web"
%NSSM% set %SERVICE_NAME% AppDirectory "%PROJECT_PATH%"
%NSSM% set %SERVICE_NAME% DisplayName "Cyber AI - Cybersecurity Intelligence"
%NSSM% set %SERVICE_NAME% Description "Production Cybersecurity AI Assistant with RAG and Threat Intelligence"
%NSSM% set %SERVICE_NAME% Start SERVICE_AUTO_START
%NSSM% set %SERVICE_NAME% AppStdout "%LOG_PATH%\service_stdout.log"
%NSSM% set %SERVICE_NAME% AppStderr "%LOG_PATH%\service_stderr.log"
%NSSM% set %SERVICE_NAME% AppRotateFiles 1
%NSSM% set %SERVICE_NAME% AppRotateBytes 10485760
%NSSM% set %SERVICE_NAME% AppRotateOnline 1

REM Configure restart on failure
%NSSM% set %SERVICE_NAME% AppRestartDelay 10000

echo.
echo [SUCCESS] Service installed successfully!
echo.
echo Service Details:
echo   Name: %SERVICE_NAME%
echo   Display: Cyber AI - Cybersecurity Intelligence
echo   Startup: Automatic
echo   Logs: %LOG_PATH%
echo.
echo Commands:
echo   Start:   nssm start %SERVICE_NAME%
echo   Stop:    nssm stop %SERVICE_NAME%
echo   Restart: nssm restart %SERVICE_NAME%
echo   Status:  nssm status %SERVICE_NAME%
echo   Remove:  nssm remove %SERVICE_NAME% confirm
echo.

REM Ask to start service now
set /p START_NOW="Start service now? (Y/N): "
if /i "%START_NOW%"=="Y" (
    echo [INFO] Starting service...
    %NSSM% start %SERVICE_NAME%
    timeout /t 5 >nul
    %NSSM% status %SERVICE_NAME%
)

echo.
pause
