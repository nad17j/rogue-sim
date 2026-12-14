import os
from google import genai

client = genai.Client(api_key=os.environ["GOOGLE_API_KEY"])
try:
    r = client.models.generate_content(model="gemini-3.5-flash-lite", contents="Reply with exactly: pong")
    print("OK", (r.text or "")[:40])
except Exception as e:
    print("ERR", type(e).__name__, str(e)[:900])