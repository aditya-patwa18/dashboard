import os
import json
import subprocess
import sys
import socket
from flask import Flask, request, jsonify, redirect
from itsdangerous import URLSafeSerializer
from dotenv import load_dotenv
from flask_cors import CORS

# Load environment variables (optional)
load_dotenv()

# Flask app
app = Flask(__name__)
CORS(app, origins=["http://localhost:5173"], supports_credentials=True)

# Base URL where backend is running
BASE_URL = "http://localhost:5000"

# Serializer for secure tokens
SECRET_KEY = os.getenv("SECRET_KEY", "supersecret")
serializer = URLSafeSerializer(SECRET_KEY)

# Token storage file
TOKENS_FILE = "tokens.json"

# Dashboard port
DASHBOARD_PORT = 8050

# ---------- Helpers ----------
def load_tokens():
    if os.path.exists(TOKENS_FILE):
        with open(TOKENS_FILE, "r") as f:
            return json.load(f)
    return {}

def save_tokens(tokens):
    with open(TOKENS_FILE, "w") as f:
        json.dump(tokens, f, indent=2)

# Check if dashboard is already running
def is_dashboard_running():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        return s.connect_ex(("127.0.0.1", DASHBOARD_PORT)) == 0

# Launch dashboard.py if not running
def launch_dashboard():
    if not is_dashboard_running():
        dash_path = os.path.join(os.path.dirname(__file__), "dashboard.py")
        subprocess.Popen([sys.executable, dash_path], cwd=os.path.dirname(__file__))

# ---------- Register route ----------
@app.route("/api/register", methods=["POST"])
def register():
    data = request.get_json() or {}
    name = data.get("name")
    email = data.get("email")

    if not name or not email:
        return jsonify({"ok": False, "error": "Missing name or email"}), 400

    # Create token payload
    payload = {"name": name, "email": email}
    token = serializer.dumps(payload)

    # Save token in storage
    tokens = load_tokens()
    tokens[token] = {"confirmed": False, "payload": payload}
    save_tokens(tokens)

    # Generate confirmation link
    confirm_link = f"{BASE_URL}/confirm?token={token}"

    return jsonify({"ok": True, "confirm_link": confirm_link})

# ---------- Confirmation route ----------
@app.route("/confirm")
def confirm():
    token = request.args.get("token")
    if not token:
        return "❌ Missing token", 400

    tokens = load_tokens()
    if token not in tokens:
        return "❌ Invalid or expired token", 400

    # Mark token confirmed
    tokens[token]["confirmed"] = True
    save_tokens(tokens)

    # Start dashboard if not running
    launch_dashboard()

    # Redirect to Dash dashboard
    return redirect(f"http://localhost:{DASHBOARD_PORT}")

# ---------- Main ----------
if __name__ == "__main__":
    app.run(debug=True)
