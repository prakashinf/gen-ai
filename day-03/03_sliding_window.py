# 03_sliding_window.py
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()

SYSTEM_PROMPT = (
    "You are a friendly study partner. Answer in one or two short sentences. "
    "If you can't see something in this chat, say you don't know it. "
    "Don't use the user's name unless they ask for it."
)
MAX_TURNS = 2

history = []

while True:
    question = input("\nYou: ").strip()
    if question.lower() == "exit":
        break
    if not question:
        continue

    recent = history[-MAX_TURNS * 2:]
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        *recent,
        {"role": "user", "content": question},
    ]

    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=messages,
        temperature=0.3,
        reasoning_effort="none",
    )
    answer = response.choices[0].message.content

    history.append({"role": "user", "content": question})
    history.append({"role": "assistant", "content": answer})

    print("Bot:", answer)
    print(f"[saved {len(history)}, sent {len(messages)}, {response.usage.prompt_tokens} input tokens]")
