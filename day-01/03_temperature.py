# 03_temperature.py
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()
prompt = "Give me a name for a coffee shop run by programmers. Reply with the name only."

for temp in [0.0, 1.2]:
    print(f"\n--- temperature={temp} ---")
    for _ in range(3):
        r = client.chat.completions.create(
            model=os.getenv("MODEL"),
            messages=[{"role": "user", "content": prompt}],
            temperature=temp,
            max_completion_tokens=20,
            reasoning_effort="none",
        )
        print(r.choices[0].message.content.strip())
