# 01_vague_prompt.py
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()

with open("article.txt", encoding="utf-8") as f:
    article = f.read()

response = client.chat.completions.create(
    model=os.getenv("MODEL"),
    messages=[
        {"role": "user", "content": "Tell me about this article: " + article}
    ],
)

print(response.choices[0].message.content)
