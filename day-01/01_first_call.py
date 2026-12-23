# 01_first_call.py
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()  # reads OPENAI_API_KEY from the environment

response = client.chat.completions.create(
    model=os.getenv("MODEL"),
    messages=[
        {"role": "user", "content": "Explain generative AI in two sentences."}
    ],
)

print(response.choices[0].message.content)
print("\nTokens used:", response.usage.total_tokens)
