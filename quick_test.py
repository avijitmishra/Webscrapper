"""
Simple test for social media API - works with local imports
"""

def test_api():
    import sys
    import os
    sys.path.append(os.path.dirname(__file__))
    
    try:
        import requests
        import json
        
        url = "http://localhost:5000/api/social-search"
        
        test_data = {
            "query": "9891897915",
            "type": "phone"
        }
        
        print(f"Testing URL: {url}")
        print(f"Test data: {test_data}")
        
        response = requests.post(url, json=test_data, timeout=10)
        
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print("SUCCESS! API is working!")
            print(f"Detected Type: {data.get('detected_type')}")
            print(f"Social Media Platforms: {len(data.get('social_media', []))}")
            print(f"Search Engines: {len(data.get('search_engines', []))}")
            
            # Print first social media platform as example
            if data.get('social_media'):
                first_platform = data['social_media'][0]
                print(f"Example platform: {first_platform['name']} - {first_platform['url']}")
        else:
            print(f"ERROR: {response.status_code}")
            print(f"Response: {response.text}")
            
    except requests.exceptions.ConnectionError:
        print("ERROR: Cannot connect to Flask server")
        print("Make sure Flask is running on localhost:5000")
    except Exception as e:
        print(f"ERROR: {e}")

if __name__ == "__main__":
    test_api()