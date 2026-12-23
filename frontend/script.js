
const API_URL = "http://127.0.0.1:8000/chat";

const chatForm = document.getElementById("chat-form");
const messageInput = document.getElementById("message-input");
const sendButton = document.getElementById("send-button");
const chatMessages = document.getElementById("chat-messages");

const conversationId = crypto.randomUUID();

function addMessage(text, sender, sources = []) {
    const messageElement = document.createElement("div");
    messageElement.classList.add("message", `${sender}-message`);

    const avatar = document.createElement("div");
    avatar.classList.add("message-avatar");
    avatar.textContent = sender === "user" ? "U" : "S";

    const content = document.createElement("div");
    content.classList.add("message-content");

    const bubble = document.createElement("div");
    bubble.classList.add("message-bubble");

    // Use textContent to safely display user and AI messages.
    bubble.textContent = text;

    content.appendChild(bubble);

    if (sources.length > 0) {
        const sourceElement = document.createElement("div");
        sourceElement.classList.add("message-sources");
        sourceElement.textContent = `Sources: ${sources.join(", ")}`;
        content.appendChild(sourceElement);
    }

    messageElement.appendChild(avatar);
    messageElement.appendChild(content);

    chatMessages.appendChild(messageElement);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

chatForm.addEventListener("submit", async (event) => {
    event.preventDefault();

    const message = messageInput.value.trim();

    if (!message) {
        return;
    }

    addMessage(message, "user");

    messageInput.value = "";
    sendButton.disabled = true;
    sendButton.textContent = "Sending...";

    try {
        const response = await fetch(API_URL, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                message: message,
                conversation_id: conversationId
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(
                data.detail || "The server returned an error."
            );
        }

        const answerParts = data.answer.split("\n\nSources:");
        const answer = answerParts[0].trim();

        const sources = answerParts.length > 1
            ? answerParts[1]
                .split(",")
                .map(source => source.trim())
                .filter(Boolean)
            : [];

        addMessage(answer, "assistant", sources);

    } catch (error) {
        addMessage(
            `Sorry, something went wrong: ${error.message}`,
            "assistant"
        );

    } finally {
        sendButton.disabled = false;
        sendButton.textContent = "Send";
        messageInput.focus();
    }
});
