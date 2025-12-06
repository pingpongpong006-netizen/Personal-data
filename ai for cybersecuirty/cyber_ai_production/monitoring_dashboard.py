"""
🛡️ CYBER AI - SIMPLE MONITORING DASHBOARD
==========================================
Real-time monitoring of Cyber AI server performance.
==========================================
"""

import requests
import time
import os
from datetime import datetime

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def get_server_status():
    """Get server status from API."""
    try:
        response = requests.get("http://127.0.0.1:5000/api/status", timeout=5)
        if response.status_code == 200:
            return response.json()
        return None
    except:
        return None

def format_uptime(seconds):
    """Format uptime in human-readable format."""
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    return f"{hours}h {minutes}m {secs}s"

def draw_dashboard():
    """Draw the monitoring dashboard."""
    clear_screen()
    
    status = get_server_status()
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    print("╔════════════════════════════════════════════════════════════════════╗")
    print("║          🛡️  CYBER AI - MONITORING DASHBOARD                      ║")
    print("╠════════════════════════════════════════════════════════════════════╣")
    print(f"║  Last Update: {now}                              ║")
    print("╠════════════════════════════════════════════════════════════════════╣")
    
    if status:
        uptime = format_uptime(status.get('uptime_seconds', 0))
        queries = status.get('total_queries', 0)
        version = status.get('version', 'N/A')
        server_status = status.get('status', 'unknown')
        
        # Status indicator
        if server_status == 'operational':
            status_icon = "🟢"
            status_text = "OPERATIONAL"
        else:
            status_icon = "🟡"
            status_text = server_status.upper()
        
        print(f"║                                                                    ║")
        print(f"║  Server Status: {status_icon} {status_text:<20}                       ║")
        print(f"║                                                                    ║")
        print(f"║  ┌─────────────────────────────────────────────────────────────┐   ║")
        print(f"║  │  Version      : {version:<20}                     │   ║")
        print(f"║  │  Uptime       : {uptime:<20}                     │   ║")
        print(f"║  │  Total Queries: {queries:<20}                     │   ║")
        print(f"║  │  RAG Enabled  : {'Yes':<20}                     │   ║")
        print(f"║  └─────────────────────────────────────────────────────────────┘   ║")
        print(f"║                                                                    ║")
        print(f"║  Available Modes:                                                  ║")
        print(f"║    • focused       • comprehensive    • creative                   ║")
        print(f"║    • predictive    • autonomous                                    ║")
        print(f"║                                                                    ║")
        
    else:
        print(f"║                                                                    ║")
        print(f"║  Server Status: 🔴 OFFLINE                                         ║")
        print(f"║                                                                    ║")
        print(f"║  ⚠️  Cannot connect to http://127.0.0.1:5000                        ║")
        print(f"║                                                                    ║")
        print(f"║  Troubleshooting:                                                  ║")
        print(f"║    1. Run: run_server.bat                                          ║")
        print(f"║    2. Check if port 5000 is available                              ║")
        print(f"║    3. Check Python virtual environment                             ║")
        print(f"║                                                                    ║")
    
    print("╠════════════════════════════════════════════════════════════════════╣")
    print("║  API Endpoints:                                                    ║")
    print("║    GET  http://127.0.0.1:5000/              Web Interface          ║")
    print("║    POST http://127.0.0.1:5000/api/query     Process Query          ║")
    print("║    GET  http://127.0.0.1:5000/api/status    System Status          ║")
    print("║    GET  http://127.0.0.1:5000/health        Health Check           ║")
    print("╠════════════════════════════════════════════════════════════════════╣")
    print("║  Press Ctrl+C to exit                                              ║")
    print("╚════════════════════════════════════════════════════════════════════╝")

def main():
    """Main monitoring loop."""
    print("🛡️ Starting Cyber AI Monitoring Dashboard...")
    print("Refreshing every 5 seconds...")
    time.sleep(2)
    
    try:
        while True:
            draw_dashboard()
            time.sleep(5)
    except KeyboardInterrupt:
        print("\n\n👋 Dashboard stopped. Goodbye!")

if __name__ == "__main__":
    main()
