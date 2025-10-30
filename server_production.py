#!/usr/bin/env python3
"""
Production Web Scraper Server
Runs the web scraper application using Flask with production settings
"""

import os
import sys
import webbrowser
import threading
import time

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from web_app import app
except ImportError as e:
    print(f"❌ Error importing web_app: {e}")
    print("Make sure web_app.py is in the same directory")
    sys.exit(1)

def open_browser():
    """Open browser after a short delay"""
    time.sleep(2)
    webbrowser.open('http://localhost:8080')

def main():
    """Run the production server"""
    print("=" * 60)
    print("🚀 Contact Scraper - Production Server")
    print("=" * 60)
    print()
    
    # Configure Flask for production
    app.config['DEBUG'] = False
    app.config['ENV'] = 'production'
    app.config['THREADED'] = True
    
    print("📡 Server Configuration:")
    print("   • Host: 0.0.0.0 (accessible from network)")
    print("   • Port: 8080")
    print("   • Server: Flask (Production Mode)")
    print("   • Debug: Disabled")
    print("   • Threading: Enabled")
    print()
    
    print("🌐 Access URLs:")
    print("   • Local:   http://localhost:8080")
    print("   • Network: http://[your-ip]:8080")
    print()
    
    print("📱 Features Available:")
    print("   • 🔍 Web Scraping for Phone/Email")
    print("   • 🧪 Text Testing Tool")
    print("   • 📱 Social Media Search")
    print("   • 📊 Results Export (CSV/JSON)")
    print()
    
    print("🛑 Press Ctrl+C to stop the server")
    print("=" * 60)
    
    # Open browser in background
    browser_thread = threading.Thread(target=open_browser)
    browser_thread.daemon = True
    browser_thread.start()
    
    try:
        # Run production server with Flask
        app.run(
            host='0.0.0.0', 
            port=8080, 
            debug=False, 
            threaded=True,
            use_reloader=False
        )
    except KeyboardInterrupt:
        print("\n\n🛑 Server stopped by user")
    except OSError as e:
        print(f"\n❌ Server error (port may be in use): {e}")
        return 1
    
    return 0

if __name__ == '__main__':
    sys.exit(main())