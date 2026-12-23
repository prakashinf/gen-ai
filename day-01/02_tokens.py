# 02_tokens.py
import tiktoken

enc = tiktoken.get_encoding("o200k_base")

for text in ["Generative AI is powerful", "unbelievable", "నమస్తే", "def add(a, b): return a + b"]:
    tokens = enc.encode(text)
    pieces = [enc.decode([t]) for t in tokens]
    print(f"{text!r}: {len(tokens)} tokens -> {pieces}")
