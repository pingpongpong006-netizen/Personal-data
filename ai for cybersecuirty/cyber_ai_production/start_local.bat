@echo off
title Cyber AI - Local Server
color 0A
cls

echo ========================================
echo    CYBERSECURITY AI - LOCAL MODE
echo ========================================
echo.

cd /d "%~dp0"

echo [Step 1/3] Checking Python environment...
if exist "..\\.venv\\Scripts\\python.exe" (
    echo    Virtual environment found
    set PYTHON_EXE=..\\.venv\\Scripts\\python.exe
    call "..\\.venv\\Scripts\\activate.bat"
) else (
    echo    Using system Python
    set PYTHON_EXE=python
)

echo.
echo [Step 2/3] Building RAG knowledge base...
"%PYTHON_EXE%" build_rag.py --rebuild
if errorlevel 1 (
    echo    RAG build skipped - continuing without RAG
)

echo.
echo [Step 3/3] Starting AI Server...
echo.
echo ========================================
echo   SERVER RUNNING:
echo   http://localhost:8000
echo.
echo   ENDPOINTS:
echo   /health  - Health check
echo   /query   - Ask questions
echo   /metrics - System stats
echo.
echo   Press Ctrl+C to stop
echo ========================================
echo.

"%PYTHON_EXE%" main.py --mode web --port 8000

pause
