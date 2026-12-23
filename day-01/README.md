# Day 1: your first LLM call in Python

## 1. Add your API key
Make a copy of `.env.example` in this folder and name it `.env`.
Open `.env` and replace `your-key-here` with your OpenAI key. Never commit this file.
Create a key at https://platform.openai.com/api-keys. The account needs API credit.
Files starting with a dot can be hidden: on Mac press Cmd+Shift+. in Finder,
on Windows turn on View > Show > Hidden items. VS Code always shows them.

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

If PowerShell says running scripts is disabled, run this and activate again:

    Set-ExecutionPolicy -Scope Process Bypass

## 3. Run

    python 01_first_call.py
    python 02_tokens.py
    python 03_temperature.py
    python 04_chat_once.py
    python 04_chat_once_cricket.py

For both script 4 files, type: What is a Python decorator?

Script 2 needs no API key, but it downloads a small tokenizer file the first time.

## If you see an error
- `401 invalid_api_key`: the key in `.env` is wrong or still the placeholder.
- `429 insufficient_quota`: add credit under Billing in your OpenAI account.
- `ModuleNotFoundError`: activate `.venv`, then run the pip install line again.
