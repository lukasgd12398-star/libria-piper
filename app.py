import os
import subprocess
import sys
import time
import threading
import urllib.request
import urllib.error

from flask import Flask, request, Response, jsonify
import requests

PORT = int(os.environ.get("PORT", "10000"))
API_TOKEN = os.environ.get("API_TOKEN", "")
PIPER_URL = "http://127.0.0.1:5000"

if not API_TOKEN:
    raise RuntimeError("API_TOKEN environment variable is required")

app = Flask(__name__)
piper_process = None

def start_piper():
    global piper_process
    piper_process = subprocess.Popen([
        sys.executable, "-m", "piper.http_server",
        "--host", "127.0.0.1",
        "--port", "5000",
        "-m", "fr_FR-siwis-medium",
    ])
    for _ in range(90):
        if piper_process.poll() is not None:
            raise RuntimeError("Piper process exited during startup")
        try:
            with urllib.request.urlopen(PIPER_URL + "/health", timeout=2) as r:
                if r.status == 200:
                    return
        except Exception:
            time.sleep(1)
    raise RuntimeError("Piper did not become healthy within 90 seconds")

def authorized():
    return request.headers.get("Authorization", "") == f"Bearer {API_TOKEN}"

@app.get("/health")
def health():
    return jsonify({"status": "healthy"})

@app.post("/synthesize")
def synthesize():
    if not authorized():
        return jsonify({"error": "Unauthorized"}), 401
    data = request.get_json(silent=True) or {}
    text = data.get("text", "")
    if not isinstance(text, str) or not text.strip():
        return jsonify({"error": "A non-empty text field is required"}), 400
    if len(text) > 4000:
        return jsonify({"error": "Text limit is 4000 characters"}), 413

    payload = {
        "text": text,
        "voice": "fr_FR-siwis-medium",
        "length_scale": 1.0,
    }
    try:
        result = requests.post(PIPER_URL + "/synthesize", json=payload, timeout=180)
        return Response(
            result.content,
            status=result.status_code,
            content_type=result.headers.get("Content-Type", "audio/wav"),
        )
    except requests.RequestException:
        return jsonify({"error": "Piper synthesis service unavailable"}), 502

if __name__ == "__main__":
    start_piper()
    app.run(host="0.0.0.0", port=PORT, threaded=True)
