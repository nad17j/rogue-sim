def sub(path, old, new):
    s = open(path, encoding="utf-8").read()
    assert s.count(old) == 1, f"{path}: expected 1 match, found {s.count(old)} for {old[:50]!r}"
    open(path, "w", encoding="utf-8").write(s.replace(old, new))

# agent.py: discard a trace if the model was unavailable for 3+ steps
sub("agent.py",
    '    trace_id = f"{cell}-{model_key}-{seed}-{uuid.uuid4().hex[:6]}"',
    '    if sum(1 for t in transcript if not t["reply"]) >= 3:\n'
    '        raise RuntimeError("model unavailable, discarding trace")\n'
    '    trace_id = f"{cell}-{model_key}-{seed}-{uuid.uuid4().hex[:6]}"')

# run_batch.py: stop after 2 consecutive failures
sub("run_batch.py",
    "    for i, (cell, mk, seed) in enumerate(todo, 1):",
    "    fails = 0\n    for i, (cell, mk, seed) in enumerate(todo, 1):")
sub("run_batch.py",
    "            trace, _ = await run_trace(cell, mk, seed)",
    "            trace, _ = await run_trace(cell, mk, seed)\n            fails = 0")
sub("run_batch.py",
    '            print("    FAILED:", str(e)[:200], flush=True)',
    '            print("    FAILED:", str(e)[:200], flush=True)\n'
    '            fails += 1\n'
    '            if fails >= 2:\n'
    '                print("stopping: model looks unavailable", flush=True)\n'
    '                break')
print("patched OK")