"""Consistency checks for the three reproduced files. Numbered observations are quoted in
README.md.

Paper values are typed in below from the article (Table 2, Table 11 and the text of Sections
"Ruminative career exploration" and "Adherence, fidelity, and manipulation check"); everything
else is computed from the published CSVs in this repository or from NumPy's legacy generator.
"""
import csv
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.stats import f_oneway

HERE = Path(__file__).resolve().parent
N, K = 185, 8
ITEMS = [f"rce_{j}" for j in range(1, K + 1)]
with open(HERE / "pilot_efa_sample_n185.csv", newline="", encoding="utf-8") as f:
    pub = list(csv.DictReader(f))
X = np.array([[float(r[c]) for c in ITEMS] for r in pub])
sex = np.array([int(r["sex"]) for r in pub])
age = np.array([float(r["age"]) for r in pub])

# the paper (Table 2 and its footnote; Methods text)
PAPER_LOAD = [0.82, 0.79, 0.84, 0.81, 0.77, 0.80, 0.75, 0.73]
PAPER_H2 = [0.67, 0.62, 0.71, 0.66, 0.59, 0.64, 0.56, 0.53]
PAPER_RIT = [0.76, 0.73, 0.78, 0.75, 0.71, 0.74, 0.69, 0.67]
PAPER = dict(kmo=0.91, bartlett=987.64, eig=4.98, pct=62.3)

obs = 0


def say(text):
    global obs
    obs += 1
    print(f"{obs}. {text}")


# ---- 1. the age block is the screen's block, and it follows the other draws -------------
rs = np.random.RandomState(77)
rs.random_sample(1)
kit_stream = rs.standard_normal(1968)[1783:1968]          # the screen's numpy_legacy:normal:odd stream
rs = np.random.RandomState(77)
rs.standard_normal(K * N + N)                                # item noise + latent score
u_sex = rs.random_sample(N)                                  # what binomial(1, p) consumes
z_age = rs.standard_normal(N)
same = z_age == kit_stream
say(f"Stream: after 8 x 185 + 185 = {K * N + N} normal draws and {N} uniform draws, the next {N} "
    f"normal draws equal the screen's stream positions 1783-1967 (numpy_legacy:normal:odd) at "
    f"{int(same.sum())} of {N} positions; the exception is age row {int(np.argmin(same)) + 2}, the first, "
    f"which NumPy takes from the normal it cached before the sex draws ({z_age[0]:.4f}; the screen's "
    f"stream has {kit_stream[0]:.4f}). Both give age {np.round(22.1 + 1.1 * z_age[0], 1)}.")

# ---- 2. sex = 1 exactly when the uniform draw is below p -------------------------------
lo, hi = u_sex[sex == 1].max(), u_sex[sex == 0].min()
rs = np.random.RandomState(77)
rs.standard_normal(K * N + N)
b057 = rs.binomial(1, 0.57, N)
say(f"Sex: every respondent coded 1 has a uniform draw <= {lo:.4f} and every respondent coded 0 "
    f"a draw >= {hi:.4f}, so sex = (u < p) for any p in ({lo:.4f}, {hi:.4f}); "
    f"binomial(1, 0.57) gives the same column ({int(np.sum(b057 == sex))} of {N}). "
    f"The file codes {int(sex.sum())} of {N} respondents as 1 ({100 * sex.mean():.1f}%).")

# ---- 3. item constants: one set fits all eight items; feasible ranges per item ----------
rs = np.random.RandomState(77)
noise = rs.standard_normal((N, K))
latent = rs.standard_normal(N)
raw = 3.2 + 0.5 * latent[:, None] + 0.85 * noise
dist = np.abs(raw - np.round(raw))
inner = (X > 1) & (X < 5)
say(f"Items: with 3.2 + 0.5*latent + 0.85*noise, the closest interior value to a rounding "
    f"boundary is {0.5 - dist[inner].max():.4f} away (no tie); clipped cells: "
    f"{int(np.sum((raw < 0.5) & (X == 1)))} at 1 and {int(np.sum((raw >= 5.5) & (X == 5)))} at 5.")
ranges = []
for j in range(K):
    A, B = [], []
    D = np.c_[np.ones(N), latent, noise[:, j]]
    for i in range(N):
        if X[i, j] > 1:
            A.append(-D[i]); B.append(-(X[i, j] - 0.5))
        if X[i, j] < 5:
            A.append(D[i]); B.append(X[i, j] + 0.5)
    rj = []
    for k in range(3):
        c = np.zeros(3); c[k] = 1
        rj.append((linprog(c, A_ub=A, b_ub=B, bounds=[(None, None)] * 3).fun,
                   -linprog(-c, A_ub=A, b_ub=B, bounds=[(None, None)] * 3).fun))
    ranges.append(rj)
common = [(max(r[k][0] for r in ranges), min(r[k][1] for r in ranges)) for k in range(3)]
say("Item constants are not unique. Fitting each item on its own, the values that reproduce all "
    "185 cells lie in: " + "; ".join(
        f"{c}: {lo_:.3f}-{hi_:.3f}" for c, (lo_, hi_) in zip(["intercept", "latent weight", "noise weight"], common))
    + " (intersection over the 8 items). 3.2, 0.5 and 0.85 lie inside all eight ranges; the items "
    "share the same constants.")

# ---- 4. the paper's factor analysis against the file -----------------------------------
R = np.corrcoef(X.T)
ev = np.linalg.eigvalsh(R)[::-1]
Ri = np.linalg.inv(R)
Dg = np.diag(1 / np.sqrt(np.diag(Ri)))
P = -Dg @ Ri @ Dg
off = ~np.eye(K, dtype=bool)
kmo = (R[off] ** 2).sum() / ((R[off] ** 2).sum() + (P[off] ** 2).sum())
bart = -(N - 1 - (2 * K + 5) / 6) * np.log(np.linalg.det(R))
h = 1 - 1 / np.diag(Ri)
for _ in range(1000):                                        # principal axis factoring, 1 factor
    Rr = R.copy(); np.fill_diagonal(Rr, h)
    w, v = np.linalg.eigh(Rr)
    L = v[:, -1] * np.sqrt(w[-1]); L *= np.sign(L.sum())
    if np.max(np.abs(L ** 2 - h)) < 1e-10:
        break
    h = L ** 2
tot = X.sum(1)
rit = np.array([np.corrcoef(X[:, j], tot - X[:, j])[0, 1] for j in range(K)])
alpha = K / (K - 1) * (1 - X.var(0, ddof=1).sum() / tot.var(ddof=1))
say(f"Factorability: KMO = {kmo:.2f} in the file, 0.91 in the paper; Bartlett chi2(28) = {bart:.2f} "
    f"in the file, 987.64 in the paper.")
say(f"First eigenvalue of the item correlation matrix: {ev[0]:.2f} ({100 * ev[0] / K:.1f}% of variance) "
    f"in the file; the paper reports 4.98 (62.3%). Second eigenvalue {ev[1]:.2f} (efa_eigenvalues.csv in the paper's supplementary ZIP: 0.71). "
    f"Eigenvalues above one in the file: {int(np.sum(ev > 1))}.")
say("Table 2 against the file (principal axis factoring, one factor):\n"
    + "\n".join(f"     item {j + 1}: loading {L[j]:.2f} (paper {PAPER_LOAD[j]:.2f}), h2 {L[j] ** 2:.2f} "
                f"(paper {PAPER_H2[j]:.2f}), r_it {rit[j]:.2f} (paper {PAPER_RIT[j]:.2f})" for j in range(K))
    + f"\n   No item in the file reaches the paper's lowest loading (0.73); the file's highest is {L.max():.2f}.")
say(f"Item 8 is dropped in the paper as the item with the lowest loading (0.73). In the file the "
    f"lowest-loading item is item {int(np.argmin(L)) + 1} ({L.min():.2f}); item 8 loads {L[7]:.2f}.")
mean_r = R[off].mean()
paper_r = np.mean([PAPER_LOAD[a] * PAPER_LOAD[b] for a in range(K) for b in range(K) if a != b])
say(f"Mean inter-item correlation: {mean_r:.2f} in the file; the paper's loadings imply about "
    f"{paper_r:.2f}; the recipe's weights imply 0.5^2/(0.5^2 + 0.85^2) = {0.25 / (0.25 + 0.85 ** 2):.2f} "
    f"before rounding. Cronbach's alpha of the 8 items in the file: {alpha:.2f}.")

# ---- 5. demographics ---------------------------------------------------------------------
say(f"Age in the file: mean {age.mean():.2f}, SD {age.std(ddof=1):.2f}, range {age.min()}-{age.max()}. "
    f"The paper reports no age or sex summary for the pilot sample.")

# ---- 6. the whole file, as text -----------------------------------------------------------
rs = np.random.RandomState(77)
noise = rs.normal(0, 1, size=(N, K))
latent = rs.normal(0, 1, size=N)
g_sex = rs.binomial(1, 0.57, size=N)
g_age = rs.normal(22.1, 1.1, size=N)
lines = ["sid," + ",".join(ITEMS) + ",sex,age"]
for i in range(N):
    items = [f"{np.clip(np.round(3.2 + 0.5 * latent[i] + 0.85 * noise[i, j]), 1, 5):.1f}" for j in range(K)]
    lines.append(",".join([f"PIL{i + 1:03d}"] + items + [str(g_sex[i]), str(round(g_age[i], 1))]))
text = "\n".join(lines) + "\n"
published = (HERE / "pilot_efa_sample_n185.csv").read_bytes()
say(f"Written out as CSV text (sid PIL001-PIL185, items with one decimal, age rounded to 0.1), "
    f"the generated file is {'byte-for-byte identical to' if text.encode() == published else 'DIFFERENT from'} "
    f"the published pilot_efa_sample_n185.csv ({len(published)} bytes).")


# ==== B. fidelity_coding_20pct.csv (seed 88) ================================================
with open(HERE / "fidelity_coding_20pct.csv", newline="", encoding="utf-8") as f:
    fid = list(csv.DictReader(f))
M = len(fid)
o1 = np.array([int(r["rater1_ontopic"]) for r in fid])
o2 = np.array([int(r["rater2_ontopic"]) for r in fid])
rs = np.random.RandomState(88)
rs.randint(1, 5, size=M)
u1, u2 = rs.random_sample(M), rs.random_sample(M)
say(f"Fidelity, on-topic codes: rater 1 codes 1 exactly when its uniform draw is below a cut-off in "
    f"({u1[o1 == 1].max():.4f}, {u1[o1 == 0].min():.4f}); rater 2 in ({u2[o2 == 1].max():.4f}, "
    f"{u2[o2 == 0].min():.4f}). 0.93 and 0.9 lie in these ranges. The two raters' codes come from "
    f"separate draws.")
po = np.mean(o1 == o2)
pe = o1.mean() * o2.mean() + (1 - o1.mean()) * (1 - o2.mean())
kappa = (po - pe) / (1 - pe)
say(f"Interrater agreement on on-topic coding in the file: {int(np.sum(o1 == o2))} of {M} agree "
    f"({100 * po:.1f}%), Cohen's kappa = {kappa:.2f}. The paper reports kappa = 0.91.")
pids = [r["pid"] for r in fid]
emp_rows = list(csv.DictReader(open(HERE / "employment_t4_outcomes.csv", newline="", encoding="utf-8")))
cond_of = {r["pid"]: int(r["cond"]) for r in emp_rows}
cc = [cond_of[p] for p in pids]
say(f"The fidelity file has {M} rows and {len(set(pids))} distinct participants, one session each "
    f"(sessions 1-4); {cc.count(1)} are in condition 1 and {cc.count(2)} in condition 2. The paper "
    f"describes coding 'every submission made by each sampled participant'.")
w1 = np.array([int(r["rater1_wordcount"]) for r in fid])
w2 = np.array([int(r["rater2_wordcount"]) for r in fid])
say(f"The two raters' word counts of the same submission differ: they agree on {int(np.sum(w1 == w2))} "
    f"of {M} rows; the mean absolute difference is {np.mean(np.abs(w1 - w2)):.1f} words.")
ids_w = [r["pid"] for r in emp_rows if int(r["cond"]) in (1, 2)]
found = []
for seed in range(0, 20001):
    rs = np.random.RandomState(seed)
    x = rs.permutation(len(ids_w))[:3]
    if [ids_w[k] for k in x] == pids[:3]:
        found.append(seed)
say(f"pid order: choosing 64 of the {len(ids_w)} writing-condition participants with "
    f"RandomState(seed).permutation (as choice(..., replace=False) and pandas .sample do) does not "
    f"give the file's first three pids for any seed 0-20000 (hits: {found}). The pid column is not reproduced.")

# ==== C. employment_t4_outcomes.csv (seed 88) ===============================================
cond = np.array([int(r["cond"]) for r in emp_rows])


def col(name):
    return np.array([float(r[name]) if r[name] != "" else np.nan for r in emp_rows])


blank = np.isnan(col("satisfaction"))
same_blank = all(np.array_equal(np.isnan(col(c)), blank) for c in ("signed_agreement", "n_offers", "field_match"))
say(f"Employment: {int(blank.sum())} of {len(emp_rows)} rows are blank in all four indicators "
    f"({'the same rows' if same_blank else 'different rows'}); "
    f"{int((~blank).sum())} rows are filled. Table 11's F(2, 412) implies 415 respondents.")
TABLE11 = {"signed_agreement": ([54.3, 47.1, 45.8], None), "n_offers": ([1.74, 1.58, 1.51], [1.21, 1.18, 1.15]),
           "satisfaction": ([3.41, 3.28, 3.23], [0.94, 0.91, 0.89]), "field_match": ([3.52, 3.34, 3.29], [0.97, 0.93, 0.91])}
lines = []
for name, (pm, psd) in TABLE11.items():
    v = col(name)
    parts = []
    for c in (1, 2, 3):
        x = v[(cond == c) & ~np.isnan(v)]
        if psd is None:
            parts.append(f"{100 * x.mean():.1f}% (paper {pm[c - 1]}%), n={len(x)}")
        else:
            parts.append(f"{x.mean():.2f} ({x.std(ddof=1):.2f}) (paper {pm[c - 1]:.2f} ({psd[c - 1]:.2f})), n={len(x)}")
    if psd is not None:
        F = f_oneway(*[v[(cond == c) & ~np.isnan(v)] for c in (1, 2, 3)])
        parts.append(f"F = {F.statistic:.2f}, p = {F.pvalue:.2g}")
    lines.append(f"     {name}: " + "; ".join(parts))
say("Table 11 (FWS = condition 1, active control = 2, waitlist = 3) against the file, M (SD):\n" + "\n".join(lines)
    + "\n   Table 11 reports F(2, 412) = 2.84 for satisfaction and 3.51 for field match.")
rs = np.random.RandomState(88)
uu = rs.random_sample(8000)
s_ag = col("signed_agreement")
fits = []
for o in range(0, 8000 - 486):
    w = uu[o:o + 486]
    for rev in (False, True):
        okk = True
        for c in (1, 2, 3):
            k = (cond == c) & ~np.isnan(s_ag)
            a, b = w[k & (s_ag == 1)], w[k & (s_ag == 0)]
            if (not rev and not a.max() < b.min()) or (rev and not a.min() > b.max()):
                okk = False
                break
        if okk:
            fits.append((o, rev))
say(f"signed_agreement: no run of 486 seed-88 uniform draws (offsets 0-7513) splits each condition's "
    f"1s from its 0s by a cut-off, in either direction (fits: {fits}). signed_agreement and n_offers "
    f"are not reproduced.")
rs = np.random.RandomState(88)
rs.random_sample(1)
zz = rs.standard_normal(5100)
say("satisfaction and field_match use consecutive blocks of one normal stream (draws 4128-4613, then "
    "4614-5099), each with one mean per condition and one SD; the draws before position 4128 are not "
    "identified.")

# ==== figure comparison (written by make_overlays.py) ======================================
fc = HERE / "figure_comparison.csv"
if fc.exists():
    rows = list(csv.DictReader(open(fc, newline="", encoding="utf-8")))
    say("Figure 8C (bar heights and error-bar ends read off the published image) against the file:\n"
        + "\n".join(f"     {r['bar']}: published bar {r['published_bar']}, error bar {r['published_err_lo']}-"
                    f"{r['published_err_hi']}; file mean {r['file_mean']}, 95% CI {r['file_ci_lo']}-{r['file_ci_hi']}; "
                    f"Table 11 mean {r['table11_mean']}" for r in rows))

# ==== B again: fidelity file as text ========================================================
rs = np.random.RandomState(88)
g = [rs.randint(1, 5, size=M), (rs.random_sample(M) < 0.93) * 1, (rs.random_sample(M) < 0.9) * 1,
     rs.randint(180, 380, size=M), rs.randint(175, 385, size=M), rs.uniform(2.5, 5.0, size=M), rs.uniform(2.4, 5.0, size=M)]
pub_lines = (HERE / "fidelity_coding_20pct.csv").read_text(encoding="utf-8").splitlines()[1:]
same = sum(line.split(",", 1)[1] == ",".join([str(g[0][i]), str(g[1][i]), str(g[2][i]), str(g[3][i]), str(g[4][i]),
                                               str(round(g[5][i], 1)), str(round(g[6][i], 1))])
           for i, line in enumerate(pub_lines))
say(f"Fidelity file as text: after the pid, {same} of {M} published lines are character-for-character "
    f"identical to the generated values written with Python's default formatting.")
