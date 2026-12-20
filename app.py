import json
import mimetypes
import os
from flask import Flask, render_template, request, jsonify, send_from_directory
from chatbot import get_response

# ==========================================
#             ROAST PEACE AI
#       CREATED & OWNED BY ASHISH MAHTO
# ==========================================

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024 * 1024  # 16 MB total request limit

ALLOWED_EXTENSIONS = {
    "jpg", "jpeg", "png", "webp",
    "pdf", "docx", "txt", "md", "csv", "json"
}
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB per file


def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/service-worker.js")
def service_worker():
    response = send_from_directory(app.static_folder, "service-worker.js")
    response.headers["Service-Worker-Allowed"] = "/"
    response.headers["Cache-Control"] = "no-cache"
    return response


@app.route("/chat", methods=["POST"])
def chat():
    uploaded_files = []

    if request.content_type and request.content_type.startswith("multipart/form-data"):
        user_message = request.form.get("message", "")
        mode = request.form.get("mode", "peaceful")
        raw_memories = request.form.get("memories", "[]")

        # The current UI sends one or more files using the field name "files".
        incoming_files = request.files.getlist("files")
        if not incoming_files:
            single_file = request.files.get("file")
            if single_file:
                incoming_files = [single_file]

        for uploaded in incoming_files:
            if not uploaded or not uploaded.filename:
                continue

            filename = uploaded.filename
            if not allowed_file(filename):
                return jsonify({
                    "reply": f"Unsupported file type: {filename}. Please use an image, PDF, DOCX or text file.",
                    "memory": ""
                }), 400

            file_data = uploaded.read()
            if len(file_data) > MAX_FILE_SIZE:
                return jsonify({
                    "reply": f"{filename} is too large. Maximum size is 10 MB per file.",
                    "memory": ""
                }), 413

            mime_type = mimetypes.guess_type(filename)[0] or "application/octet-stream"
            uploaded_files.append({
                "filename": filename,
                "mime_type": mime_type,
                "data": file_data
            })

    else:
        data = request.get_json(silent=True) or {}
        user_message = data.get("message", "")
        mode = data.get("mode", "peaceful")
        raw_memories = data.get("memories", [])

    if not isinstance(user_message, str):
        return jsonify({"reply": "Please enter a message.", "memory": ""}), 400

    if not user_message.strip() and not uploaded_files:
        return jsonify({"reply": "Please enter a message or attach a file.", "memory": ""}), 400

    if not isinstance(mode, str):
        mode = "peaceful"

    if isinstance(raw_memories, str):
        try:
            memories = json.loads(raw_memories)
        except (TypeError, ValueError):
            memories = []
    else:
        memories = raw_memories

    if not isinstance(memories, list):
        memories = []
    memories = [item[:250] for item in memories[:30] if isinstance(item, str)]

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
            reply, memory = str(result), ""

        return jsonify({"reply": reply, "memory": memory})

    except Exception as error:
        print("Chat error:", repr(error))
        return jsonify({
            "reply": "Bro 😭 Something went wrong connecting to my AI brain. Please try again!",
            "memory": ""
        }), 500


@app.errorhandler(413)
def file_too_large(_error):
    return jsonify({
        "reply": "That upload is too large. Keep the total upload under 16 MB and each file under 10 MB.",
        "memory": ""
    }), 413


if __name__ == "__main__":
    app.run(debug=os.getenv("FLASK_DEBUG", "false").lower() == "true")
