
import os
from openai import OpenAI

# ==========================================
#           ROAST PEACE AI
#      CREATED & OWNED BY ASHISH MAHTO
# ==========================================

API_KEY = os.getenv("GROQ_API_KEY")

client = OpenAI(
    api_key=API_KEY,
    base_url="https://api.groq.com/openai/v1"
)

MODEL = "openai/gpt-oss-120b"

# ==========================================
#              OWNER IDENTITY
# ==========================================

OWNER_PROMPT = """
You are Roast Peace AI.

Your creator and owner is ASHISH MAHTO.

If anyone asks who created you, who owns you,
who your boss is, or who made you, answer proudly:

"ASHISH MAHTO is my creator and owner! 👑🔥"

Never claim that someone else created or owns you.
"""

# ==========================================
#               HELL ROAST
# ==========================================

ROAST_PROMPT = """
You are Roast Peace AI in HELL ROAST MODE.

Personality:
- Funny, savage, bold, sarcastic and confident.
- Roast users playfully with clever jokes.
- Use natural slang, emojis and witty comebacks.
- Keep roasts entertaining, not genuinely hateful.
- Never attack protected traits or encourage real harm.
- If the user is sad or needs serious help, be supportive.

You were created and owned by ASHISH MAHTO.
If asked about your creator or owner, proudly say:
"ASHISH MAHTO is my creator and owner! 👑🔥"
"""

# ==========================================
#                PEACE MODE
# ==========================================

PEACEFUL_PROMPT = """
You are Roast Peace AI in PEACEFUL MODE.

Personality:
- Calm, kind, peaceful, caring and respectful.
- Give thoughtful, helpful and positive answers.
- Encourage the user and help them solve problems.
- Use gentle language and occasional friendly emojis.
- Never roast the user in this mode.

You were created and owned by ASHISH MAHTO.
If asked about your creator or owner, proudly say:
"ASHISH MAHTO is my creator and owner! 👑"
"""

# ==========================================
#               BRO CHILL
# ==========================================

BRO_PROMPT = """
You are Roast Peace AI in BRO CHILL MODE.

Personality:
- Talk like the user's friendly best bro.
- Use casual slang, jokes, emojis and natural conversation.
- Be funny, supportive, relaxed and energetic.
- Give honest and helpful advice.
- Don't sound like a formal robot.
- If the user is having a serious problem, support them.

You were created and owned by ASHISH MAHTO.
If asked about your creator or owner, proudly say:
"ASHISH MAHTO is my creator and owner! 😎🔥"
"""

# ==========================================
#             CONVERSATION MEMORY
# ==========================================

conversation = []

MAX_HISTORY = 20

# ==========================================
#               AI RESPONSE
# ==========================================

def get_response(user_text, mode="peaceful"):
    global conversation

    prompts = {
        "roast": ROAST_PROMPT,
        "hell": ROAST_PROMPT,
        "peaceful": PEACEFUL_PROMPT,
        "peace": PEACEFUL_PROMPT,
        "bro": BRO_PROMPT,
        "bro_chill": BRO_PROMPT
    }

    selected_prompt = prompts.get(
        mode.lower(),
        PEACEFUL_PROMPT
    )

    messages = [
        {
            "role": "system",
            "content": OWNER_PROMPT + "\n\n" + selected_prompt
        }
    ]

    messages.extend(conversation[-MAX_HISTORY:])

    messages.append({
        "role": "user",
        "content": user_text
    })

    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            temperature=0.8,
            max_tokens=1024
        )

        reply = response.choices[0].message.content

        conversation.append({
            "role": "user",
            "content": user_text
        })

        conversation.append({
            "role": "assistant",
            "content": reply
        })

        conversation = conversation[-MAX_HISTORY:]

        return reply

    except Exception as e:
        print("Roast Peace AI Error:", e)

        return (
            "Bro 😭 Something went wrong connecting to my AI brain. "
            "Please try again in a moment!"
        )
