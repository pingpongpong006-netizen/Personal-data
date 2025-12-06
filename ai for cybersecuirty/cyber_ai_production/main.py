#!/usr/bin/env python3
"""
Cyber AI Production - Main Entry Point

Usage:
    python main.py --mode web --port 5000
    python main.py --mode cli
"""

import os
import sys
import logging
import argparse
from pathlib import Path

# Add current directory to path
sys.path.insert(0, str(Path(__file__).parent))

from core import CyberAI


# Setup logging
def setup_logging():
    """Configure production logging"""
    logging.basicConfig(
        level=logging.INFO,
        format=' [%(asctime)s] %(levelname)-8s | %(name)-12s | %(message)s',
        datefmt='%H:%M:%S'
    )
    return logging.getLogger("CyberAI")


logger = setup_logging()


def run_cli_mode(ai: CyberAI):
    """
    Run in CLI mode for terminal interaction
    
    Args:
        ai: Cyber AI instance
    """
    print("\n" + "="*70)
    print("🛡️  CYBER AI - CYBERSECURITY INTELLIGENCE ASSISTANT")
    print("="*70)
    print(f"Version: {ai.VERSION}")
    print("Mode: CLI Interactive")
    print("\nCommands:")
    print("  - Ask any cybersecurity question")
    print("  - Type 'help' for capabilities")
    print("  - Type 'status' for system status")
    print("  - Type 'exit' or 'quit' to exit")
    print("="*70 + "\n")
    
    while True:
        try:
            query = input("\n🔹 Your Question: ").strip()
            
            if not query:
                continue
            
            if query.lower() in ['exit', 'quit', 'q']:
                print("\n👋 Goodbye! Stay secure!\n")
                break
            
            if query.lower() == 'help':
                caps = ai.get_capabilities()
                print("\n📋 CAPABILITIES:")
                print(f"  Version: {caps['version']}")
                print(f"  Modes: {', '.join(caps['modes'])}")
                print(f"\n  Topics Covered ({len(caps['topics'])}):")
                for topic in caps['topics']:
                    print(f"    • {topic}")
                continue
            
            if query.lower() == 'status':
                status = ai.get_status()
                print("\n📊 SYSTEM STATUS:")
                print(f"  Status: {status['status'].upper()}")
                print(f"  Version: {status['version']}")
                print(f"  Uptime: {status['uptime_seconds']:.0f}s")
                print(f"  Total Queries: {status['total_queries']}")
                print(f"  Available Modes: {', '.join(status['available_modes'])}")
                continue
            
            # Process query
            result = ai.process_query(query, mode="focused")
            
            print("\n🛡️ CYBER AI RESPONSE:")
            print("-" * 70)
            print(result['response'])
            print("-" * 70)
            print(f"⏱️  Processing time: {result['metadata']['processing_time']:.3f}s")
            
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye! Stay secure!\n")
            break
        except Exception as e:
            logger.error(f"Error: {e}", exc_info=True)
            print(f"\n❌ Error: {e}\n")


def run_web_mode(port: int = 5000, debug: bool = False):
    """
    Run in web mode with Flask API
    
    Args:
        port: Port number for Flask server
        debug: Enable debug mode
    """
    try:
        from api import create_app
    except ImportError as e:
        logger.error("Flask not installed. Install with: pip install flask")
        logger.error(f"Error: {e}")
        sys.exit(1)
    
    logger.info("Starting Cyber AI in WEB mode")
    logger.info(f"Creating Flask application on port {port}")
    
    app = create_app()
    
    print("\n" + "="*70)
    print("🛡️  CYBER AI - WEB SERVER STARTING")
    print("="*70)
    print(f"Version: {CyberAI.VERSION}")
    print(f"Mode: Web API + Interface")
    print(f"URL: http://127.0.0.1:{port}")
    print(f"API Endpoints:")
    print(f"  • GET  /              - Web interface")
    print(f"  • POST /api/query     - Process query")
    print(f"  • GET  /api/status    - System status")
    print(f"  • GET  /api/capabilities - AI capabilities")
    print(f"  • GET  /health        - Health check")
    print("\n💡 Press Ctrl+C to stop")
    print("="*70 + "\n")
    
    app.run(
        host='0.0.0.0',
        port=port,
        debug=debug,
        use_reloader=False
    )


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description="Cyber AI - Production Cybersecurity Intelligence Assistant"
    )
    
    parser.add_argument(
        '--mode',
        type=str,
        choices=['web', 'cli'],
        default='web',
        help='Operation mode: web (Flask API) or cli (terminal)'
    )
    
    parser.add_argument(
        '--port',
        type=int,
        default=5000,
        help='Port for web mode (default: 5000)'
    )
    
    parser.add_argument(
        '--debug',
        action='store_true',
        help='Enable debug mode'
    )
    
    args = parser.parse_args()
    
    try:
        if args.mode == 'web':
            run_web_mode(port=args.port, debug=args.debug)
        else:  # cli
            ai = CyberAI()
            run_cli_mode(ai)
    except KeyboardInterrupt:
        logger.info("Shutdown requested")
        print("\n👋 Cyber AI shutting down. Stay secure!\n")
    except Exception as e:
        logger.error(f"Fatal error: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
