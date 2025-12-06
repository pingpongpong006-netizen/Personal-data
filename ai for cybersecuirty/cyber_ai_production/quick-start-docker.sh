#!/bin/bash
# Quick Start Script for Docker Deployment
# Cybersecurity AI Production System

set -e

echo ""
echo "========================================"
echo "  CYBERSECURITY AI - DOCKER QUICK START"
echo "========================================"
echo ""

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ ERROR: Docker is not installed"
    echo "Please install Docker: https://docs.docker.com/get-docker/"
    exit 1
fi

echo "[1/5] Checking Docker installation..."
docker --version
echo ""

echo "[2/5] Building Docker image (this may take a few minutes)..."
docker compose -f docker-compose.dev.yml build
echo ""

echo "[3/5] Starting Cybersecurity AI..."
docker compose -f docker-compose.dev.yml up -d
echo ""

echo "[4/5] Waiting for application to start..."
sleep 15
echo ""

echo "[5/5] Checking health..."
if curl -f http://localhost:8000/health > /dev/null 2>&1; then
    echo ""
    echo "========================================"
    echo "  ✅ SUCCESS! Application is running"
    echo "========================================"
    echo ""
    echo "  App URL:     http://localhost:8000"
    echo "  Health:      http://localhost:8000/health"
    echo "  Metrics:     http://localhost:8000/metrics"
    echo ""
    echo "  View logs:   docker compose -f docker-compose.dev.yml logs -f"
    echo "  Stop:        docker compose -f docker-compose.dev.yml down"
    echo ""
    echo "  Test query:"
    echo "  curl -X POST http://localhost:8000/api/query -H 'Content-Type: application/json' -d '{\"query\":\"What is CVE-2021-44228?\"}'"
    echo ""
else
    echo "⚠️  WARNING: Health check failed. Container may still be starting."
    echo "Run: docker compose -f docker-compose.dev.yml logs -f"
    echo ""
fi

echo "Press Enter to view logs..."
read
docker compose -f docker-compose.dev.yml logs -f
