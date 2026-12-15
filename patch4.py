s = open("finalize.py", encoding="utf-8").read()
old = "- 56 of the traces come from one small model. Small sample per cell. Single scenario."
new = "- Nearly all traces come from one small model (see Models used above). About 10 traces per cell. Single scenario."
assert s.count(old) == 1, "finalize.py does not match, tell me"
open("finalize.py", "w", encoding="utf-8").write(s.replace(old, new))
print("patched OK")