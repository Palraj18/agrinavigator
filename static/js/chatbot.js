function toggleChat() {
    const bot = document.getElementById("chatbot");
    const toggle = document.getElementById("chatbot-toggle");

    if (bot.style.display === "flex") {
        bot.style.display = "none";
        toggle.classList.remove("active");
    } else {
        bot.style.display = "flex";
        toggle.classList.add("active");
        document.getElementById("chat-input").focus();
    }
}

function sendMessage() {
    const input = document.getElementById("chat-input");
    const msg = input.value.trim();
    if (!msg) return;

    const chatBody = document.getElementById("chat-body");

    // User message
    const userDiv = document.createElement("div");
    userDiv.className = "user-msg";
    userDiv.textContent = msg;
    chatBody.appendChild(userDiv);

    input.value = "";
    chatBody.scrollTop = chatBody.scrollHeight;

    // Typing indicator
    const typingDiv = document.createElement("div");
    typingDiv.className = "bot-msg typing";
    typingDiv.textContent = "🤖 Typing...";
    chatBody.appendChild(typingDiv);
    chatBody.scrollTop = chatBody.scrollHeight;

    fetch("/ai-chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: msg })
    })
    .then(res => res.json())
    .then(data => {
        typingDiv.remove();

        const botDiv = document.createElement("div");
        botDiv.className = "bot-msg";
        botDiv.textContent = data.reply;
        chatBody.appendChild(botDiv);

        chatBody.scrollTop = chatBody.scrollHeight;
    })
    .catch(() => {
        typingDiv.textContent = "⚠️ AI service unavailable.";
    });
}

/* Send message on Enter key */
document.addEventListener("DOMContentLoaded", () => {
    const input = document.getElementById("chat-input");
    if (input) {
        input.addEventListener("keypress", function (e) {
            if (e.key === "Enter") {
                sendMessage();
            }
        });
    }
});
