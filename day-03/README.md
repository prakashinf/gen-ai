# Day 3: a chatbot with memory

The company and its numbers in `news.json` are made up. For learning only, not investment advice.

## 1. Add your API key
Copy the `.env` file from your Day 2 folder into this one, or copy `.env.example`
to `.env` and replace `your-key-here` with your OpenAI key.

## 2. Set up (once)
You need Python 3.10 or newer. Open a terminal in this folder.

Mac / Linux:

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

Windows (PowerShell):

    python -m venv .venv
    .venv\Scripts\activate
    pip install -r requirements.txt

## 3. Run

    python 01_no_memory.py
    python 02_full_memory.py
    python 03_sliding_window.py
    python 04_stock_chatbot.py

Script 1 needs no typing. For scripts 2 and 3, type these one at a time:

    Hi, I'm Asha. I'm studying Zentara Motors.
    What does net profit mean?
    Explain it with a tea shop example.
    What is my name?
    exit

For script 4, type these:

    Hi, I'm Asha. I'm a beginner, so please explain things simply.
    What was Zentara's net profit?
    What was it a year ago?
    Did they announce a dividend?
    Should I buy this stock?
    exit

Then start script 4 again and ask:

    What do you remember about me?

Script 4 saves the chat to `memory.json`. Type `forget` to clear it.
Don't type passwords or other private details, because the file is plain text.

## If you see an error
- `401 invalid_api_key`: the key in `.env` is wrong or still the placeholder.
- `429 insufficient_quota`: add credit under Billing in your OpenAI account.
- `FileNotFoundError: news.json`: `cd` into this folder first.
- `ModuleNotFoundError`: activate `.venv`, then run the pip install line again.
