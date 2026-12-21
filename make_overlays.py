"""Draw the employment file's satisfaction and field-match values on Figure 8C of the paper.

Reads the published figure image (sources/fpsyg-17-1965900-g0008.webp, from the PMC Open
Access dataset: https://pmc-oa-opendata.s3.amazonaws.com/PMC13683202.1/fpsyg-17-1965900-g0008.webp),
employment_t4_outcomes.csv and compare.csv. Writes overlays/figure_8c_overlay.png and
figure_comparison.csv.

The legend says the bars are condition means and the error bars 95% confidence intervals. The
file's means and 95% CIs (mean +/- t(0.975, n-1) * SD / sqrt(n)) are drawn as open markers with
caps. The y calibration uses two labelled ticks of the published axis, nothing else.
"""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from PIL import Image  # noqa: E402
from scipy.stats import t as tdist  # noqa: E402

HERE = Path(__file__).resolve().parent
IMG = HERE / "sources" / "fpsyg-17-1965900-g0008.webp"

# --- calibration: pixel rows of two labelled y ticks of panel C (tick marks at x = 1172) ---
Y_TICK_42 = 70.0      # tick labelled 4.2
Y_TICK_26 = 450.0     # tick labelled 2.6
CHECK_TICKS = [2.6, 2.8, 3.0, 3.2, 3.4, 3.6, 3.8, 4.0, 4.2]
# --- bar columns (left and right pixel edges of each bar, read off the image at y = 440) ---
BARS = {("satisfaction", 1): (1197, 1249), ("satisfaction", 2): (1253, 1307), ("satisfaction", 3): (1310, 1364),
        ("field_match", 1): (1401, 1453), ("field_match", 2): (1457, 1510), ("field_match", 3): (1514, 1568)}
TABLE11 = {("satisfaction", 1): 3.41, ("satisfaction", 2): 3.28, ("satisfaction", 3): 3.23,
           ("field_match", 1): 3.52, ("field_match", 2): 3.34, ("field_match", 3): 3.29}
CROP = (1100, 0, 1599, 525)
LABEL = {1: "FWS", 2: "Active ctrl", 3: "Waitlist"}
TOL = 0.01


def y_of(v):
    return Y_TICK_26 - (v - 2.6) / 1.6 * (Y_TICK_26 - Y_TICK_42)


def v_of(y):
    return 2.6 + (Y_TICK_26 - y) / (Y_TICK_26 - Y_TICK_42) * 1.6


img = np.asarray(Image.open(IMG).convert("RGB")).astype(int)

# published bar tops and error-bar caps, read off the image
published = {}
for key, (x0, x1) in BARS.items():
    col = img[:, x0 + 5]
    bg = col[455]
    top = next(y for y in range(120, 470) if np.abs(col[y] - bg).sum() < 40)   # below the legend
    xc = (x0 + x1) // 2
    # error-bar caps: short black horizontal lines (all channels dark) across xc-3..xc+3
    caps = [y for y in range(top - 80, top + 80) if (img[y, xc - 3:xc + 4].max(axis=1) < 90).all()]
    upper = [y for y in caps if y < top]
    lower = [y for y in caps if y > top]
    published[key] = (v_of(top - 0.5), v_of(np.mean([y for y in lower if y >= max(lower) - 1])),
                      v_of(np.mean([y for y in upper if y <= min(upper) + 1])))

# file values: which cells replay.py reproduces
repro = set()
with open(HERE / "compare.csv", newline="", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        if r["file"] == "employment":
            repro.add((int(r["row"]), r["column"]))
rows = list(csv.DictReader(open(HERE / "employment_t4_outcomes.csv", newline="", encoding="utf-8")))
stats = {}
for key in BARS:
    name, c = key
    vals, nrep = [], 0
    for i, r in enumerate(rows):
        if int(r["cond"]) == c and r[name] != "":
            vals.append(float(r[name]))
            nrep += (i + 2, name) in repro
    v = np.array(vals)
    m, sd, n = v.mean(), v.std(ddof=1), len(v)
    h = tdist.ppf(0.975, n - 1) * sd / np.sqrt(n)
    stats[key] = (m, m - h, m + h, n, nrep)

agree = sum(abs(published[k][0] - stats[k][0]) <= TOL for k in BARS)
with open(HERE / "figure_comparison.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["panel", "bar", "n_file", "n_reproduced", "published_bar", "published_err_lo", "published_err_hi",
                "file_mean", "file_ci_lo", "file_ci_hi", "table11_mean", "bar_minus_file_mean"])
    for k in BARS:
        pb, plo, phi = published[k]
        m, lo, hi, n, nrep = stats[k]
        w.writerow(["8C", f"{k[0]} {LABEL[k[1]]}", n, nrep, f"{pb:.2f}", f"{plo:.2f}", f"{phi:.2f}",
                    f"{m:.2f}", f"{lo:.2f}", f"{hi:.2f}", f"{TABLE11[k]:.2f}", f"{pb - m:+.2f}"])

# --- figure ------------------------------------------------------------------------------
x0c, y0c, x1c, y1c = CROP
crop = img[y0c:y1c, x0c:x1c].astype(np.uint8)
fig, axes = plt.subplots(1, 2, figsize=(2 * (x1c - x0c) / 100, (y1c - y0c) / 100 + 0.9), dpi=150)
for ax in axes:
    ax.imshow(crop, extent=(x0c, x1c, y1c, y0c))
    ax.set_axis_off()
axes[0].set_title("Fig. 8C as published", fontsize=9)
ax = axes[1]
for k, (x0, x1) in BARS.items():
    m, lo, hi, n, nrep = stats[k]
    xc = (x0 + x1) / 2
    colr = "red" if nrep == n else "blue"
    ax.plot([xc, xc], [y_of(lo), y_of(hi)], color=colr, lw=1.6)
    for yy in (y_of(lo), y_of(hi)):
        ax.plot([xc - 9, xc + 9], [yy, yy], color=colr, lw=1.6)
    ax.plot(xc, y_of(m), marker="o", mfc="white", mec=colr, mew=1.8, ms=7)
ax.plot([], [], marker="o", mfc="white", mec="red", color="red", lw=1.6,
        label="file mean and 95% CI (all cells reproduced by seed 88)")
ax.legend(loc="lower center", bbox_to_anchor=(0.5, -0.12), fontsize=7, frameon=False)
ax.set_title(f"Fig. 8C: {agree} of 6 bar heights equal the file's means (±{TOL}); file n = "
             f"{', '.join(str(stats[k][3]) for k in list(BARS)[:3])}", fontsize=8)
fig.tight_layout()
(HERE / "overlays").mkdir(exist_ok=True)
fig.savefig(HERE / "overlays" / "figure_8c_overlay.png", dpi=150)
print(f"Figure 8C: {agree} of 6 bar heights within ±{TOL} of the file's means; wrote overlays/figure_8c_overlay.png")
for k in BARS:
    print(f"  {k[0]:12s} {LABEL[k[1]]:11s} bar {published[k][0]:.2f} (err {published[k][1]:.2f}-{published[k][2]:.2f}); "
          f"file {stats[k][0]:.2f} (CI {stats[k][1]:.2f}-{stats[k][2]:.2f})")
