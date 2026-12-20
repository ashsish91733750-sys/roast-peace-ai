
from flask import Flask, render_template, request, jsonify, send_from_directory
from chatbot import get_response

# ==========================================
#             ROAST PEACE AI
#       CREATED & OWNED BY ASHISH MAHTO
# ==========================================

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/service-worker.js")
def service_worker():
    response = send_from_directory(
        app.static_folder,
        "service-worker.js"
    )

    response.headers["Service-Worker-Allowed"] = "/"
    response.headers["Cache-Control"] = "no-cache"

    return response


@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json(silent=True) or {}

    user_message = data.get("message", "")
    mode = data.get("mode", "peaceful")
    memories = data.get("memories", [])

    # Validate user message
    if not isinstance(user_message, str) or not user_message.strip():
        return jsonify({
            "reply": "Please enter a message.",
            "memory": ""
        }), 400

    # Validate mode
    if not isinstance(mode, str):
        mode = "peaceful"

    # Validate memories
    if not isinstance(memories, list):
        memories = []

    memories = [
        item[:250]
        for item in memories[:30]
        if isinstance(item, str)
    ]

    try:
        result = get_response(
            user_message.strip(),
            mode,
            memories
        )

        # chatbot.py returns a string, not a dictionary
        if isinstance(result, dict):
            reply = result.get("reply", "")
            memory = result.get("memory", "")
        else:
            reply = str(result)
            memory = ""

        return jsonify({
            "reply": reply,
            "memory": memory
        })

    except Exception as error:
        print("Chat error:", repr(error))

        return jsonify({
            "reply": "Bro 😭 Something went wrong connecting to my AI brain. Please try again!",
            "memory": ""
        }), 500


if __name__ == "__main__":
    app.run(debug=True)
