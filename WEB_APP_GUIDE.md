# 🌐 Contact Scraper Web Application

## 🚀 Quick Start

Your web application is now running! Here's how to access it:

### 🔗 Access URLs
- **Local Machine**: http://localhost:5000
- **Your Network**: http://192.168.2.209:5000
- **From Mobile/Other Devices**: Use your network IP address

### 📱 Features Available

#### 1. 🌐 Web Scraping Tab
- Enter multiple URLs (one per line)
- Set delay between requests
- Real-time progress tracking
- Live status updates

#### 2. 📝 Text Testing Tab
- Paste any text to extract contacts
- Instant results without web scraping
- Perfect for testing regex patterns

#### 3. � Social Media Search Tab
- Search for social media profiles using phone/email
- Generate search links for 8+ social platforms
- Includes search engines and tips
- Responsible usage guidelines

#### 4. �📊 Results Tab
- View all scraping results
- Download as CSV or JSON
- Statistics dashboard
- Success rate tracking

### 🎯 How to Use

1. **Start the Web App** (already running):
   ```
   Double-click: start_web_app.bat (Windows)
   Or run: python web_app.py
   ```

2. **Access from Browser**:
   - Open any web browser
   - Visit: http://localhost:5000

3. **Access from Other Devices**:
   - Make sure devices are on same WiFi network
   - Visit: http://192.168.2.209:5000

### 📂 Project Files

```
WebScraper/
├── 🌐 web_app.py              # Flask web application
├── 📄 scraptest.py            # Core scraper logic
├── 🎮 interactive.py          # Command-line interface
├── 📋 demo.py                 # Demo script
├── 🧪 test_local.py           # Local file testing
├── 📊 start_web_app.bat       # Windows launcher
├── 📊 start_web_app.ps1       # PowerShell launcher
├── 📖 README.md               # Documentation
├── 📦 requirements.txt        # Dependencies
├── 🎨 templates/index.html    # Web interface
└── 📁 sample_contact.html     # Test HTML file
```

### 🔧 Technical Details

- **Framework**: Flask (Python web framework)
- **Frontend**: Pure HTML/CSS/JavaScript
- **Responsive**: Works on desktop, tablet, mobile
- **Real-time**: AJAX updates for progress tracking
- **Export**: CSV and JSON download options

### 🛡️ Security & Ethics

- **Rate Limiting**: Built-in delays between requests
- **Respectful Scraping**: Follows web scraping best practices
- **Local Network Only**: Accessible only on your network
- **No Data Storage**: Results are temporary (session-based)

### 🐛 Troubleshooting

**Can't access from other devices?**
- Check Windows Firewall settings
- Ensure devices are on same network
- Try using the IP address shown in terminal

**Web page won't load?**
- Make sure web_app.py is running
- Check if port 5000 is available
- Restart the application if needed

### 🎉 You're All Set!

Your contact scraper is now running as a professional web application! You can:
- ✅ Access it from any device on your network
- ✅ Scrape multiple websites simultaneously
- ✅ Get real-time progress updates
- ✅ Export results in multiple formats
- ✅ Test contact extraction on any text

Enjoy scraping responsibly! 🚀