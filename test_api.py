#!/usr/bin/env python3
"""
Quick test to verify the social media search API is working
"""

import requests
import json

def test_social_search_api():
    """Test the social media search API endpoint"""
    url = "http://127.0.0.1:8080/api/social-search"
    
    test_data = {
        "query": "9891897915",
        "type": "auto"
    }
    
    print("🧪 Testing Social Media Search API")
    print("=" * 50)
    print(f"URL: {url}")
    print(f"Data: {test_data}")
    print()
    
    try:
        response = requests.post(url, json=test_data, timeout=10)
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print("✅ API Response:")
            print(f"   • Query: {data.get('query')}")
            print(f"   • Detected Type: {data.get('detected_type')}")
            print(f"   • Social Media Platforms: {len(data.get('social_media', []))}")
            print(f"   • Search Engines: {len(data.get('search_engines', []))}")
            print(f"   • Suggestions: {len(data.get('suggestions', []))}")
            
            if data.get('social_media'):
                print("\n📱 Sample Social Media Links:")
                for platform in data['social_media'][:3]:  # Show first 3
                    print(f"   • {platform['name']}: {platform['url'][:50]}...")
            
            return True
        else:
            print(f"❌ Error: {response.status_code}")
            print(f"Response: {response.text}")
            return False
            
    except requests.exceptions.ConnectionError:
        print("❌ Connection Error: Server not running?")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == '__main__':
    success = test_social_search_api()
    if success:
        print("\n✅ Social Media Search API is working correctly!")
    else:
        print("\n❌ Social Media Search API test failed!")