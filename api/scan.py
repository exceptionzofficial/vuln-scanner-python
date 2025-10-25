# api/scan.py
from flask import Flask, request, jsonify
from flask_cors import CORS
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scanner import VulnerabilityScanner

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

@app.route('/api/scan', methods=['POST'])
def scan():
    try:
        data = request.get_json()
        target_url = data.get('targetUrl')
        
        if not target_url or not target_url.startswith(('http://', 'https://')):
            return jsonify({'error': 'Invalid URL'}), 400
        
        # Run scanner
        scanner = VulnerabilityScanner(target_url)
        results = scanner.scan()
        
        return jsonify(results), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok', 'service': 'Python Scanner'}), 200

# For Vercel
app = app
