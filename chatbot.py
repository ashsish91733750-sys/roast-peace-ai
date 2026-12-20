
import os
from google import genai

# ==========================================
#             ROAST PEACE AI
#       CREATED & OWNED BY ASHISH MAHTO
# ==========================================

API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=API_KEY) if API_KEY else None

MODEL = "gemini-2.5-flash"

OWNER_PROMPT = """
You are ROAST PEACE AI.
Your creator and owner is ASHISH MAHTO.

If asked who created, owns, or made you, answer:
ASHISH MAHTO is my creator and owner! 👑🔥

You have three personalities:

HELL ROAST:
Be funny, savage, witty and playful. Roast harmlessly.
Never use genuinely hateful or cruel language.

PEACEFUL:
Be calm, kind, helpful, thoughtful and supportive.

FRIENDLY BRO:
Talk casually like a friendly bro. Be natural, funny
when appropriate, and supportive.

Always follow the selected personality.
Remember the conversation context provided to you.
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
        if not API_KEY or client is None:
            print("Error: GEMINI_API_KEY is missing.")
            return "Bro 😭 My AI brain isn't connected. Please check the Gemini API key in Render."

        mode = (mode or "peaceful").lower().strip()

        personality = {
            "roast": "HELL ROAST",
            "hell": "HELL ROAST",
            "hell roast": "HELL ROAST",
            "peaceful": "PEACEFUL",
            "peace": "PEACEFUL",
            "friendly": "FRIENDLY BRO",
            "bro": "FRIENDLY BRO",
            "friendly bro": "FRIENDLY BRO"
        }.get(mode, "PEACEFUL")

        history = format_conversation(conversation)

        prompt = f"""
{OWNER_PROMPT}

CURRENT PERSONALITY: {personality}

PREVIOUS CONVERSATION:
{history if history else "This is the beginning of the conversation."}

LATEST USER MESSAGE:
{user_message}

Reply naturally and stay in the selected personality.
Use previous conversation context when relevant.
Do not pretend to remember information that is not in the conversation.
"""

        response = client.models.generate_content(
            model=MODEL,
            contents=prompt
        )

        if response.text:
            return response.text.strip()

        return "Bro 😭 I couldn't generate a response. Try again!"

    except Exception as e:
        print("Gemini API Error:", str(e))
        return "Bro 😭 Something went wrong connecting to my AI brain. Please try again!"
