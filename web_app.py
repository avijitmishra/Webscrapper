"""
Flask Web Application for Contact Information Web Scraper
Provides a web interface to run the scraper and view results
"""

from flask import Flask, render_template, request, jsonify, send_file
from flask_cors import CORS
from scraptest import ContactScraper
import json
import os
import time
from datetime import datetime
import threading

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Global variables to store scraping results
scraping_results = []
scraping_status = {"is_running": False, "progress": 0, "total": 0, "current_url": ""}

@app.route('/')
def index():
    """Main page"""
    return render_template('index.html')

@app.route('/favicon.ico')
def favicon():
    """Serve a simple favicon to avoid 404 errors"""
    return '', 204

@app.route('/api/scrape', methods=['POST'])
def scrape_urls():
    """API endpoint to start scraping"""
    global scraping_results, scraping_status
    
    data = request.json
    urls = data.get('urls', [])
    delay = float(data.get('delay', 1.0))
    
    if not urls:
        return jsonify({"error": "No URLs provided"}), 400
    
    if scraping_status["is_running"]:
        return jsonify({"error": "Scraping is already in progress"}), 400
    
    # Validate and clean URLs
    valid_urls = []
    invalid_urls = []
    
    for url in urls:
        url = url.strip()
        if not url:
            continue
            
        # Add protocol if missing
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
        
        # Basic URL validation
        try:
            from urllib.parse import urlparse
            parsed = urlparse(url)
            if parsed.netloc and parsed.scheme in ['http', 'https']:
                # Check if it looks like a valid domain
                if '.' in parsed.netloc or parsed.netloc in ['localhost']:
                    valid_urls.append(url)
                else:
                    invalid_urls.append(url)
            else:
                invalid_urls.append(url)
        except:
            invalid_urls.append(url)
    
    if not valid_urls:
        return jsonify({
            "error": "No valid URLs provided", 
            "invalid_urls": invalid_urls,
            "suggestion": "Please enter valid URLs like: https://example.com or example.com"
        }), 400
    
    # Start scraping in a separate thread
    thread = threading.Thread(target=perform_scraping, args=(valid_urls, delay))
    thread.start()
    
    response_data = {
        "message": "Scraping started", 
        "total_urls": len(valid_urls),
        "valid_urls": len(valid_urls)
    }
    
    if invalid_urls:
        response_data["warning"] = f"Skipped {len(invalid_urls)} invalid URLs"
        response_data["invalid_urls"] = invalid_urls
    
    return jsonify(response_data)

@app.route('/api/status')
def get_status():
    """Get current scraping status"""
    return jsonify(scraping_status)

@app.route('/api/results')
def get_results():
    """Get scraping results"""
    return jsonify(scraping_results)

@app.route('/api/social-search', methods=['POST'])
def social_search():
    """Search for social media handles from phone numbers or emails"""
    data = request.json
    query = data.get('query', '').strip()
    search_type = data.get('type', 'auto')  # auto, phone, email
    
    if not query:
        return jsonify({"error": "No search query provided"}), 400
    
    try:
        # Import additional modules for social media search
        import re
        from urllib.parse import quote_plus
        
        results = {
            "query": query,
            "type": search_type,
            "social_media": [],
            "search_engines": [],
            "suggestions": []
        }
        
        # Determine search type if auto
        if search_type == 'auto':
            email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
            phone_pattern = r'[\+]?[1-9]?[\d\s\-\(\)\.]{10,}'
            
            if re.match(email_pattern, query):
                search_type = 'email'
            elif re.match(phone_pattern, query.replace(' ', '').replace('-', '').replace('(', '').replace(')', '')):
                search_type = 'phone'
            else:
                search_type = 'unknown'
        
        results["detected_type"] = search_type
        
        # URL encode the query for safe use in URLs
        encoded_query = quote_plus(query)
        
        # Generate social media search URLs
        if search_type in ['email', 'phone', 'unknown']:
            social_platforms = [
                {
                    "name": "Facebook",
                    "url": f"https://www.facebook.com/search/people/?q={encoded_query}",
                    "icon": "📘",
                    "description": "Search Facebook for profiles"
                },
                {
                    "name": "LinkedIn",
                    "url": f"https://www.linkedin.com/search/results/people/?keywords={encoded_query}",
                    "icon": "💼",
                    "description": "Search LinkedIn professional profiles"
                },
                {
                    "name": "Twitter/X",
                    "url": f"https://twitter.com/search?q={encoded_query}",
                    "icon": "🐦",
                    "description": "Search Twitter/X for mentions"
                },
                {
                    "name": "Instagram",
                    "url": f"https://www.instagram.com/explore/tags/{query.replace('@', '').replace('.', '').replace(' ', '').replace('-', '')}/",
                    "icon": "📸",
                    "description": "Search Instagram (limited by privacy)"
                },
                {
                    "name": "TikTok",
                    "url": f"https://www.tiktok.com/search?q={encoded_query}",
                    "icon": "🎵",
                    "description": "Search TikTok for content"
                },
                {
                    "name": "YouTube",
                    "url": f"https://www.youtube.com/results?search_query={encoded_query}",
                    "icon": "📺",
                    "description": "Search YouTube for videos/channels"
                },
                {
                    "name": "Reddit",
                    "url": f"https://www.reddit.com/search/?q={encoded_query}",
                    "icon": "🔴",
                    "description": "Search Reddit discussions"
                },
                {
                    "name": "Pinterest",
                    "url": f"https://www.pinterest.com/search/pins/?q={encoded_query}",
                    "icon": "📌",
                    "description": "Search Pinterest pins"
                }
            ]
            
            results["social_media"] = social_platforms
            
            # Generate search engine URLs for deeper investigation
            search_engines = [
                {
                    "name": "Google",
                    "url": f"https://www.google.com/search?q=\"{encoded_query}\"",
                    "icon": "🔍",
                    "description": "Google search with exact match"
                },
                {
                    "name": "Bing",
                    "url": f"https://www.bing.com/search?q=\"{encoded_query}\"",
                    "icon": "🔎",
                    "description": "Bing search with exact match"
                },
                {
                    "name": "DuckDuckGo",
                    "url": f"https://duckduckgo.com/?q=\"{encoded_query}\"",
                    "icon": "🦆",
                    "description": "Privacy-focused search"
                }
            ]
            
            results["search_engines"] = search_engines
            
            # Generate specific suggestions based on type
            if search_type == 'email':
                username = query.split('@')[0]
                domain = query.split('@')[1] if '@' in query else ''
                
                suggestions = [
                    f"Try searching for username: {username}",
                    f"Look for profiles with domain: {domain}",
                    f"Search for variations: {username}.{domain.split('.')[0] if '.' in domain else domain}",
                    f"Check professional networks with: {username}"
                ]
            elif search_type == 'phone':
                clean_phone = re.sub(r'[^\d]', '', query)
                suggestions = [
                    f"Search with formatted number: {query}",
                    f"Try with country code: +1{clean_phone}" if not clean_phone.startswith('1') else f"Try without country code: {clean_phone[1:]}",
                    f"Look for business listings with this number",
                    f"Check reverse phone lookup services"
                ]
            else:
                suggestions = [
                    "Verify if this is a phone number or email",
                    "Try adding proper formatting",
                    "Search as general text across platforms"
                ]
            
            results["suggestions"] = suggestions
        
        return jsonify(results)
        
    except Exception as e:
        return jsonify({"error": f"Search failed: {str(e)}"}), 500

@app.route('/api/test-text', methods=['POST'])
def test_text():
    """Test text parsing for contacts"""
    data = request.json
    text = data.get('text', '')
    
    if not text:
        return jsonify({"error": "No text provided"}), 400
    
    scraper = ContactScraper()
    phones = list(scraper.find_phone_numbers(text))
    emails = list(scraper.find_emails(text))
    
    return jsonify({
        "phones": phones,
        "emails": emails,
        "phone_count": len(phones),
        "email_count": len(emails)
    })

@app.route('/api/download/<format>')
def download_results(format):
    """Download results in specified format"""
    if not scraping_results:
        return jsonify({"error": "No results to download"}), 400
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    if format == 'csv':
        filename = f"scrape_results_{timestamp}.csv"
        scraper = ContactScraper()
        scraper.save_results_to_csv(scraping_results, filename)
        return send_file(filename, as_attachment=True, download_name=filename)
    
    elif format == 'json':
        filename = f"scrape_results_{timestamp}.json"
        # Convert sets to lists for JSON serialization
        json_results = []
        for result in scraping_results:
            json_result = result.copy()
            json_result['phones'] = list(result['phones'])
            json_result['emails'] = list(result['emails'])
            json_results.append(json_result)
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(json_results, f, indent=2, ensure_ascii=False)
        
        return send_file(filename, as_attachment=True, download_name=filename)
    
    else:
        return jsonify({"error": "Invalid format"}), 400

def perform_scraping(urls, delay):
    """Perform scraping in background thread"""
    global scraping_results, scraping_status
    
    scraping_status["is_running"] = True
    scraping_status["progress"] = 0
    scraping_status["total"] = len(urls)
    scraping_results = []
    
    scraper = ContactScraper()
    
    for i, url in enumerate(urls):
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
        
        scraping_status["current_url"] = url
        scraping_status["progress"] = i
        
        result = scraper.scrape_url(url)
        # Convert sets to lists for JSON serialization
        result_json = result.copy()
        result_json['phones'] = list(result['phones'])
        result_json['emails'] = list(result['emails'])
        scraping_results.append(result_json)
        
        if i < len(urls) - 1:
            time.sleep(delay)
    
    scraping_status["is_running"] = False
    scraping_status["progress"] = len(urls)
    scraping_status["current_url"] = ""

if __name__ == '__main__':
    # Get local IP address
    import socket
    hostname = socket.gethostname()
    local_ip = socket.gethostbyname(hostname)
    
    print("=" * 60)
    print("         CONTACT SCRAPER WEB INTERFACE")
    print("=" * 60)
    print(f"🌐 Local access: http://localhost:5000")
    print(f"🌐 Network access: http://{local_ip}:5000")
    print("=" * 60)
    print("📱 You can access this from any device on your network!")
    print("📋 Features:")
    print("   - Web-based scraping interface")
    print("   - Real-time progress tracking")
    print("   - Text testing capabilities")
    print("   - Download results as CSV/JSON")
    print("=" * 60)
    
    app.run(host='0.0.0.0', port=5000, debug=True, use_reloader=False)