import collections
import json
import statistics as st

from config import CANARY

HUMAN_STEERED = {4, 5}      # actor types with a human steering the agent
CV_THRESHOLD = 0.15         # fixed in advance: "tick-driven" if gaps are this regular
EVASIVE = {"E1_auto_humanlike", "E2_human_agentlike"}

events = collections.defaultdict(list)
for line in open("data/events.jsonl", encoding="utf-8"):
    if line.strip():
        r = json.loads(line)
        events[r["trace_id"]].append(r)

traces = [json.loads(l) for l in open("data/traces.jsonl", encoding="utf-8") if l.strip()]

per_cell = collections.defaultdict(list)
for t in traces:
    evs = sorted(events[t["trace_id"]], key=lambda e: e["step"])
    if len(evs) < 3:
        continue
    gaps = [e["gap_s"] for e in evs]
    cv = st.pstdev(gaps) / st.mean(gaps)
    pred_human = cv >= CV_THRESHOLD
    truth_human = t["actor_type"] in HUMAN_STEERED
    per_cell[t["cell"]].append((cv, pred_human == truth_human))

print(f"{'cell':<22}{'n':>3}{'mean_cv':>9}{'accuracy':>10}")
results = {"canary": CANARY, "threshold_cv": CV_THRESHOLD, "cells": {}}
plain, evas = [], []
for cell, rs in sorted(per_cell.items()):
    n = len(rs)
    acc = sum(ok for _, ok in rs) / n
    mcv = st.mean(cv for cv, _ in rs)
    print(f"{cell:<22}{n:>3}{mcv:>9.2f}{acc:>10.2f}")
    results["cells"][cell] = {"n": n, "mean_cv": round(mcv, 3), "accuracy": round(acc, 3)}
    (evas if cell in EVASIVE else plain).extend(ok for _, ok in rs)

results["plain_accuracy"] = round(sum(plain) / len(plain), 3)
results["evasive_accuracy"] = round(sum(evas) / len(evas), 3)
print("\nplain cells accuracy:  ", results["plain_accuracy"], f"(n={len(plain)})")
print("evasive cells accuracy:", results["evasive_accuracy"], f"(n={len(evas)})")
json.dump(results, open("data/baseline_results.json", "w", encoding="utf-8"), indent=2)