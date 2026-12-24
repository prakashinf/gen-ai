# 02_full_memory.py
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()

SYSTEM_PROMPT = "You are a friendly study partner. Answer in one or two short sentences."

messages = [{"role": "system", "content": SYSTEM_PROMPT}]

while True:
    question = input("\nYou: ").strip()
    if question.lower() == "exit":
        break
    if not question:
        continue

    messages.append({"role": "user", "content": question})

    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=messages,
        temperature=0.3,
        reasoning_effort="none",
    )
    answer = response.choices[0].message.content

    messages.append({"role": "assistant", "content": answer})

    print("Bot:", answer)
    print(f"[{len(messages)} messages, {response.usage.prompt_tokens} input tokens]")
