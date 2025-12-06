#!/bin/bash
# Cyber AI Production - Linux/Mac Launcher

echo "========================================"
echo "  CYBER AI - Production Launch"
echo "========================================"
echo ""

cd "$(dirname "$0")/.."

# Check if virtual environment exists
if [ ! -f "../.venv/bin/python" ]; then
    echo "ERROR: Virtual environment not found!"
    echo "Please run from main project directory with .venv folder"
    exit 1
fi

echo "Starting Cyber AI in WEB mode..."
echo "Server will start on: http://127.0.0.1:5000"
echo ""
echo "Press Ctrl+C to stop the server"
echo "========================================"
echo ""

# Start the application
../.venv/bin/python main.py --mode web --port 5000
