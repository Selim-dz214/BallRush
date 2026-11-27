from flask import Flask, request, jsonify
from collections import deque

app = Flask(__name__)
events = deque()

@app.route("/")
def home():
    return "BALL RUSH - Serveur actif !"

@app.route("/event", methods=["POST"])
def receive_event():
    data = request.get_json(silent=True) or {}
    event_type = data.get("type")

    if event_type not in ["gift", "follow"]:
        return jsonify({"error": "Événement inconnu"}), 400

    events.append(event_type)
    return jsonify({"success": True})

@app.route("/next")
def next_event():
    if events:
        return jsonify({"type": events.popleft()})
    return jsonify({"type": None})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
