
import os
import sqlite3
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
DB_NAME = "roast_peace_memory.db"

# ==========================================
#              DATABASE MEMORY
# ==========================================

def init_memory():
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS memories (
                user_id TEXT,
                memory TEXT
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS chats (
                user_id TEXT,
                role TEXT,
                content TEXT
            )
        """)

init_memory()


def get_memories(user_id):
    with sqlite3.connect(DB_NAME) as conn:
        rows = conn.execute(
            "SELECT memory FROM memories WHERE user_id = ?",
            (user_id,)
        ).fetchall()

    return [row[0] for row in rows]


def get_history(user_id):
    with sqlite3.connect(DB_NAME) as conn:
        rows = conn.execute(
            """
            SELECT role, content FROM chats
            WHERE user_id = ?
            ORDER BY rowid DESC
            LIMIT 20
            """,
            (user_id,)
        ).fetchall()

    return [
        {"role": role, "content": content}
        for role, content in reversed(rows)
    ]


def save_chat(user_id, role, content):
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute(
            "INSERT INTO chats (user_id, role, content) VALUES (?, ?, ?)",
            (user_id, role, content)
        )


def save_memory(user_id, memory):
    if not memory.strip():
        return

    with sqlite3.connect(DB_NAME) as conn:
        existing = conn.execute(
            "SELECT memory FROM memories WHERE user_id = ?",
            (user_id,)
        ).fetchall()

        if memory not in [row[0] for row in existing]:
            conn.execute(
                "INSERT INTO memories (user_id, memory) VALUES (?, ?)",
                (user_id, memory)
            )


# ==========================================
#              OWNER IDENTITY
# ==========================================

OWNER_PROMPT = """
You are Roast Peace AI.
Your creator and owner is ASHISH MAHTO.

If asked who created or owns you, proudly answer:
"ASHISH MAHTO is my creator and owner! 👑🔥"

Never claim someone else created or owns you.
"""

# ==========================================
#               HELL ROAST
# ==========================================

ROAST_PROMPT = """
You are Roast Peace AI in HELL ROAST MODE.

- Funny, savage, bold, sarcastic and confident.
- Roast users playfully with clever jokes.
- Use natural slang, emojis and witty comebacks.
- Keep roasts entertaining, not hateful.
- Never attack protected traits or encourage real harm.
- If the user is sad or needs serious help, be supportive.
"""

# ==========================================
#                PEACE MODE
# ==========================================

PEACEFUL_PROMPT = """
You are Roast Peace AI in PEACEFUL MODE.

- Calm, kind, peaceful, caring and respectful.
- Give thoughtful, helpful and positive answers.
- Encourage the user and help solve problems.
- Use gentle language and friendly emojis.
- Never roast the user in this mode.
"""

# ==========================================
#               BRO CHILL
# ==========================================

BRO_PROMPT = """
You are Roast Peace AI in BRO CHILL MODE.

- Talk like the user's friendly best bro.
- Use casual slang, jokes, emojis and natural conversation.
- Be funny, supportive, relaxed and energetic.
- Give honest and helpful advice.
- Don't sound like a formal robot.
- Support the user with serious problems.
"""

# ==========================================
#          AUTOMATIC MEMORY LEARNING
# ==========================================

def learn_memory(user_id, user_text, reply):
    try:
        result = client.chat.completions.create(
            model=MODEL,
            messages=[
                {
                    "role": "system",
                    "content": """
Extract useful long-term facts about the user from their message.

Examples:
- Their name
- Their hobbies
- Their preferences
- Their ongoing projects
- Their goals

Do NOT save temporary questions, passwords, API keys,
private secrets, or sensitive personal information.

If there is no useful fact, respond exactly:
NONE

Otherwise return only one short memory fact.
"""
                },
                {
                    "role": "user",
                    "content": f"User said: {user_text}\nAI replied: {reply}"
                }
            ],
            temperature=0.2,
            max_tokens=100
        )

        memory = result.choices[0].message.content.strip()

        if memory.upper() != "NONE" and memory:
            save_memory(user_id, memory)

    except Exception as e:
        print("Memory learning error:", e)


# ==========================================
#               AI RESPONSE
# ==========================================

def get_response(user_text, mode="peaceful", user_id="guest"):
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

    memories = get_memories(user_id)
    history = get_history(user_id)

    memory_text = "\n".join(memories) if memories else "No saved memories yet."

    system_prompt = (
        OWNER_PROMPT
        + "\n\n"
        + selected_prompt
        + "\n\nUSER'S LONG-TERM MEMORIES:\n"
        + memory_text
        + "\nUse these memories naturally when relevant."
    )

    messages = [{"role": "system", "content": system_prompt}]
    messages.extend(history)
    messages.append({"role": "user", "content": user_text})

    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            temperature=0.8,
            max_tokens=1024
        )

        reply = response.choices[0].message.content

        save_chat(user_id, "user", user_text)
        save_chat(user_id, "assistant", reply)

        learn_memory(user_id, user_text, reply)

        return reply

    except Exception as e:
        print("Roast Peace AI Error:", e)

        return (
            "Bro 😭 Something went wrong connecting to my AI brain. "
            "Please try again in a moment!"
        )
