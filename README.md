# Contact Information Web Scraper

A Python program that extracts phone numbers and email addresses from websites using web scraping techniques.

## Features

- Extracts phone numbers in various formats (US, UK, International)
- Extracts email addresses using regex patterns
- Supports multiple URL scraping with configurable delays
- **🌐 Web Interface**: Beautiful web-based interface accessible from any device on your network
- **📊 Real-time Progress**: Live progress tracking during scraping
- **📱 Mobile Friendly**: Responsive design works on all devices
- Saves results in CSV and JSON formats
- Provides detailed scraping summaries
- Handles errors gracefully
- Respectful scraping with delays between requests

## Installation

1. Install the required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### 🌐 Web Interface (Recommended)

**Option 1: Quick Start**
```bash
# Windows Command Prompt
start_web_app.bat

# Windows PowerShell
.\start_web_app.ps1
```

**Option 2: Manual Start**
```bash
python web_app.py
```

Then open your browser and visit:
- **Local access**: http://localhost:5000
- **Network access**: http://[YOUR-IP]:5000 (accessible from other devices on your network)

#### Web Interface Features:
- **🌐 Scrape URLs**: Enter multiple URLs and scrape them with real-time progress
- **📝 Test Text**: Test contact extraction on sample text
- **� Social Search**: Find social media profiles from phone numbers or emails
- **�📊 Results**: View detailed results with statistics
- **📥 Download**: Export results as CSV or JSON files

### 💻 Command Line Interface

#### Interactive Mode:
```bash
python interactive.py
```

#### Quick Demo:
```bash
python demo.py
```

#### Programmatic Usage:
```python
from scraptest import ContactScraper

# Create scraper instance
scraper = ContactScraper()

# Scrape a single URL
result = scraper.scrape_url('https://example.com/contact')

# Scrape multiple URLs
urls = ['https://example.com/contact', 'https://example.com/about']
results = scraper.scrape_multiple_urls(urls, delay=1.0)

# Print summary
scraper.print_summary(results)

# Save results
scraper.save_results_to_csv(results, 'contacts.csv')
scraper.save_results_to_json(results, 'contacts.json')
```

## Phone Number Formats Supported

- US Format: (123) 456-7890, 123-456-7890, 123.456.7890
- UK Format: +44 1234 567 890
- International: +1 123 456 7890
- Simple formats: 1234567890

## Email Format

- Standard email format: user@domain.com
- Supports various domains and subdomains

## Output Files

### CSV Format
- Contains columns: url, phone_numbers, email_addresses, status, error
- Multiple contacts separated by semicolons

### JSON Format
- Structured data with arrays for phones and emails
- Includes status and error information

## Important Notes

- Be respectful when scraping websites
- Check robots.txt and terms of service
- Use appropriate delays between requests
- Some websites may block scraping attempts
- Always verify extracted contact information

## Legal Disclaimer

This tool is for educational and legitimate business purposes only. Users are responsible for complying with website terms of service, robots.txt files, and applicable laws regarding web scraping.