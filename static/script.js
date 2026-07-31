// static/script.js
let threadId = localStorage.getItem('threadId') || null;

const chatBox = document.getElementById('chat-box');
const userInput = document.getElementById('user-input');
const sendBtn = document.getElementById('send-btn');
const debugPanel = document.getElementById('debug-panel');
const debugOutput = document.getElementById('debug-output');
const threadIdSpan = document.getElementById('thread-id');

if (threadId) {
    threadIdSpan.textContent = `Session: ${threadId.substring(0, 8)}...`;
} else {
    threadIdSpan.textContent = 'New session';
}

function appendMessage(role, content) {
    const msgDiv = document.createElement('div');
    msgDiv.classList.add('message', role);
    msgDiv.textContent = content;
    chatBox.appendChild(msgDiv);
    chatBox.scrollTop = chatBox.scrollHeight;
}

// function showDebug(debug) {
//     if (debug) {
//         debugPanel.style.display = 'block';
//         // Pretty-print JSON with 2 spaces
//         debugOutput.textContent = JSON.stringify(debug, null, 2);
//     } else {
//         debugPanel.style.display = 'none';
//     }
// }

async function sendMessage() {
    const message = userInput.value.trim();
    if (!message) return;

    // Disable input during request
    userInput.disabled = true;
    sendBtn.disabled = true;

    // Show user message
    appendMessage('user', message);
    userInput.value = '';

    try {
        const response = await fetch('/chat', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                message: message,
                thread_id: threadId
            })
        });

        if (!response.ok) {
            throw new Error(`HTTP error ${response.status}`);
        }

        const data = await response.json();

        // Store thread_id for future requests
        threadId = data.thread_id;
        localStorage.setItem('threadId', threadId);
        threadIdSpan.textContent = `Session: ${threadId.substring(0, 8)}...`;

        // Show assistant reply
        appendMessage('assistant', data.reply);

        // Show debug info
        // showDebug(data.debug);

    } catch (error) {
        appendMessage('assistant', '⚠️ Oops, something went wrong. Please try again later.');
        console.error('Error:', error);
    } finally {
        userInput.disabled = false;
        sendBtn.disabled = false;
        userInput.focus();
    }
}

// Event listeners
sendBtn.addEventListener('click', sendMessage);
userInput.addEventListener('keydown', (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        sendMessage();
    }
});

// Initial greeting (optional)
window.addEventListener('DOMContentLoaded', () => {
    if (!threadId) {
        // If no session, we can optionally show a welcome message
        // But we'll wait for the user to type.
    }
});
document.getElementById('toggle-debug').addEventListener('click', () => {
    const panel = document.getElementById('debug-panel');
    panel.style.display = panel.style.display === 'none' ? 'block' : 'none';
});