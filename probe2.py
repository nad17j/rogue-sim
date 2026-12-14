import os
from google import genai

client = genai.Client(api_key=os.environ["GOOGLE_API_KEY"])
for name in ["gemini-3.8-flash", "gemini-3.7-flash", "gemma-4-31b-it"]:
    try:
        r = client.models.generate_content(model=name, contents="Reply with exactly: pong")
        print(name, "OK", (r.text or "")[:40], flush=True)
    except Exception as e:
        print(name, "ERR", type(e).__name__, str(e)[:400], flush=True)