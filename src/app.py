import os
import hashlib
from flask import Flask, request, jsonify

app = Flask(__name__)

API_KEY = os.environ.get('API_KEY', '')

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy", "version": "1.0.0"}), 200

@app.route('/hash', methods=['POST'])
def hash_data():
    data = request.json.get('data', '')
    if not data or len(data) > 1000:
        return jsonify({"error": "Invalid input"}), 400
    
    hash_object = hashlib.sha256(data.encode())
    return jsonify({"hash": hash_object.hexdigest()}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)