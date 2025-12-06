@echo off
REM Cyber AI Production - Windows Launcher
REM Quick start script for Windows

echo ========================================
echo   CYBER AI - Production Launch
echo ========================================
echo.

cd /d "%~dp0"

REM Check if virtual environment exists
if not exist "..\.venv\Scripts\python.exe" (
    echo ERROR: Virtual environment not found!
    echo Please run from main project directory with .venv folder
    pause
    exit /b 1
)

REM Kill any existing Python processes to free port
echo Stopping existing Python processes...
taskkill /F /IM python.exe 2>nul

echo.
echo Starting Cyber AI in WEB mode...
echo Server will start on: http://127.0.0.1:5000
echo.
echo Press Ctrl+C to stop the server
echo ========================================
echo.

REM Start the application
"..\.venv\Scripts\python.exe" main.py --mode web --port 5000

pause
