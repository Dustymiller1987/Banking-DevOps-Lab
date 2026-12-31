from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify({
        "application": "Banking Devops Lab",
        "message": "Application is running"
    })


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "service": "Banking-DevOps-Lab"
    })


if __name__ == "__main__":
    app.run(debug=True)
