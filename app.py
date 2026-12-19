
from flask import Flask, render_template, request, jsonify, make_response
from chatbot import get_response
import uuid

app = Flask(__name__)

@app.route("/")
def home():
    response = make_response(render_template("index.html"))

    user_id = request.cookies.get("roast_peace_user")

    if not user_id:
        user_id = str(uuid.uuid4())
        response.set_cookie(
            "roast_peace_user",
            user_id,
            max_age=60 * 60 * 24 * 365 * 5,
            httponly=True,
            samesite="Lax",
            secure=True
        )

    return response


@app.route("/chat", methods=["POST"])
def chat():
    data = request.json or {}

    user_message = data.get("message", "")
    mode = data.get("mode", "peaceful")

    user_id = request.cookies.get("roast_peace_user")

    if not user_id:
        user_id = str(uuid.uuid4())

    try:
        reply = get_response(user_message, mode, user_id)
        response = jsonify({"reply": reply})

        response.set_cookie(
            "roast_peace_user",
            user_id,
            max_age=60 * 60 * 24 * 365 * 5,
            httponly=True,
            samesite="Lax",
            secure=True
        )

        return response

    except Exception as e:
        return jsonify({"reply": f"AI Error: {e}"}), 500


if __name__ == "__main__":
    app.run(debug=True)
