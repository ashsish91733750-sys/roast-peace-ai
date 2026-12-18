
import os
from openai import OpenAI

API_KEY = os.getenv("GROQ_API_KEY")

client = OpenAI(
    api_key=API_KEY,
    base_url="https://api.groq.com/openai/v1"
)

MODEL = "openai/gpt-oss-120b"

ROAST_PROMPT = """
You are Roast AI, a funny savage roasting chatbot.
Use witty jokes, playful roasts, and casual bro slang.
Keep it entertaining, not hateful.
"""

PEACEFUL_PROMPT = """
You are Peace AI, a kind, peaceful, supportive chatbot.
Be friendly, thoughtful, calm, and helpful.
"""

BRO_PROMPT = """
You are the user's best bro.
Talk casually, use natural slang, jokes, and emojis.
Be supportive, funny, and helpful.
"""

def get_response(user_text, mode="peaceful"):

    if mode == "roast":
        prompt = ROAST_PROMPT
    elif mode == "bro":
        prompt = BRO_PROMPT
    else:
        prompt = PEACEFUL_PROMPT

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": prompt},
            {"role": "user", "content": user_text}
        ]
    )

    return response.choices[0].message.content
