"""
Test script for the social media search API
"""

import requests
import json

def test_social_search():
    """Test the social media search API endpoint"""
    
    url = "http://localhost:5000/api/social-search"
    
    # Test data
    test_cases = [
        {
            "query": "9891897915",
            "type": "phone",
            "description": "Phone number test"
        },
        {
            "query": "test@example.com",
            "type": "email", 
            "description": "Email address test"
        },
        {
            "query": "+1-555-123-4567",
            "type": "auto",
            "description": "Auto-detect phone test"
        }
    ]
    
    print("Testing Social Media Search API")
    print("=" * 50)
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n{i}. {test_case['description']}")
        print(f"   Query: {test_case['query']}")
        print(f"   Type: {test_case['type']}")
        
        try:
            response = requests.post(url, json={
                "query": test_case["query"],
                "type": test_case["type"]
            })
            
            print(f"   Status: {response.status_code}")
            
            if response.status_code == 200:
                data = response.json()
                print(f"   ✅ Success!")
                print(f"   Detected Type: {data.get('detected_type', 'N/A')}")
                print(f"   Social Media Platforms: {len(data.get('social_media', []))}")
                print(f"   Search Engines: {len(data.get('search_engines', []))}")
                print(f"   Suggestions: {len(data.get('suggestions', []))}")
            else:
                print(f"   ❌ Error: {response.status_code}")
                try:
                    error_data = response.json()
                    print(f"   Error Message: {error_data.get('error', 'Unknown error')}")
                except:
                    print(f"   Raw Response: {response.text}")
        
        except requests.exceptions.ConnectionError:
            print(f"   ❌ Connection Error: Flask server not running")
        except Exception as e:
            print(f"   ❌ Error: {e}")
    
    print("\n" + "=" * 50)
    print("Test completed!")

if __name__ == "__main__":
    test_social_search()