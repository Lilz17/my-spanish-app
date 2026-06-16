from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # This allows the Node.js frontend to talk to this backend

# A simple list to act as our "database"
spanish_words = []

@app.route('/api/add-word', methods=['POST'])
def add_word():
    data = request.json
    spanish_words.append(data)
    print(f"Added: {data}")
    return jsonify({"message": "Word saved successfully!"}), 201

@app.route('/api/get-words', methods=['GET'])
def get_words():
    return jsonify(spanish_words)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)