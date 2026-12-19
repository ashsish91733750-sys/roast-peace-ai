
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="theme-color" content="#080b12">
<meta name="description" content="Roast Peace AI — Your AI. Your Mood. Your World.">
<link rel="manifest" href="/static/manifest.webmanifest">
<link rel="apple-touch-icon" href="/static/icons/icon-192.png">
<title>Roast Peace AI</title>

<style>
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: Arial, Helvetica, sans-serif;
    background: #080b12;
    color: white;
    min-height: 100vh;
    overflow-x: hidden;
}

.main-layout {
    display: grid;
    grid-template-columns: 1fr minmax(340px, 620px) 1fr;
    min-height: 100vh;
}

/* =================================
   SIDE WORLDS
================================= */

.side {
    position: relative;
    min-height: 100vh;
    overflow: hidden;
    background-size: cover;
    background-position: center;
}

.hell {
    background:
        linear-gradient(
            rgba(15, 0, 0, 0.30),
            rgba(20, 0, 0, 0.60)
        ),
        url("https://images.unsplash.com/photo-1623059570754-5462839e76a7?auto=format&fit=crop&fm=jpg&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&ixlib=rb-4.1.0&q=80&w=1800");

    background-size: cover;
    background-position: center;
}

.peace {
    background:
        linear-gradient(
            rgba(0, 15, 10, 0.15),
            rgba(0, 20, 10, 0.40)
        ),
        url("https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?auto=format&fit=crop&w=1800&q=85");

    background-size: cover;
    background-position: center;
}

.side::after {
    content: "";
    position: absolute;
    inset: 0;
    pointer-events: none;
}

.hell::after {
    background: linear-gradient(
        180deg,
        rgba(255, 50, 0, 0.08),
        rgba(0, 0, 0, 0.20)
    );
}

.peace::after {
    background: linear-gradient(
        180deg,
        rgba(0, 150, 100, 0.05),
        rgba(0, 0, 0, 0.10)
    );
}

.side-title {
    position: relative;
    z-index: 3;
    text-align: center;
    padding: 30px 10px;
    font-size: 30px;
    font-weight: bold;
    text-shadow: 0 0 20px black;
}

.hell .side-title {
    color: #ff8a43;
    text-shadow: 0 0 20px #ff2600;
}

.peace .side-title {
    color: #a5ffca;
    text-shadow: 0 0 20px #008c55;
}

/* =================================
   FLOATING FEATHERS
   PRESERVED ANIMATION
================================= */

.feather {
    position: absolute;
    z-index: 2;
    pointer-events: none;
    font-size: 24px;
    opacity: 0.8;
    animation: featherFloat linear infinite;
}

.hell .feather {
    filter: drop-shadow(0 0 8px orange);
}

.peace .feather {
    filter: drop-shadow(0 0 8px lightgreen);
}

@keyframes featherFloat {
    0% {
        transform: translateY(110vh) rotate(0deg);
        opacity: 0;
    }

    10% {
        opacity: 0.8;
    }

    50% {
        transform: translateY(50vh) rotate(180deg);
    }

    90% {
        opacity: 0.8;
    }

    100% {
        transform: translateY(-15vh) rotate(360deg);
        opacity: 0;
    }
}

/* =================================
   CENTER CHAT AREA
================================= */

.center {
    position: relative;
    z-index: 5;
    background: rgba(8, 11, 20, 0.97);
    padding: 25px;
    display: flex;
    flex-direction: column;
    min-height: 100vh;
    box-shadow: 0 0 40px black;
}

header {
    text-align: center;
    margin-bottom: 20px;
}

header h1 {
    font-size: 36px;
    background: linear-gradient(
        90deg,
        #ff5722,
        #ffffff,
        #53e8a4
    );
    -webkit-background-clip: text;
    background-clip: text;
    color: transparent;
}

header p {
    color: #aaa;
    margin-top: 8px;
}

.owner {
    margin-top: 8px;
    color: #ffd36a;
    font-size: 13px;
}

/* =================================
   MODE CARDS
================================= */

.modes {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 10px;
    margin-bottom: 20px;
}

.mode-card {
    border: 1px solid #333;
    border-radius: 14px;
    padding: 15px 8px;
    text-align: center;
    cursor: pointer;
    transition: 0.3s;
    background: #141824;
}

.mode-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 0 20px #555;
}

.mode-card h3 {
    font-size: 15px;
    margin-bottom: 6px;
}

.mode-card p {
    font-size: 11px;
    color: #aaa;
}

.roast-card {
    border-color: #ff5722;
}

.roast-card:hover,
.roast-card.active {
    background: #3b150e;
    box-shadow: 0 0 20px #ff4500;
}

.peace-card {
    border-color: #2edc91;
}

.peace-card:hover,
.peace-card.active {
    background: #0d3022;
    box-shadow: 0 0 20px #00aa66;
}

.bro-card {
    border-color: #7c83ff;
}

.bro-card:hover,
.bro-card.active {
    background: #202044;
    box-shadow: 0 0 20px #7777ff;
}

/* =================================
   CHAT BOX
================================= */

.chat-box {
    flex: 1;
    min-height: 300px;
    max-height: 55vh;
    overflow-y: auto;
    background: #0c101a;
    border: 1px solid #292f40;
    border-radius: 15px;
    padding: 15px;
}

.message {
    padding: 12px 15px;
    margin-bottom: 12px;
    border-radius: 12px;
    line-height: 1.5;
    white-space: pre-wrap;
    overflow-wrap: anywhere;
}

.user-message {
    background: #252e46;
    margin-left: 15%;
}

.ai-message {
    background: #171d29;
    border: 1px solid #2d3546;
    margin-right: 10%;
}

.chat-form {
    display: flex;
    gap: 10px;
    margin-top: 15px;
}

#messageInput {
    flex: 1;
    padding: 14px;
    border-radius: 12px;
    border: 1px solid #343b50;
    background: #141824;
    color: white;
    outline: none;
    font-size: 15px;
}

#messageInput:focus {
    border-color: #7c83ff;
}

#sendButton {
    padding: 14px 20px;
    border: none;
    border-radius: 12px;
    background: linear-gradient(135deg, #ff5722, #6c63ff);
    color: white;
    font-weight: bold;
    cursor: pointer;
}

#sendButton:hover {
    opacity: 0.85;
}

#sendButton:disabled {
    opacity: 0.5;
    cursor: wait;
}

footer {
    text-align: center;
    margin-top: 18px;
    font-size: 12px;
    color: #777;
}

/* =================================
   MOBILE RESPONSIVE
================================= */

@media (max-width: 900px) {
    .main-layout {
        grid-template-columns: 1fr;
    }

    .side {
        min-height: 180px;
    }

    .center {
        min-height: 85vh;
    }

    .chat-box {
        max-height: 60vh;
    }

    .side-title {
        font-size: 25px;
    }
}

@media (max-width: 450px) {
    .center {
        padding: 15px;
    }

    header h1 {
        font-size: 29px;
    }

    .mode-card h3 {
        font-size: 12px;
    }

    .mode-card p {
        font-size: 10px;
    }
}
</style>
</head>

<body>

<div class="main-layout">

    <!-- HELL ROAST WORLD -->
    <section class="side hell" id="hellWorld">
        <h2 class="side-title">🔥 HELL ROAST 🔥</h2>
    </section>

    <!-- CHATBOT CENTER -->
    <main class="center">

        <header>
            <h1>ROAST PEACE AI</h1>
            <p>Your AI. Your Mood. Your World.</p>
            <div class="owner">
                Created & Owned by ASHISH MAHTO 👑
            </div>
        </header>

        <!-- MODE SELECTION -->
        <div class="modes">

            <div class="mode-card roast-card active"
                 onclick="selectMode('roast', this)">
                <h3>🔥 Hell Roast</h3>
                <p>Savage Mode</p>
            </div>

            <div class="mode-card peace-card"
                 onclick="selectMode('peaceful', this)">
                <h3>🕊️ Peace</h3>
                <p>Calm Mode</p>
            </div>

            <div class="mode-card bro-card"
                 onclick="selectMode('bro', this)">
                <h3>😎 Bro Chill</h3>
                <p>Friendly Mode</p>
            </div>

        </div>

        <!-- CHAT -->
        <div class="chat-box" id="chatBox">

            <div class="message ai-message">
                🔥 Welcome to Roast Peace AI!

                I was created and owned by ASHISH MAHTO.

                Choose a mode and let's chat!
            </div>

        </div>

        <form class="chat-form" id="chatForm">

            <input
                type="text"
                id="messageInput"
                placeholder="Talk to your AI bro..."
                autocomplete="off"
                required
            >

            <button type="submit" id="sendButton">
                SEND
            </button>

        </form>

        <footer>
            Roast Peace AI © 2026 | ASHISH MAHTO
        </footer>

    </main>

    <!-- PEACEFUL WORLD -->
    <section class="side peace" id="peaceWorld">
        <h2 class="side-title">🌲 PEACEFUL WORLD 🌲</h2>
    </section>

</div>

<script>

/* =================================
   FLOATING FEATHERS
================================= */

function createFeathers(worldId, amount) {

    const world = document.getElementById(worldId);

    for (let i = 0; i < amount; i++) {

        const feather = document.createElement("div");

        feather.className = "feather";
        feather.innerHTML = "🪶";

        feather.style.left = Math.random() * 100 + "%";

        feather.style.animationDuration =
            (8 + Math.random() * 15) + "s";

        feather.style.animationDelay =
            (-Math.random() * 20) + "s";

        feather.style.fontSize =
            (15 + Math.random() * 20) + "px";

        world.appendChild(feather);
    }
}

createFeathers("hellWorld", 20);
createFeathers("peaceWorld", 20);

/* =================================
   CHAT MODE
================================= */

let currentMode = "roast";

function selectMode(mode, card) {

    currentMode = mode;

    document.querySelectorAll(".mode-card")
        .forEach(element => {
            element.classList.remove("active");
        });

    card.classList.add("active");
}

/* =================================
   CHAT SYSTEM
================================= */

const chatForm = document.getElementById("chatForm");
const messageInput = document.getElementById("messageInput");
const chatBox = document.getElementById("chatBox");
const sendButton = document.getElementById("sendButton");

function addMessage(text, className) {

    const message = document.createElement("div");

    message.className = "message " + className;

    message.textContent = text;

    chatBox.appendChild(message);

    chatBox.scrollTop = chatBox.scrollHeight;
}

chatForm.addEventListener("submit", async function(event) {

    event.preventDefault();

    const userMessage = messageInput.value.trim();

    if (!userMessage) return;

    addMessage(userMessage, "user-message");

    messageInput.value = "";

    sendButton.disabled = true;
    sendButton.textContent = "...";

    try {

        const response = await fetch("/chat", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                message: userMessage,
                mode: currentMode
            })

        });

        const data = await response.json();

        if (data.response) {

            addMessage(data.response, "ai-message");

        } else if (data.reply) {

            addMessage(data.reply, "ai-message");

        } else {

            addMessage(
                "Bro, I received an unexpected response!",
                "ai-message"
            );

        }

    } catch (error) {

        addMessage(
            "Connection error! Please try again.",
            "ai-message"
        );

    }

    sendButton.disabled = false;
    sendButton.textContent = "SEND";

    messageInput.focus();

});

</script>

<script>
if ("serviceWorker" in navigator) {
  window.addEventListener("load", () => {
    navigator.serviceWorker.register("/service-worker.js").catch((error) => {
      console.error("Service worker registration failed:", error);
    });
  });
}
</script>

</body>
</html>
