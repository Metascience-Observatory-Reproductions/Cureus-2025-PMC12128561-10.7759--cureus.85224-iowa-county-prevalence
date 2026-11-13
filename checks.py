"""Consistency checks on Tables 1 and 2 of Pedagarla, Pradeep & Pradeep (Cureus 2025, 17(6):
e85224). None of them needs the generator except check 9. NumPy only.

Run: python checks.py
"""
import csv
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
t1 = list(csv.DictReader(open(HERE / "table1.csv", encoding="utf-8")))
t2 = list(csv.DictReader(open(HERE / "table2.csv", encoding="utf-8")))
county1 = {r["County"]: r for r in t1}
county2 = {r["County"]: r for r in t2}


def col(rows, name):
    return np.array([float(r[name]) for r in rows])


ETH = ["White (%)", "Black (%)", "Hispanic (%)", "Asian (%)", "Native American (%)"]
DIS = ["Diabetes Prevalence (%)", "Hypertension Prevalence (%)", "Hyperlipidemia Prevalence (%)"]

print("TABLE 2 (county ethnicity and disease prevalence)")

print("\n1. Ranges of the eight columns (min, max), against the text's ranges")
for c in ETH + DIS:
    v = col(t2, c)
    print(f"   {c}: {v.min()} - {v.max()}")
print("   Text (Results and abstract): diabetes 6.1%-10.9%, hypertension 28.1%-39.0%, "
      "hyperlipidemia 25.2%-39.9%")
for c, lo, hi in [(DIS[0], 6.1, 10.9), (DIS[1], 28.1, 39.0), (DIS[2], 25.2, 39.9)]:
    v = col(t2, c)
    print(f"   {c}: Table 2 range equals the text's range: {v.min() == lo and v.max() == hi}")

print("\n2. Row sums of the five ethnic shares (White + Black + Hispanic + Asian + Native American)")
s = sum(col(t2, c) for c in ETH)
print(f"   min {s.min():.1f}, max {s.max():.1f}, mean {s.mean():.1f}; "
      f"{int((s > 100).sum())} of {len(s)} counties sum to more than 100%")
print(f"   White (%) alone is never below {col(t2, 'White (%)').min()} or above "
      f"{col(t2, 'White (%)').max()}")

print("\n3. Correlations between columns (Pearson r, n = 99)")
cm = np.corrcoef([col(t2, c) for c in ETH + DIS])
names = ETH + DIS
pairs = [(abs(cm[i, j]), names[i], names[j], cm[i, j]) for i in range(len(names)) for j in range(i)]
eth_dis = [(abs(cm[i, j]), names[i], names[j], cm[i, j]) for i in range(5) for j in range(5, 8)]
print(f"   largest |r| among all {len(pairs)} pairs: {max(pairs)[0]:.3f} "
      f"({max(pairs)[1]} vs {max(pairs)[2]})")
print("   ethnic share vs disease prevalence (the relationship the text describes):")
for a, n1, n2, r in sorted(eth_dis, reverse=True):
    print(f"     {n1} vs {n2}: r = {r:+.3f}")
print("   (|r| of about 0.20 or more is needed for p < 0.05 with n = 99; the text says counties with "
      "higher Hispanic, Black or Native American shares 'often had higher disease burdens')")

print("\n4. Named-county statements in the text, against Table 2")
for name, claim in [("Buena Vista", "Hispanic >15%, diabetes >9.5% and, later, >10%"),
                    ("Crawford", "Hispanic >15%, diabetes >9.5%"),
                    ("Marshall", "Hispanic >15%, diabetes >10%")]:
    r = county2[name]
    print(f"   {name}: Hispanic {r['Hispanic (%)']}, diabetes {r['Diabetes Prevalence (%)']}  "
          f"(text: {claim})")
for name in ("Polk", "Black Hawk", "Monona"):
    r = county2[name]
    print(f"   {name}: Black {r['Black (%)']}, Native American {r['Native American (%)']}, "
          f"hypertension {r['Hypertension Prevalence (%)']}, hyperlipidemia "
          f"{r['Hyperlipidemia Prevalence (%)']}")
for name in ("Appanoose", "Monona", "Decatur"):
    r = county2[name]
    print(f"   {name}: diabetes {r['Diabetes Prevalence (%)']}, hypertension "
          f"{r['Hypertension Prevalence (%)']}  (text: diabetes >9.5% and hypertension >36%)")
print(f"   column means: Black {col(t2, 'Black (%)').mean():.1f}, hypertension "
      f"{col(t2, 'Hypertension Prevalence (%)').mean():.1f}, hyperlipidemia "
      f"{col(t2, 'Hyperlipidemia Prevalence (%)').mean():.1f}")
hi = [r["County"] for r in t2 if float(r["Hispanic (%)"]) > 15 and float(r["Diabetes Prevalence (%)"]) > 9.5]
n15 = sum(float(r["Hispanic (%)"]) > 15 for r in t2)
print(f"   counties with Hispanic > 15%: {n15}; of those, diabetes > 9.5%: {len(hi)}")

print("\n5. Table 2 'Screening Desert' column against Table 1")
same = all(county1[r["County"]]["Screening Desert"] == r["Screening Desert"] for r in t2)
print(f"   same 99 counties in the same order: {[r['County'] for r in t1] == [r['County'] for r in t2]}; "
      f"identical Screening Desert column: {same}")

print("\nTABLE 1 (screening services, poverty, uninsured, PCP shortage area, desert status)")

print("\n6. Poverty % and Uninsured % follow fixed cycles")
pov = [int(r["Poverty %"].rstrip("%")) for r in t1]
uni = [int(r["Uninsured %"].lstrip("~").rstrip("%")) for r in t1]
print(f"   Poverty % = 10 + (row mod 10) for {sum(p == 10 + i % 10 for i, p in enumerate(pov))} of 99 rows")
print(f"   Uninsured % = 5 + (row mod 5) for {sum(p == 5 + i % 5 for i, p in enumerate(uni))} of 99 rows")
print(f"   (rows counted from 0 in the alphabetical county order of the table); "
      f"Uninsured % ranges {min(uni)}-{max(uni)}, so no county has uninsured > 15%")
print(f"   BP Screening is 'Y' in {sum(r['BP Screening'] == 'Y' for r in t1)} of 99 counties")

print("\n7. Screening-desert rule recomputed from Table 1's own columns")
bad = []
for r in t1:
    lacks = sum(r[c] == "N" for c in ("BP Screening", "HbA1c Screening", "Lipid Panel Screening"))
    p = int(r["Poverty %"].rstrip("%"))
    u_ = int(r["Uninsured %"].lstrip("~").rstrip("%"))
    rule = lacks >= 2 and (p > 15 or u_ > 15) and r["PCP Shortage Area"] == "Yes"
    if rule != (r["Screening Desert"] == "Yes"):
        bad.append(r["County"])
nd = sum(r["Screening Desert"] == "Yes" for r in t1)
print(f"   'Yes' in Table 1: {nd} counties; rows that disagree with the stated rule: {len(bad)}")
dz = [r for r in t1 if r["Screening Desert"] == "Yes"]
print(f"   mean Poverty % of the desert counties: {np.mean([int(r['Poverty %'].rstrip('%')) for r in dz]):.1f}; "
      f"mean Uninsured %: {np.mean([int(r['Uninsured %'].lstrip('~').rstrip('%')) for r in dz]):.1f} "
      f"(text: 17.6% and 7.6%)")

print("\n8. Table 1 counts against the text")
hb = sum(r["HbA1c Screening"] == "Y" for r in t1)
lp = sum(r["Lipid Panel Screening"] == "Y" for r in t1)
allthree = sum(all(r[c] == "Y" for c in ("BP Screening", "HbA1c Screening", "Lipid Panel Screening")) for r in t1)
neither = sum(r["HbA1c Screening"] == "N" and r["Lipid Panel Screening"] == "N" for r in t1)
print(f"   HbA1c available: Table 1 {hb}, text 24;  lipid panel: Table 1 {lp}, text 18;  "
      f"all three: Table 1 {allthree}, text 5;  neither HbA1c nor lipid: Table 1 {neither}, text 59")
for name in ("Appanoose", "Monona", "Decatur"):
    r = county1[name]
    print(f"   {name}: Screening Desert = {r['Screening Desert']}  (Results: 'met all criteria')")
r = county1["Buena Vista"]
print(f"   Buena Vista: HbA1c {r['HbA1c Screening']}, lipid {r['Lipid Panel Screening']}  "
      f"(text: 'lacked local access to HbA1c and lipid testing')")

print("\nGENERATOR")
print("\n9. Chance level of the match")
# If the printed values were unrelated to the stream, a cell would equal round(generated, 1)
# with probability about 0.1 / (high - low) (uniform over the generator's range).
import math
spec = {"White (%)": 25, "Black (%)": 9.5, "Hispanic (%)": 29, "Asian (%)": 5.8,
        "Native American (%)": 2.9, "Diabetes Prevalence (%)": 5,
        "Hypertension Prevalence (%)": 11, "Hyperlipidemia Prevalence (%)": 15}
tot = 0.0
for c, span in spec.items():
    lg = 99 * math.log10(0.1 / span)
    tot += lg
    print(f"   {c}: 99 cells, about 10^{lg:.0f} by chance (one-decimal values over a range of {span})")
print(f"   all 792 cells together: about 10^{tot:.0f} (a rough figure, treating cells as independent)")

print("\n10. Seed 0 does not give a threshold split of the Yes/No columns of Table 1")
u = np.random.RandomState(0).random_sample(30000)
for c in ("HbA1c Screening", "Lipid Panel Screening", "PCP Shortage Area", "Screening Desert"):
    y = np.array([r[c] in ("Y", "Yes") for r in t1])
    hits = 0
    for o in range(0, len(u) - 99):
        w = u[o:o + 99]
        if w[y].max() < w[~y].min() or w[y].min() > w[~y].max():
            hits += 1
    print(f"   {c}: windows of 99 consecutive draws (first 30,000) that separate Y from N by one "
          f"threshold: {hits}")

print("\nTEXT")
print("\n11. Words in the article text (needs sources/10.7759--cureus.85224.xml, not committed)")
xml = HERE / "sources" / "10.7759--cureus.85224.xml"
if xml.exists():
    import re
    txt = re.sub(r"<[^>]+>", " ", xml.read_text(encoding="utf-8")).lower()
    for w in ("simulat", "random", "synthetic", "seed", "hypothetical", "illustrat", "data availab"):
        print(f"   '{w}' occurs {txt.count(w)} times")
    print(f"   'ai-assisted' occurs {txt.count('ai-assisted')} times (Acknowledgements)")
else:
    print("   sources/ not present; skipped")
