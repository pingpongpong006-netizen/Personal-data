@echo off
REM Quick Start Script for Docker Deployment
REM Cybersecurity AI Production System

echo.
echo ========================================
echo   CYBERSECURITY AI - DOCKER QUICK START
echo ========================================
echo.

REM Check if Docker is installed
docker --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Docker is not installed or not in PATH
    echo Please install Docker Desktop: https://www.docker.com/products/docker-desktop
    pause
    exit /b 1
)

echo [1/5] Checking Docker installation...
docker --version
echo.

echo [2/5] Building Docker image (this may take a few minutes)...
docker compose -f docker-compose.dev.yml build
if %errorlevel% neq 0 (
    echo ERROR: Docker build failed
    pause
    exit /b 1
)
echo.

echo [3/5] Starting Cybersecurity AI...
docker compose -f docker-compose.dev.yml up -d
if %errorlevel% neq 0 (
    echo ERROR: Failed to start container
    pause
    exit /b 1
)
echo.

echo [4/5] Waiting for application to start...
timeout /t 15 /nobreak >nul
echo.

echo [5/5] Checking health...
curl -f http://localhost:8000/health >nul 2>&1
if %errorlevel% equ 0 (
    echo.
    echo ========================================
    echo   SUCCESS! Application is running
    echo ========================================
    echo.
    echo   App URL:     http://localhost:8000
    echo   Health:      http://localhost:8000/health
    echo   Metrics:     http://localhost:8000/metrics
    echo.
    echo   View logs:   docker compose -f docker-compose.dev.yml logs -f
    echo   Stop:        docker compose -f docker-compose.dev.yml down
    echo.
    echo   Test query:
    echo   curl -X POST http://localhost:8000/api/query -H "Content-Type: application/json" -d "{\"query\":\"What is CVE-2021-44228?\"}"
    echo.
) else (
    echo WARNING: Health check failed. Container may still be starting.
    echo Run: docker compose -f docker-compose.dev.yml logs -f
    echo.
)

echo Press any key to view logs...
pause >nul
docker compose -f docker-compose.dev.yml logs -f
