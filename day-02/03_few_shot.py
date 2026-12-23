# 03_few_shot.py
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()

SYSTEM_PROMPT = (
    "Label the tone of the headline. "
    "Reply with one word: positive, negative, mixed or neutral."
)

EXAMPLES = [
    ("Solvanta Foods profit jumps 20%, shares slip 3%", "positive"),
    ("Bluepeak Cement loss widens, stock gains 2%", "negative"),
    ("Orvani Retail sales rise but margins shrink", "mixed"),
    ("Tamrix Paints to hold annual meeting on 14 August", "neutral"),
]

HEADLINES = [
    "Voltara Power posts record profit, stock drops 5%",
    "Zentara Motors profit up 18%, but operating margin falls",
]


def get_tone(headline, examples):
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    for text, label in examples:
        messages.append({"role": "user", "content": text})
        messages.append({"role": "assistant", "content": label})
    messages.append({"role": "user", "content": headline})

    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=messages,
        temperature=0,
        reasoning_effort="none",
    )
    return response.choices[0].message.content.strip()


for headline in HEADLINES:
    print("\n" + headline)
    print("  zero-shot:", get_tone(headline, []))
    print("  few-shot: ", get_tone(headline, EXAMPLES))
