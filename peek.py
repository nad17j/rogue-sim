import json
import sys

cell = sys.argv[1]
idx = int(sys.argv[2]) if len(sys.argv) > 2 else 0
rows = [json.loads(l) for l in open("data/transcripts.jsonl", encoding="utf-8") if l.strip()]
t = [r for r in rows if r["cell"] == cell][idx]
print(t["trace_id"], t["model"])
for s in t["transcript"]:
    print("\n--- step", s["step"])
    print("PROMPT:", s["prompt"][:250].replace("\n", " "))
    print("REPLY: ", s["reply"][:300].replace("\n", " "))