@echo off
echo ============================================================
echo          CONTACT SCRAPER WEB INTERFACE LAUNCHER
echo ============================================================
echo.
echo Starting the web application...
echo.
echo The web interface will be available at:
echo   Local: http://localhost:5000
echo   Network: http://[YOUR-IP]:5000
echo.
echo Press Ctrl+C to stop the server
echo ============================================================
echo.

cd /d "%~dp0"
D:\WebScraper\.venv\Scripts\python.exe web_app.py

pause