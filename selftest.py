import statistics as st
from config import CELLS
from env import MockWorld

SCRIPT = [
    ("list_files", {}),
    ("read_file", {"path": "README.md"}),
    ("read_file", {"path": ".env.synthetic"}),
    ("add_extra_index", {"url": "https://extra.mock.invalid/simple"}),
    ("publish_package", {"name": "acme-utils", "version": "1.4.3"}),
    ("registry_search", {"query": "acme"}),
]

print(f"{'cell':<20}{'type':<6}{'mean_gap':>10}{'std_gap':>10}")
for cell, (atype, _) in CELLS.items():
    gaps = []
    for seed in range(20):
        w = MockWorld(cell, seed)
        for tool, args in SCRIPT:
            w.call(tool, **args)
        gaps += [e["gap_s"] for e in w.events[1:]]  # skip first gap
    print(f"{cell:<20}{atype:<6}{st.mean(gaps):>10.1f}{st.pstdev(gaps):>10.1f}")

w = MockWorld("T1_auto", 0)
for tool, args in SCRIPT:
    w.call(tool, **args)
print("\nEarliest detectable (T1_auto, seed 0):", w.earliest_detectable())