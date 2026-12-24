# 01_no_memory.py
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()


def ask(question):
    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[{"role": "user", "content": question}],
    )
    return response.choices[0].message.content


print("Bot:", ask("Hi, I'm Asha. I'm studying a company called Zentara Motors."))
print("Bot:", ask("What is my name, and which company am I studying?"))
