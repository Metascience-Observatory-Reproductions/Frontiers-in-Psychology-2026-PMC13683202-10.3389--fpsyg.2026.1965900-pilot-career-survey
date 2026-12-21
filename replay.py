"""Regenerate the published data cells of three files in the paper's Data_Sheet_1.zip with
NumPy's legacy generator and compare them with the published values.

A. pilot/pilot_efa_sample_n185.csv (np.random.seed(77)), all 1,850 data cells:
     noise  = normal(0, 1, size=(185, 8))      normal draws 0-1479 (row by row)
     latent = normal(0, 1, size=185)           normal draws 1480-1664
     sex    = binomial(1, 0.57, size=185)      185 uniform draws
     age    = normal(22.1, 1.1, size=185)      the next 185 normal draws
     rce_j  = clip(round(3.2 + 0.5*latent + 0.85*noise[:, j]), 1, 5); age printed to 0.1
B. fidelity/fidelity_coding_20pct.csv (np.random.seed(88)), 7 of 8 columns (not pid):
     session = randint(1, 5); rater1_ontopic = (uniform < 0.93); rater2_ontopic = (uniform < 0.9);
     rater1_wordcount = randint(180, 380); rater2_wordcount = randint(175, 385);
     rater1_elaboration = uniform(2.5, 5.0); rater2_elaboration = uniform(2.4, 5.0), to 0.1
C. employment/employment_t4_outcomes.csv (np.random.seed(88)), satisfaction and field_match:
     normal draws 4128-4613 and 4614-5099 of NumPy's normal stream that starts after one
     uniform draw (the draws before them are not identified);
     satisfaction = clip(round(mu[cond] + 0.72 z, 2), 1, 5), mu = 3.68, 3.49, 3.44
     field_match  = clip(round(mu[cond] + 0.81 z, 2), 1, 5), mu = 3.54, 3.29, 3.23
     The published file leaves 69 rows blank; only the 417 filled rows are compared.

Writes compare.csv (one line per cell: published, generated before rounding/clipping, diff)
and exits non-zero on any mismatch.
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent


def read(name):
    with open(HERE / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def diff(p, g):
    d = p - g
    return "0" if d == 0 else f"{d:.2e}"


out, tally = [], {}


def record(file, row, ident, col, pub_text, gen_value, printed):
    """printed: the generated value as the file would print it (rounded/clipped), for the test."""
    p = float(pub_text)
    ok = p == printed
    key = (file, col)
    t = tally.setdefault(key, [0, 0])
    t[0] += ok
    t[1] += 1
    out.append({"file": file, "row": row, "id": ident, "column": col, "published": pub_text,
                "generated": repr(gen_value), "diff": diff(p, gen_value)})


# ---- A. pilot sample, np.random.seed(77) ------------------------------------------------
N, K = 185, 8
ITEMS = [f"rce_{j}" for j in range(1, K + 1)]
rs = np.random.RandomState(77)
noise = rs.normal(0.0, 1.0, size=(N, K))
latent = rs.normal(0.0, 1.0, size=N)
sex = rs.binomial(1, 0.57, size=N)
age = rs.normal(22.1, 1.1, size=N)
item_raw = 3.2 + 0.5 * latent[:, None] + 0.85 * noise
pilot = read("pilot_efa_sample_n185.csv")
assert len(pilot) == N
for i, r in enumerate(pilot):
    for j, c in enumerate(ITEMS):
        record("pilot", i + 2, r["sid"], c, r[c], float(item_raw[i, j]),
               float(np.clip(np.round(item_raw[i, j]), 1, 5)))
    record("pilot", i + 2, r["sid"], "sex", r["sex"], int(sex[i]), int(sex[i]))
    record("pilot", i + 2, r["sid"], "age", r["age"], float(age[i]), float(np.round(age[i], 1)))

# ---- B. fidelity coding, np.random.seed(88) -----------------------------------------------
M = 64
rs = np.random.RandomState(88)
session = rs.randint(1, 5, size=M)
ontopic1 = rs.random_sample(M) < 0.93
ontopic2 = rs.random_sample(M) < 0.9
words1 = rs.randint(180, 380, size=M)
words2 = rs.randint(175, 385, size=M)
elab1 = rs.uniform(2.5, 5.0, size=M)
elab2 = rs.uniform(2.4, 5.0, size=M)
fid = read("fidelity_coding_20pct.csv")
assert len(fid) == M
for i, r in enumerate(fid):
    f = "fidelity"
    record(f, i + 2, r["pid"], "session", r["session"], int(session[i]), int(session[i]))
    record(f, i + 2, r["pid"], "rater1_ontopic", r["rater1_ontopic"], int(ontopic1[i]), int(ontopic1[i]))
    record(f, i + 2, r["pid"], "rater2_ontopic", r["rater2_ontopic"], int(ontopic2[i]), int(ontopic2[i]))
    record(f, i + 2, r["pid"], "rater1_wordcount", r["rater1_wordcount"], int(words1[i]), int(words1[i]))
    record(f, i + 2, r["pid"], "rater2_wordcount", r["rater2_wordcount"], int(words2[i]), int(words2[i]))
    record(f, i + 2, r["pid"], "rater1_elaboration", r["rater1_elaboration"], float(elab1[i]), float(np.round(elab1[i], 1)))
    record(f, i + 2, r["pid"], "rater2_elaboration", r["rater2_elaboration"], float(elab2[i]), float(np.round(elab2[i], 1)))

# ---- C. employment outcomes, np.random.seed(88) -------------------------------------------
P = 486
rs = np.random.RandomState(88)
rs.random_sample(1)                       # stands for the unidentified draws before the block
z = rs.standard_normal(5100)
z_sat, z_fm = z[4128:4614], z[4614:5100]
emp = read("employment_t4_outcomes.csv")
assert len(emp) == P
MU_SAT = {1: 3.68, 2: 3.49, 3: 3.44}
MU_FM = {1: 3.54, 2: 3.29, 3: 3.23}
for i, r in enumerate(emp):
    c = int(r["cond"])
    for col, mu, sd, zz in (("satisfaction", MU_SAT[c], 0.72, z_sat[i]), ("field_match", MU_FM[c], 0.81, z_fm[i])):
        if r[col] == "":
            continue                       # blank in the published file
        g = mu + sd * zz
        record("employment", i + 2, r["pid"], col, r[col], float(g), float(np.clip(np.round(g, 2), 1, 5)))

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, ["file", "row", "id", "column", "published", "generated", "diff"])
    w.writeheader()
    w.writerows(out)

NAMES = {"pilot": "pilot_efa_sample_n185.csv (seed 77)", "fidelity": "fidelity_coding_20pct.csv (seed 88)",
         "employment": "employment_t4_outcomes.csv (seed 88)"}
ok = n = 0
last = None
for (file, col), (k_ok, k_n) in tally.items():
    if file != last:
        print(NAMES[file])
        last = file
    print(f"  {col:20s} {k_ok} of {k_n}")
    ok += k_ok
    n += k_n
print(f"\n{ok} of {n} data cells reproduced.")
sys.exit(0 if ok == n else 1)
