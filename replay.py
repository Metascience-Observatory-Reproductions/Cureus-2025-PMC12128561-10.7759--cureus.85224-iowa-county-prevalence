"""Regenerate the Table 2 values of Pedagarla, Pradeep & Pradeep (Cureus 2025, 17(6): e85224)
from NumPy's legacy generator with seed 0, and compare every cell with the published value.

One program, one stream: np.random.seed(0), then 990 consecutive uniform draws, cut into
99-draw blocks (one per county). Each published column is  low + (high - low) * u  for its
block, printed to one decimal (a trailing zero is dropped in the paper, so 80 means 80.0).

Writes compare.csv (published, generated, diff for every cell), prints one line per column and
a summary ending in 'N of N ...', and exits non-zero unless every cell is reproduced.
NumPy only; nothing else is imported.
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
N = 99  # counties

# (published column, first stream position, low, high), in stream order.
# Positions 297-494 (two blocks of 99 draws) are not printed in the paper; see README.
COLUMNS = [
    ("Diabetes Prevalence (%)",       0,   6.0,  11.0),
    ("Hypertension Prevalence (%)",   99,  28.0, 39.0),
    ("Hyperlipidemia Prevalence (%)", 198, 25.0, 40.0),
    ("White (%)",                     495, 70.0, 95.0),
    ("Black (%)",                     594, 0.5,  10.0),
    ("Hispanic (%)",                  693, 1.0,  30.0),
    ("Asian (%)",                     792, 0.2,  6.0),
    ("Native American (%)",           891, 0.1,  3.0),
]
PAPER_ORDER = ["White (%)", "Black (%)", "Hispanic (%)", "Asian (%)", "Native American (%)",
               "Diabetes Prevalence (%)", "Hypertension Prevalence (%)", "Hyperlipidemia Prevalence (%)"]

np.random.seed(0)
u = np.random.random_sample(990)   # same as np.random.uniform(0, 1, 990)

rows = list(csv.DictReader(open(HERE / "table2.csv", encoding="utf-8")))
assert len(rows) == N

gen = {}
for name, pos, low, high in COLUMNS:
    gen[name] = low + (high - low) * u[pos:pos + N]   # np.random.uniform(low, high, 99)

out = [{"row": i + 1, "County": r["County"]} for i, r in enumerate(rows)]
total = ok = 0
for name in PAPER_ORDER:
    col_ok = 0
    for i, r in enumerate(rows):
        pub = float(r[name])
        g = float(gen[name][i])
        # printed to one decimal: reproduced if rounding the generated value gives the published one
        hit = abs(pub - round(g, 1)) < 1e-9
        col_ok += hit
        d = pub - g
        out[i][name + "_published"] = r[name]
        out[i][name + "_generated"] = repr(g)
        out[i][name + "_diff"] = "0" if d == 0 else f"{d:.2e}"
    total += N
    ok += col_ok
    print(f"{name}: {col_ok} of {N} cells reproduced")

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

print(f"\n{ok} of {total} cells reproduced (Table 2, 8 columns x 99 counties, "
      f"np.random.seed(0), uniform draws 0-98, 99-197, 198-296, 495-989).")
sys.exit(0 if ok == total else 1)
