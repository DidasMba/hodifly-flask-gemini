import os

from flask import Flask, render_template_string, request

app = Flask(__name__)

PAGE = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Ask Gemini, hosted in Africa</title>
  <style>
    body { font-family: system-ui, sans-serif; max-width: 640px; margin: 40px auto; padding: 0 16px; color: #1f1633; }
    h1 { font-size: 1.6rem; }
    textarea { width: 100%; height: 110px; font: inherit; padding: 10px; box-sizing: border-box; }
    button { margin-top: 10px; padding: 10px 18px; font: inherit; background: #2b1a4a; color: #fff; border: 0; border-radius: 8px; cursor: pointer; }
    .answer { margin-top: 24px; padding: 16px; background: #f4f1fa; border-radius: 8px; white-space: pre-wrap; }
    .note { color: #8a2c2c; }
    footer { margin-top: 40px; font-size: .85rem; color: #666; }
  </style>
</head>
<body>
  <h1>Ask Gemini, hosted in Africa</h1>
  <form method="post">
    <textarea name="question" placeholder="Ask anything...">{{ question }}</textarea>
    <button type="submit">Ask</button>
  </form>
  {% if error %}<p class="note">{{ error }}</p>{% endif %}
  {% if answer %}<div class="answer">{{ answer }}</div>{% endif %}
  <footer>v2 · Flask + Gemini API, deployed with Hodifly on every git push.</footer>
</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def index():
    question, answer, error = "", "", ""
    if request.method == "POST":
        question = request.form.get("question", "").strip()
        if not question:
            error = "Type a question first."
        elif not os.environ.get("GEMINI_API_KEY"):
            error = "GEMINI_API_KEY is not set. Add it in Hodifly's environment variables, then redeploy."
        else:
            try:
                from google import genai
                from google.genai import types

                client = genai.Client()  # reads GEMINI_API_KEY from the environment
                response = client.models.generate_content(
                    model=os.environ.get("GEMINI_MODEL", "gemini-3.6-flash"),
                    contents=question,
                    config=types.GenerateContentConfig(
                        system_instruction=(
                            "Answer in plain text only, with no Markdown symbols "
                            "(no #, *, or bullet lists). Keep it under 5 short sentences."
                        ),
                    ),
                )
                answer = response.text
            except Exception as exc:  # show the error during the demo instead of a blank 500
                error = f"Gemini call failed: {exc}"
    return render_template_string(PAGE, question=question, answer=answer, error=error)


@app.route("/health")
def health():
    return "ok"


if __name__ == "__main__":
    app.run(debug=True)
