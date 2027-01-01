from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify({
        "application": "Banking DevOps Lab",
        "message": "Application is running"
    })


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "service": "banking-devops-lab"
    })


if __name__ == "__main__":
    app.run(debug=True)
