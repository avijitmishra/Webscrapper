#!/usr/bin/env python3
"""
Simple Flask Server Launcher with better error handling
"""

import os
import sys
import time
import webbrowser
import threading

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def open_browser():
    """Open browser after a short delay"""
    time.sleep(3)  # Longer delay for server to fully start
    try:
        webbrowser.open('http://localhost:8080')
    except Exception as e:
        print(f"Could not open browser: {e}")

def main():
    """Run the Flask server"""
    try:
        from web_app import app
    except ImportError as e:
        print(f"❌ Error importing web_app: {e}")
        return 1
    
    print("=" * 60)
    print("🚀 Contact Scraper - Flask Server")
    print("=" * 60)
    print()
    print("🌐 Server will be available at:")
    print("   • http://localhost:8080")
    print("   • http://127.0.0.1:8080")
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
    browser_thread = threading.Thread(target=open_browser)
    browser_thread.daemon = True
    browser_thread.start()
    
    try:
        # Run Flask server
        app.run(
            host='127.0.0.1',  # Only local access for better reliability
            port=8080,
            debug=False,
            threaded=True,
            use_reloader=False
        )
    except KeyboardInterrupt:
        print("\n\n🛑 Server stopped")
    except OSError as e:
        if "Address already in use" in str(e):
            print(f"\n❌ Port 8080 is already in use!")
            print("Try closing any existing servers or use a different port.")
        else:
            print(f"\n❌ Server error: {e}")
        return 1
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        return 1
    
    return 0

if __name__ == '__main__':
    sys.exit(main())