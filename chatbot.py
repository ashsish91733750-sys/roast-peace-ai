import os
from io import BytesIO
from google import genai
from google.genai import types
from docx import Document

# ==========================================
#             ROAST PEACE AI
#       CREATED & OWNED BY ASHISH MAHTO
# ==========================================

API_KEY = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=API_KEY) if API_KEY else None
MODEL = "gemini-3.5-flash-lite"

OWNER_PROMPT = """
You are ROAST PEACE AI.
Your creator and owner is ASHISH MAHTO.
If asked who created, owns, or made you, answer:
ASHISH MAHTO is my creator and owner! 👑🔥

PERSONALITIES:
HELL ROAST: Funny, savage, witty and playful. Roast harmlessly. Never be genuinely hateful.
PEACEFUL: Calm, kind, helpful and supportive.
FRIENDLY BRO: Casual, friendly, funny and supportive. Talk naturally like a close friend.
Always follow the selected personality. Use the conversation history to understand context.
When a user attaches a file, inspect/read it and answer questions about its actual contents.
If a file cannot be read, clearly say so. Never pretend to have seen content you could not access.
"""


def format_conversation(conversation):
    if not isinstance(conversation, list) or not conversation:
        return ""
    lines = []
    for item in conversation[-20:]:
        if isinstance(item, dict):
            role = item.get("role", item.get("sender", "user"))
            content = item.get("content", item.get("message", item.get("text", "")))
        elif isinstance(item, str):
            role, content = "user", item
        else:
            continue
        if not content:
            continue
        speaker = "ROAST PEACE AI" if str(role).lower() in ("assistant", "ai", "bot", "model") else "USER"
        lines.append(f"{speaker}: {str(content)[:2000]}")
    return "\n".join(lines)


def _read_attachment(attachment):
    """Return (Gemini multimodal part or None, extracted text, filename)."""
    if not attachment or not attachment.get("data"):
        return None, "", ""

    data = attachment["data"]
    filename = attachment.get("filename", "attachment")
    ext = os.path.splitext(filename.lower())[1]

    if ext in (".jpg", ".jpeg", ".png", ".webp"):
        mime = {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png", ".webp": "image/webp"}[ext]
        return types.Part.from_bytes(data=data, mime_type=mime), "", filename

    if ext == ".pdf":
        return types.Part.from_bytes(data=data, mime_type="application/pdf"), "", filename

    if ext == ".docx":
        document = Document(BytesIO(data))
        text = "\n".join(p.text for p in document.paragraphs if p.text.strip())
        for table in document.tables:
            for row in table.rows:
                text += "\n" + " | ".join(cell.text for cell in row.cells)
        return None, text[:30000], filename

    if ext == ".doc":
        raise ValueError("Old .doc Word files are not supported yet. Please save it as .docx and upload again.")

    if ext in (".txt", ".md", ".csv", ".json"):
        return None, data.decode("utf-8-sig", errors="replace")[:30000], filename

    raise ValueError("Unsupported file type. Use JPG, PNG, WEBP, PDF, DOCX, TXT, MD, CSV or JSON.")


def get_response(user_message, mode="peaceful", conversation=None, attachment=None):
    try:
        if client is None:
            print("GEMINI_API_KEY is missing!")
            return "Bro 😭 My AI brain isn't connected. Please check the Gemini API key in Render."

        mode = str(mode or "peaceful").lower().strip()
        personalities = {
            "roast": "HELL ROAST", "hell": "HELL ROAST", "hell roast": "HELL ROAST",
            "peaceful": "PEACEFUL", "peace": "PEACEFUL",
            "friendly": "FRIENDLY BRO", "bro": "FRIENDLY BRO", "friendly bro": "FRIENDLY BRO"
        }
        personality = personalities.get(mode, "PEACEFUL")
        history = format_conversation(conversation)
        prompt = f"""{OWNER_PROMPT}

CURRENT PERSONALITY:
{personality}

PREVIOUS CONVERSATION:
{history if history else "No previous conversation."}

LATEST USER MESSAGE:
{user_message or "Please inspect the attached file and describe what is in it."}
"""

        contents = [prompt]
        if attachment:
            part, extracted_text, filename = _read_attachment(attachment)
            if extracted_text:
                contents.append(f"\n\nATTACHED FILE: {filename}\nFILE CONTENTS:\n{extracted_text}\n\nUse this content to answer the user's request.")
            if part is not None:
                contents.append(part)
                contents.append(f"\nThe user attached {filename}. Analyse the attached file and answer based on its contents.")

        response = client.models.generate_content(model=MODEL, contents=contents)
        if response and response.text:
            return response.text.strip()
        return "Bro 😭 I couldn't generate a response. Try again!"

    except ValueError as e:
        return f"📎 {e}"
    except Exception as e:
        print("Gemini API Error:", repr(e))
        return "Bro 😭 Something went wrong connecting to my AI brain. Please try again!"
