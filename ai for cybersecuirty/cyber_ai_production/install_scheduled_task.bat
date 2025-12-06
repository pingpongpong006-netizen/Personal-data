@echo off
REM ============================================================
REM 🛡️ CYBER AI - WINDOWS TASK SCHEDULER SETUP
REM ============================================================
REM This script creates a Windows Scheduled Task to auto-start
REM Cyber AI server on system startup.
REM ============================================================

echo.
echo ╔════════════════════════════════════════════════════════════╗
echo ║     🛡️  CYBER AI - SCHEDULED TASK INSTALLER               ║
echo ╚════════════════════════════════════════════════════════════╝
echo.

set PROJECT_PATH=c:\Users\Dell\Desktop\ai for cybersecuirty\cyber_ai_production
set PYTHON_PATH=c:\Users\Dell\Desktop\ai for cybersecuirty\.venv\Scripts\python.exe
set TASK_NAME=CyberAI_AutoStart

REM Check for admin privileges
net session >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Please run this script as Administrator!
    echo Right-click and select "Run as administrator"
    pause
    exit /b 1
)

echo [INFO] Creating scheduled task: %TASK_NAME%

REM Delete existing task if exists
schtasks /delete /tn "%TASK_NAME%" /f >nul 2>&1

REM Create new scheduled task
schtasks /create /tn "%TASK_NAME%" ^
    /tr "\"%PYTHON_PATH%\" \"%PROJECT_PATH%\main.py\" --mode web" ^
    /sc onlogon ^
    /rl highest ^
    /f

if %errorlevel% equ 0 (
    echo.
    echo ✅ SUCCESS! Scheduled task created successfully!
    echo.
    echo Task Details:
    echo   Name: %TASK_NAME%
    echo   Trigger: On user logon
    echo   Action: Start Cyber AI server
    echo.
    echo To manage this task:
    echo   - Open Task Scheduler (taskschd.msc)
    echo   - Look for "%TASK_NAME%"
    echo.
    echo To remove this task:
    echo   schtasks /delete /tn "%TASK_NAME%" /f
    echo.
) else (
    echo.
    echo ❌ FAILED! Could not create scheduled task.
    echo Please check permissions and try again.
    echo.
)

pause
