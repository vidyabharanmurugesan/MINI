import os
from flask import Flask, render_template, request, jsonify
from anthropic import Anthropic
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)

# Initialize Anthropic client
api_key = os.getenv("ANTHROPIC_API_KEY")
anthropic = Anthropic(api_key=api_key) if api_key else None

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    if not anthropic:
        return jsonify({"error": "Anthropic API key is missing or invalid. Please check your .env file."}), 500

    user_message = request.json.get("message")
    if not user_message:
        return jsonify({"error": "Message is required."}), 400

    try:
        response = anthropic.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=1024,
            system="You are Jarvis, a highly intelligent AI assistant. Be helpful, concise, and professional.",
            messages=[
                {"role": "user", "content": user_message}
            ]
        )
        return jsonify({"reply": response.content[0].text})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True, port=5000)
