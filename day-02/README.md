# Day 2: prompt engineering, messy stock news to clean JSON

The article and every company in these files are made up. For learning only, not investment advice.

## 1. Add your API key
Copy the `.env` file from your Day 1 folder into this one. Or make a copy of
`.env.example`, name it `.env`, and replace `your-key-here` with your OpenAI key.
Never commit this file.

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

    python 01_vague_prompt.py
    python 02_clear_prompt.py
    python 03_few_shot.py
    python 04_news_to_json.py

Run them from inside this folder, because they read `article.txt`.
Script 4 also saves its result to `news.json`.

## If you see an error
- `401 invalid_api_key`: the key in `.env` is wrong or still the placeholder.
- `429 insufficient_quota`: add credit under Billing in your OpenAI account.
- `FileNotFoundError: article.txt`: `cd` into this folder first.
- `ModuleNotFoundError`: activate `.venv`, then run the pip install line again.
