import asyncio
import json
import os
import sys

from agent import run_trace
from config import BULK_PER_CELL, CELLS, COMPARE_CELLS, COMPARE_PER_CELL_PER_MODEL

BULK_ALT_PER_CELL = 2


def done_keys():
    keys = set()
    if os.path.exists("data/traces.jsonl"):
        with open("data/traces.jsonl", encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    cell, mk, seed, _ = json.loads(line)["trace_id"].split("-")
                    keys.add((cell, mk, int(seed)))
    return keys


def jobs(tier):
    out = []
    if tier == "bulk_main":
        for seed in range(BULK_PER_CELL):
            for cell in CELLS:
                out.append((cell, "bulk_main", seed))
    elif tier == "compare":
        for seed in range(COMPARE_PER_CELL_PER_MODEL):
            for mk in ("compare_a", "compare_b"):
                for cell in COMPARE_CELLS:
                    out.append((cell, mk, 1000 + seed))
    elif tier == "bulk_alt":
        for seed in range(BULK_ALT_PER_CELL):
            for cell in CELLS:
                out.append((cell, "bulk_alt", 2000 + seed))
    return out


async def main(tier):
    done = done_keys()
    todo = [j for j in jobs(tier) if j not in done]
    print(f"{len(todo)} traces to run for tier '{tier}' ({len(done)} already done overall)")
    fails = 0
    for i, (cell, mk, seed) in enumerate(todo, 1):
        print(f"[{i}/{len(todo)}] {cell} {mk} seed={seed}", flush=True)
        try:
            trace, _ = await run_trace(cell, mk, seed)
            fails = 0
            print(f"    events={trace['n_events']} parse_failures={trace['parse_failures']} "
                  f"sensor={trace['sensor']}", flush=True)
        except Exception as e:
            print("    FAILED:", str(e)[:200], flush=True)
            fails += 1
            if fails >= 2:
                print("stopping: model looks unavailable", flush=True)
                break


if __name__ == "__main__":
    asyncio.run(main(sys.argv[1]))