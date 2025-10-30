"""
Simple test Flask app to test the social search functionality
"""

from flask import Flask, request, jsonify
import re

app = Flask(__name__)

@app.route('/test-social', methods=['POST'])
def test_social():
    """Test social media search endpoint"""
    try:
        data = request.json
        query = data.get('query', '').strip()
        search_type = data.get('type', 'auto')
        
        if not query:
            return jsonify({"error": "No query provided"}), 400
        
        # Simple detection
        if search_type == 'auto':
            if '@' in query and '.' in query:
                search_type = 'email'
            elif any(c.isdigit() for c in query):
                search_type = 'phone'
            else:
                search_type = 'unknown'
        
        # Generate basic social media links
        platforms = [
            {
                "name": "Facebook",
                "url": f"https://www.facebook.com/search/people/?q={query}",
                "icon": "📘"
            },
            {
                "name": "LinkedIn", 
                "url": f"https://www.linkedin.com/search/results/people/?keywords={query}",
                "icon": "💼"
            }
        ]
        
        return jsonify({
            "query": query,
            "detected_type": search_type,
            "social_media": platforms,
            "status": "success"
        })
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    print("Test Flask app starting...")
    app.run(host='0.0.0.0', port=5001, debug=True)