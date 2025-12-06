@echo off
REM ============================================================
REM 🛡️ CYBER AI - PRODUCTION STARTUP SCRIPT
REM ============================================================
REM Activates virtual environment and starts the server
REM ============================================================

echo.
echo ╔════════════════════════════════════════════════════════════╗
echo ║     🛡️  CYBER AI - STARTING SERVER                        ║
echo ╚════════════════════════════════════════════════════════════╝
echo.

cd /d "C:\Users\Dell\Desktop\ai for cybersecuirty\cyber_ai_production"

REM Activate virtual environment
call "C:\Users\Dell\Desktop\ai for cybersecuirty\.venv\Scripts\activate.bat"

echo [INFO] Virtual environment activated
echo [INFO] Starting Cyber AI server...
echo.
echo    Server URL: http://127.0.0.1:5000
echo    API Docs:   http://127.0.0.1:5000/api/status
echo.
echo    Press Ctrl+C to stop
echo.
echo ════════════════════════════════════════════════════════════
echo.

python main.py --mode web

pause
