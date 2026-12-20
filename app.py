import os
import json
import mimetypes
from flask import Flask, render_template, request, jsonify, send_from_directory
from chatbot import get_response

# ==========================================
#             ROAST PEACE AI
#       CREATED & OWNED BY ASHISH MAHTO
# ==========================================

app = Flask(__name__)

# Maximum total upload size: 16 MB
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024 * 1024

ALLOWED_EXTENSIONS = {
    "jpg", "jpeg", "png", "webp",
    "pdf", "docx", "txt", "md", "csv", "json"
}

MAX_FILE_SIZE = 10 * 1024 * 1024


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

    uploaded_files = []

    # Support both JSON requests and multipart file uploads
    if request.is_json:
        data = request.get_json(silent=True) or {}
        user_message = data.get("message", "")
        mode = data.get("mode", "peaceful")
        memories = data.get("memories", [])

    else:
        user_message = request.form.get("message", "")
        mode = request.form.get("mode", "peaceful")

        memories = request.form.get("memories", "[]")

        try:
            memories = json.loads(memories)
        except (TypeError, ValueError):
            memories = []

        files = request.files.getlist("files")

        # Also support a single file field
        if not files:
            single_file = request.files.get("file")
            if single_file:
                files = [single_file]

        for file in files:

            if not file or not file.filename:
                continue

            filename = file.filename
            extension = filename.rsplit(".", 1)[-1].lower() if "." in filename else ""

            if extension not in ALLOWED_EXTENSIONS:
                return jsonify({
                    "reply": f"Unsupported file type: {filename}",
                    "memory": ""
                }), 400

            file_data = file.read()

            if len(file_data) > MAX_FILE_SIZE:
                return jsonify({
                    "reply": f"{filename} is too large. Maximum size is 10 MB per file.",
                    "memory": ""
                }), 400

            mime_type = (
                mimetypes.guess_type(filename)[0]
                or "application/octet-stream"
            )

            uploaded_files.append({
                "filename": filename,
                "mime_type": mime_type,
                "data": file_data
            })

    if not isinstance(user_message, str) or not user_message.strip():
        if not uploaded_files:
            return jsonify({
                "reply": "Please enter a message or attach a file.",
                "memory": ""
            }), 400

    if not isinstance(mode, str):
        mode = "peaceful"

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
            memories,
            files=uploaded_files
        )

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


@app.errorhandler(413)
def file_too_large(error):
    return jsonify({
        "reply": "That upload is too large. Please keep the total upload under 16 MB.",
        "memory": ""
    }), 413


if __name__ == "__main__":
    app.run(debug=True)
