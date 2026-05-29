from flask import Flask, jsonify, request

app = Flask(__name__)

# Home route
@app.route('/')
def home():
    return jsonify({
        "message": "Flask app is running successfully"
    })

# Health check route
@app.route('/health')
def health():
    return jsonify({
        "status": "UP"
    })

# POST API example
@app.route('/data', methods=['POST'])
def receive_data():
    data = request.get_json()

    return jsonify({
        "received_data": data,
        "message": "Data received successfully"
    })

# Dynamic route example
@app.route('/user/<username>')
def user(username):
    return jsonify({
        "user": username
    })

# Run application
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
