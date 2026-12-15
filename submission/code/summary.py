import collections
import json

rows = [json.loads(l) for l in open("data/traces.jsonl", encoding="utf-8") if l.strip()]
tab = collections.defaultdict(lambda: [0, 0, 0])
for r in rows:
    k = (r["cell"], r["model"].split("/")[-1])
    tab[k][0] += 1
    tab[k][1] += r["parse_failures"]
    tab[k][2] += r["sensor"] is None

print(f"{'cell':<20}{'model':<26}{'n':>3}{'parse_fail':>11}{'no_sensor':>10}")
for (c, m), (n, p, s) in sorted(tab.items()):
    print(f"{c:<20}{m:<26}{n:>3}{p:>11}{s:>10}")
print("total traces:", len(rows))