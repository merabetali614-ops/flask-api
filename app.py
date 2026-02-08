from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({"message": "Welcome to my Flask API!", "status": "running"})

@app.route('/hello')
def hello():
    return jsonify({"message": "Hello from the cloud!", "endpoint": "/hello"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
