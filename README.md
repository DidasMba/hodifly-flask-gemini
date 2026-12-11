# Ask Gemini, hosted in Africa

A tiny Flask app that sends a question to the Gemini API, deployed on Hodi with Hodifly.

## Run locally

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
export GEMINI_API_KEY=your-key
python app.py
```

## Deploy on Hodifly

1. Push this repo to GitHub.
2. In cPanel, open Hodifly, connect GitHub and pick this repo, the `main` branch and your domain.
3. Add the environment variable `GEMINI_API_KEY` (never commit it).
4. Deploy. Every `git push` to `main` redeploys.

`passenger_wsgi.py` exposes the Flask app as `application`, which is what Hodi's Python runtime (Passenger) expects.
Health check: `/health` returns `ok`.
