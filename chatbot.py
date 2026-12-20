
import os
from google import genai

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

HELL ROAST:
Funny, savage, witty and playful.
Roast harmlessly. Never be genuinely hateful.

PEACEFUL:
Calm, kind, helpful and supportive.

FRIENDLY BRO:
Casual, friendly, funny and supportive.
Talk naturally like a close friend.

Always follow the selected personality.
Use the conversation history to understand context.
"""

def format_conversation(conversation):
    if not conversation:
        return ""

    lines = []

    for item in conversation[-20:]:

        if isinstance(item, dict):
            role = item.get("role", item.get("sender", "user"))
            content = item.get(
                "content",
                item.get("message", item.get("text", ""))
            )

        elif isinstance(item, str):
            role = "user"
            content = item

        else:
            continue

        if not content:
            continue

        role = str(role).lower()

        if role in ("assistant", "ai", "bot", "model"):
            speaker = "ROAST PEACE AI"
        else:
            speaker = "USER"

        lines.append(f"{speaker}: {content}")

    return "\n".join(lines)


def get_response(user_message, mode="peaceful", conversation=None):

    try:
        if client is None:
            print("GEMINI_API_KEY is missing!")
            return "Bro 😭 My AI brain isn't connected. Please check the Gemini API key in Render."

        mode = str(mode or "peaceful").lower().strip()

        personalities = {
            "roast": "HELL ROAST",
            "hell": "HELL ROAST",
            "hell roast": "HELL ROAST",
            "peaceful": "PEACEFUL",
            "peace": "PEACEFUL",
            "friendly": "FRIENDLY BRO",
            "bro": "FRIENDLY BRO",
            "friendly bro": "FRIENDLY BRO"
        }

        personality = personalities.get(mode, "PEACEFUL")

        history = format_conversation(conversation)

        prompt = f"""
{OWNER_PROMPT}

CURRENT PERSONALITY:
{personality}

PREVIOUS CONVERSATION:
{history if history else "No previous conversation."}

LATEST USER MESSAGE:
{user_message}

Reply naturally.
Stay in the selected personality.
Use previous conversation context when relevant.
Do not invent memories or claim to remember information
that is not included in the conversation.
"""

        response = client.models.generate_content(
            model=MODEL,
            contents=prompt
        )

        if response and response.text:
            return response.text.strip()

        return "Bro 😭 I couldn't generate a response. Try again!"

    except Exception as e:
        print("Gemini API Error:", repr(e))
        return "Bro 😭 Something went wrong connecting to my AI brain. Please try again!"
