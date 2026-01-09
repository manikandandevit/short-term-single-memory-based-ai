import utils.net
import utils.clients
import utils.http_session
import utils.transport
import utils.session
import json
import requests
from config import OPENROUTER_API_KEY, MODEL_NAME, API_URL

MEMORY_FILE = "memory.json"
MAX_MEMORY = 6   # short-term memory size


def load_memory():
    try:
        with open(MEMORY_FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []


def save_memory(memory):
    with open(MEMORY_FILE, "w") as f:
        json.dump(memory, f, indent=2)


def build_messages(memory, user_input):
    messages = [
        {
            "role": "system",
            "content": (
                "You are a single memory-based agentic AI. "
                "You remember past conversations and use them to give "
                "more personalized and context-aware responses."
            )
        }
    ]

    # Add recent memory
    for msg in memory[-MAX_MEMORY:]:
        messages.append(msg)

    # Add current user input
    messages.append({"role": "user", "content": user_input})

    return messages


def call_openrouter(messages):
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
        "HTTP-Referer": "http://localhost",
        "X-Title": "Single Memory-Based Agentic AI"
    }

    payload = {
        "model": MODEL_NAME,
        "messages": messages
    }

    response = requests.post(API_URL, headers=headers, json=payload)
    response.raise_for_status()

    return response.json()["choices"][0]["message"]["content"]


def chat():
    if not OPENROUTER_API_KEY:
        print("❌ OPENROUTER_API_KEY not set")
        return

    memory = load_memory()
    print("🧠 Single Memory-Based Agentic AI started")
    print("Type 'exit' to stop\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            print("👋 Goodbye")
            break

        messages = build_messages(memory, user_input)
        reply = call_openrouter(messages)

        print("Agent:", reply, "\n")

        # Save conversation to memory
        memory.append({"role": "user", "content": user_input})
        memory.append({"role": "assistant", "content": reply})

        save_memory(memory)


if __name__ == "__main__":
    chat()
