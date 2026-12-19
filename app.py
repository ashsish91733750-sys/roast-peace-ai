
from flask import Flask, render_template, request, jsonify
from chatbot import get_response

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}

    user_message = data.get("message", "")
    mode = data.get("mode", "peaceful")
    memories = data.get("memories", [])

    if not isinstance(user_message, str) or not user_message.strip():
        return jsonify({"error": "Please enter a message."}), 400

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

        return jsonify({
            "reply": result["reply"],
            "memory": result["memory"]
        })

    except Exception as error:
        print("Chat error:", error)

        return jsonify({
            "reply": "Bro 😭 Something went wrong. Please try again!",
            "memory": ""
        }), 500


if __name__ == "__main__":
    app.run(debug=True)
