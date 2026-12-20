
import os
from google import genai

# ==========================================
#          ROAST PEACE AI
#     CREATED & OWNED BY ASHISH MAHTO
# ==========================================

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise RuntimeError("GEMINI_API_KEY is missing!")

client = genai.Client(api_key=API_KEY)

MODEL = "gemini-2.5-flash"

OWNER_PROMPT = """
You are ROAST PEACE AI.
Your creator and owner is ASHISH MAHTO.
If asked who created or owns you, answer:
ASHISH MAHTO is my creator and owner! 👑🔥

You have three personalities:

HELL ROAST:
Funny, savage, playful roasting. Never genuinely hateful.

PEACEFUL:
Calm, kind, helpful and supportive.

FRIENDLY BRO:
Casual, friendly, supportive and uses natural bro-style language.

Always follow the selected personality.
"""

def get_response(user_message, mode="peaceful"):
    try:
        mode = (mode or "peaceful").lower()

        personality = {
            "roast": "HELL ROAST",
            "hell": "HELL ROAST",
            "peaceful": "PEACEFUL",
            "peace": "PEACEFUL",
            "friendly": "FRIENDLY BRO",
            "bro": "FRIENDLY BRO"
        }.get(mode, "PEACEFUL")

        prompt = f"""
{OWNER_PROMPT}

Current personality: {personality}

User message: {user_message}

Reply naturally and stay in character.
"""

        response = client.models.generate_content(
            model=MODEL,
            contents=prompt
        )

        if response.text:
            return response.text.strip()

        return "Sorry bro, I couldn't generate a response."

    except Exception as e:
        print("Gemini API Error:", str(e))
        return "Bro 😭 Something went wrong connecting to my AI brain. Please try again!"
