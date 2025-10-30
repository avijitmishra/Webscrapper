# Contact Scraper Web Interface Launcher
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host "         CONTACT SCRAPER WEB INTERFACE LAUNCHER" -ForegroundColor Yellow
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Starting the web application..." -ForegroundColor Green
Write-Host ""
Write-Host "The web interface will be available at:" -ForegroundColor White
Write-Host "  Local: http://localhost:5000" -ForegroundColor Yellow
Write-Host "  Network: http://[YOUR-IP]:5000" -ForegroundColor Yellow
Write-Host ""
Write-Host "Press Ctrl+C to stop the server" -ForegroundColor Red
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host ""

# Change to script directory
Set-Location $PSScriptRoot

# Start the web application
& "D:\WebScraper\.venv\Scripts\python.exe" web_app.py

Read-Host "Press Enter to exit"