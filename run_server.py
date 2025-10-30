#!/usr/bin/env python3
"""
Flask Server with Port Auto-Detection
"""

import os
import sys
import time
import socket
import webbrowser
import threading

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def find_free_port():
    """Find a free port to use"""
    for port in [8080, 8081, 8082, 5000, 5001]:
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.bind(('127.0.0.1', port))
                return port
        except OSError:
            continue
    return None

def open_browser(port):
    """Open browser after a short delay"""
    time.sleep(2)
    try:
        webbrowser.open(f'http://localhost:{port}')
    except Exception:
        pass

def main():
    """Run the Flask server"""
    try:
        from web_app import app
    except ImportError as e:
        print(f"❌ Error importing web_app: {e}")
        return 1
    
    # Find free port
    port = find_free_port()
    if not port:
        print("❌ No free ports available!")
        return 1
    
    print("=" * 60)
    print("🚀 Contact Scraper - Auto-Port Server")
    print("=" * 60)
    print()
    print(f"🌐 Server starting on port {port}")
    print(f"   • http://localhost:{port}")
    print(f"   • http://127.0.0.1:{port}")
    print()
    print("🛑 Press Ctrl+C to stop")
    print("=" * 60)
    
    # Configure Flask
    app.config.update({
        'DEBUG': False,
        'TESTING': False,
        'THREADED': True
    })
    
    # Start browser in background
    browser_thread = threading.Thread(target=open_browser, args=(port,))
    browser_thread.daemon = True
    browser_thread.start()
    
    try:
        # Run Flask server
        app.run(
            host='127.0.0.1',
            port=port,
            debug=False,
            threaded=True,
            use_reloader=False
        )
        return 0
    except KeyboardInterrupt:
        print("\n\n🛑 Server stopped")
        return 0
    except OSError as e:
        print(f"\n❌ Server error: {e}")
        return 1

if __name__ == '__main__':
    sys.exit(main())