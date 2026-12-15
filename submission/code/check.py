import collections
import json


def load(p):
    rows, bad = [], 0
    for i, l in enumerate(open(p, encoding="utf-8"), 1):
        if not l.strip():
            continue
        try:
            rows.append(json.loads(l))
        except json.JSONDecodeError:
            bad += 1
            print("BAD LINE", p, i)
    return rows, bad


t, b1 = load("data/traces.jsonl")
e, b2 = load("data/events.jsonl")
s, b3 = load("data/transcripts.jsonl")
tid = {r["trace_id"] for r in t}
eid = collections.Counter(r["trace_id"] for r in e)
sid = {r["trace_id"] for r in s}
print("traces:", len(t), "unique:", len(tid), "transcripts:", len(sid), "bad lines:", b1 + b2 + b3)
print("events without a trace:", set(eid) - tid)
print("traces without a transcript:", tid - sid)
print("event-count mismatches:", [r["trace_id"] for r in t if eid[r["trace_id"]] != r["n_events"]])