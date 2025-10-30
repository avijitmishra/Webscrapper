# 📱 Social Media Search Feature

## Overview
The Social Media Search feature allows you to find social media profiles and online presence using phone numbers or email addresses. This tool generates search links for popular social media platforms and search engines.

## 🚀 How to Use

### 1. Access the Feature
- Open your web application: http://localhost:5000
- Click on the "📱 Social Search" tab

### 2. Enter Search Query
- **Phone Number**: Enter in any format (e.g., +1-555-123-4567, (555) 123-4567, 555.123.4567)
- **Email Address**: Enter complete email (e.g., user@domain.com)
- **Auto-detect**: Let the system determine if it's a phone or email

### 3. Get Results
- Click "🔍 Search Social Media"
- Browse generated search links
- Click on any platform card to open the search

## 🌐 Supported Platforms

### Social Media Platforms
- **📘 Facebook**: Search for profiles and pages
- **💼 LinkedIn**: Professional network search
- **🐦 Twitter/X**: Tweet and profile search
- **📸 Instagram**: Public profile search (limited)
- **🎵 TikTok**: Content and creator search
- **📺 YouTube**: Channel and video search
- **🔴 Reddit**: Discussion and user search
- **📌 Pinterest**: Pin and profile search

### Search Engines
- **🔍 Google**: Comprehensive web search
- **🔎 Bing**: Microsoft's search engine
- **🦆 DuckDuckGo**: Privacy-focused search

## 🎯 Search Strategies

### For Email Addresses
- Searches using the full email
- Extracts username for social media searches
- Looks for domain-related profiles
- Suggests username variations

### For Phone Numbers
- Searches with original formatting
- Tries different format variations
- Looks for business listings
- Suggests reverse lookup services

## ⚠️ Important Considerations

### Privacy & Ethics
- **Respect Privacy**: Only search for legitimate purposes
- **Legal Compliance**: Follow local laws and regulations
- **Platform Terms**: Respect each platform's terms of service
- **Consent**: Ensure you have permission to search for someone

### Limitations
- **Public Information Only**: Results depend on public availability
- **Login Required**: Some platforms require accounts to view profiles
- **Privacy Settings**: Private profiles won't appear in searches
- **False Positives**: Multiple people may share the same contact info

### Best Practices
1. **Verify Results**: Cross-reference multiple sources
2. **Be Respectful**: Don't spam or harass people
3. **Professional Use**: Focus on legitimate business purposes
4. **Data Protection**: Handle found information responsibly

## 🔧 Technical Details

### API Endpoint
- **Route**: `/api/social-search`
- **Method**: POST
- **Parameters**: 
  - `query`: Phone number or email address
  - `type`: auto/phone/email

### Response Format
```json
{
  "query": "user@example.com",
  "detected_type": "email",
  "social_media": [
    {
      "name": "Facebook",
      "url": "https://facebook.com/search/...",
      "icon": "📘",
      "description": "Search Facebook for profiles"
    }
  ],
  "search_engines": [...],
  "suggestions": [...]
}
```

## 🚨 Disclaimer

This tool is designed for:
- ✅ Legitimate business research
- ✅ Professional networking
- ✅ Security investigations (authorized)
- ✅ Academic research (ethical)

This tool should NOT be used for:
- ❌ Stalking or harassment
- ❌ Identity theft
- ❌ Unauthorized surveillance
- ❌ Spam or malicious activities

## 🆘 Support

If you encounter issues:
1. Check your internet connection
2. Verify the input format (phone/email)
3. Try different search variations
4. Check browser console for errors

## 🔄 Future Enhancements

Planned features:
- More social platforms
- Advanced search filters
- Result verification
- Export search reports
- Integration with contact scraper results

---

**Remember**: Use this tool responsibly and always respect others' privacy and platform terms of service.