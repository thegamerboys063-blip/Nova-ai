import os
import requests
from flask import Flask, request, jsonify, render_template
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
CHAT_MODEL = os.getenv("CHAT_MODEL", "claude-sonnet-5-5")
IMAGE_MODEL = os.getenv("IMAGE_MODEL", "gpt-image-1")

SYSTEM_PROMPT = (
    "You are Nova, a friendly and helpful AI assistant. "
    "Give clear, accurate answers. If you are not sure about something, say so."
)

claude = Anthropic(api_key=ANTHROPIC_API_KEY) if ANTHROPIC_API_KEY else None


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/chat", methods=["POST"])
def chat():
    if claude is None:
        return jsonify(error="ANTHROPIC_API_KEY is not set in your .env file."), 500

    data = request.get_json(silent=True) or {}
    clean = []
    for m in data.get("messages", [])[-30:]:
        role = m.get("role")
        content = str(m.get("content", "")).strip()
        if role in ("user", "assistant") and content:
            clean.append({"role": role, "content": content})

    # The API expects the conversation to start with a user message.
    while clean and clean[0]["role"] != "user":
        clean.pop(0)
    if not clean:
        return jsonify(error="Please send a message."), 400

    try:
        resp = claude.messages.create(
            model=CHAT_MODEL,
            max_tokens=1024,
            system=SYSTEM_PROMPT,
            messages=clean,
        )
        reply = "".join(block.text for block in resp.content if block.type == "text")
        return jsonify(reply=reply)
    except Exception as e:
        return jsonify(error=f"Chat failed: {e}"), 500


@app.route("/api/image", methods=["POST"])
def image():
    if not OPENAI_API_KEY:
        return jsonify(error="OPENAI_API_KEY is not set in your .env file."), 500

    prompt = (request.get_json(silent=True) or {}).get("prompt", "").strip()
    if not prompt:
        return jsonify(error="Describe the image you want."), 400

    try:
        r = requests.post(
            "https://api.openai.com/v1/images/generations",
            headers={"Authorization": f"Bearer {OPENAI_API_KEY}"},
            json={"model": IMAGE_MODEL, "prompt": prompt, "size": "1024x1024", "n": 1},
            timeout=120,
        )
        r.raise_for_status()
        b64 = r.json()["data"][0]["b64_json"]
        return jsonify(image=f"data:image/png;base64,{b64}")
    except Exception as e:
        return jsonify(error=f"Image generation failed: {e}"), 500


if __name__ == "__main__":
    app.run(debug=True, port=5000)
