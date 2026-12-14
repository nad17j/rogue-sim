s = open("agent.py", encoding="utf-8").read()

old1 = "            out = await model.generate(msgs)"
new1 = "            out = await asyncio.wait_for(model.generate(msgs), timeout=90)"
old2 = '            print("  retrying after error:", str(e)[:150])'
new2 = '            print("  retrying after error:", type(e).__name__, str(e)[:150], flush=True)'

assert s.count(old1) == 1 and s.count(old2) == 1, "agent.py does not match, tell me"
s = s.replace(old1, new1).replace(old2, new2)
open("agent.py", "w", encoding="utf-8").write(s)
print("patched OK")