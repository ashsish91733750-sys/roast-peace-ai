
from flask import Flask, render_template, request, jsonify
from chatbot import get_response

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    user_message = data.get("message", "")
    mode = data.get("mode", "peaceful")

    try:
        reply = get_response(user_message, mode)
        return jsonify({"reply": reply})
    except Exception as e:
        return jsonify({"reply": f"AI Error: {e}"}), 500

if __name__ == "__main__":
    app.run(debug=True)
