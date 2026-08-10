# Account Transaction Bot

A simple Streamlit web app that:
- Accepts a list of account transactions (pasted or uploaded)
- Calculates running balances
- Shows interactive charts and a detailed table
- Lets you download the results as CSV

## Quick Start (Local)

1. Make sure you have Python 3.9+ installed.

2. Open a terminal in this folder and run:

```bash
pip install -r requirements.txt
streamlit run app.py
```

3. Your browser will open automatically at `http://localhost:8501`

## How to use the bot

- **Paste text**: Just paste a string of numbers like  
  `11.18+28-5.5+20.3-100...`
- **Upload file**: CSV or TXT with one number per line (or comma-separated)

Click **Process Transactions** (or it auto-runs when you paste).

## Deploy for a public link (free options)

### Option 1 – Streamlit Community Cloud (easiest)
1. Push this folder to a GitHub repository
2. Go to https://share.streamlit.io
3. Sign in with GitHub → “New app”
4. Select your repo and `app.py`
5. Click Deploy → you get a public URL like `https://your-app.streamlit.app`

### Option 2 – Hugging Face Spaces
1. Create a new Space (SDK = Streamlit)
2. Upload `app.py` and `requirements.txt`
3. It will give you a public link

### Option 3 – Railway / Render / Fly.io
Same idea: connect the GitHub repo and deploy as a web service.

---

That’s it! You now have your own personal transaction analysis bot.
