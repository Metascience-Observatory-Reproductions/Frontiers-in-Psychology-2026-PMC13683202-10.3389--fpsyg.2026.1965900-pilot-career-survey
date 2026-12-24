# Reproducing data in "Effects of a future work self writing intervention on ruminative career exploration and career decision-making difficulties among final-year university students: a three-arm randomized controlled trial" with a random number generator

**Summary**

- 3,132 published data cells in three files of the paper's supplementary `Data_Sheet_1.zip` equal the output of NumPy's legacy generator: the whole pilot-sample file `pilot_efa_sample_n185.csv` (1,850 cells, `np.random.seed(77)`), 7 of 8 columns of the interrater file `fidelity_coding_20pct.csv` (448 cells, `np.random.seed(88)`), and the `satisfaction` and `field_match` columns of `employment_t4_outcomes.csv` (834 cells, seed 88).
- Pilot file: eight 1-5 items = `clip(round(3.2 + 0.5*latent + 0.85*noise), 1, 5)`, `sex` = `binomial(1, 0.57)`, `age` = `normal(22.1, 1.1)`. Written as CSV, the generated file is byte-for-byte identical to the published one.
- The paper presents these as an "independent pilot sample of 185 final-year students" (Table 2's factor analysis), two raters' coding of a random 20 percent of participants (κ = 0.91), and the trial's employment indicators (Table 11, Figure 8). It does not say that any of them were simulated; the only generator it mentions is R's, for the allocation sequence.
- The reproduced files do not give the paper's numbers: the pilot items give KMO 0.78 and a first eigenvalue of 2.57 (paper: 0.91 and 4.98); the two raters' on-topic codes are separate draws with κ = -0.07 (paper: 0.91); the employment file's satisfaction means are 0.12 to 0.31 above the bars of Figure 8C and Table 11.

## Paper

Shang Sun, Di Yang. "Effects of a future work self writing intervention on ruminative career exploration and career decision-making difficulties among final-year university students: a three-arm randomized controlled trial". *Frontiers in Psychology* 17:1965900 (2026). [doi:10.3389/fpsyg.2026.1965900](https://doi.org/10.3389/fpsyg.2026.1965900) · [Europe PMC PMC13683202](https://europepmc.org/article/PMC/PMC13683202)

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Download the article's supplementary file `Data_Sheet_1.zip`, linked from the article page (<https://www.frontiersin.org/articles/10.3389/fpsyg.2026.1965900/full#supplementary-material>) and also in the PMC Open Access dataset at <https://pmc-oa-opendata.s3.amazonaws.com/PMC13683202.1/Data_Sheet_1.zip>. Unzip it and open:
   - `datapack/pilot/pilot_efa_sample_n185.csv`: columns `rce_1` to `rce_8`, `sex`, `age` (B2:K186);
   - `datapack/fidelity/fidelity_coding_20pct.csv`: columns `session` to `rater2_elaboration` (B2:H65);
   - `datapack/employment/employment_t4_outcomes.csv`: columns `satisfaction` and `field_match` (E2:F487; 69 rows are blank).

   The three CSV files of the same names in this repository are unchanged copies, so you can compare them with the originals.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Psychology-2026-PMC13683202-10.3389--fpsyg.2026.1965900-pilot-career-survey.git
   cd Frontiers-in-Psychology-2026-PMC13683202-10.3389--fpsyg.2026.1965900-pilot-career-survey
   ```
3. **Install.** Python 3, then
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState` (`np.random.seed`), whose stream has not changed between NumPy versions. `checks.py` also uses SciPy; `make_overlays.py` uses SciPy, matplotlib and Pillow.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   pilot_efa_sample_n185.csv (seed 77)
     rce_1                185 of 185
     rce_2                185 of 185
     rce_3                185 of 185
     rce_4                185 of 185
     rce_5                185 of 185
     rce_6                185 of 185
     rce_7                185 of 185
     rce_8                185 of 185
     sex                  185 of 185
     age                  185 of 185
   fidelity_coding_20pct.csv (seed 88)
     session              64 of 64
     rater1_ontopic       64 of 64
     rater2_ontopic       64 of 64
     rater1_wordcount     64 of 64
     rater2_wordcount     64 of 64
     rater1_elaboration   64 of 64
     rater2_elaboration   64 of 64
   employment_t4_outcomes.csv (seed 88)
     satisfaction         417 of 417
     field_match          417 of 417

   3132 of 3132 data cells reproduced.
   ```
   Success is the last line `3132 of 3132 data cells reproduced.` and exit status 0. It writes `compare.csv`: for every cell the published value, the generated value before rounding and clipping, and their difference.
5. **Check it by hand, without this repository's code.** Paste into a plain Python session:
   ```python
   import numpy as np
   np.random.seed(77)
   noise = np.random.normal(0, 1, size=(185, 8))
   latent = np.random.normal(0, 1, size=185)
   sex = np.random.binomial(1, 0.57, size=185)
   age = np.random.normal(22.1, 1.1, size=185)
   print(np.clip(np.round(3.2 + 0.5 * latent[:3, None] + 0.85 * noise[:3]), 1, 5))
   print(sex[:3], np.round(age[:3], 1))
   ```
   It prints:
   ```
   [[3. 3. 2. 3. 3. 1. 3. 1.]
    [4. 2. 3. 4. 2. 2. 2. 4.]
    [2. 3. 3. 3. 3. 3. 3. 3.]]
   [0 1 0] [22.1 25.4 22.5]
   ```
   These are rows 2 to 4 of `pilot_efa_sample_n185.csv` (B2:K4):

   | row | sid | `rce_1` to `rce_8` | `sex` | `age` |
   |---|---|---|---|---|
   | 2 | PIL001 | 3, 3, 2, 3, 3, 1, 3, 1 | 0 | 22.1 |
   | 3 | PIL002 | 4, 2, 3, 4, 2, 2, 2, 4 | 1 | 25.4 |
   | 4 | PIL003 | 2, 3, 3, 3, 3, 3, 3, 3 | 0 | 22.5 |

## Dataset

`Data_Sheet_1.zip` is a "datapack" for the whole study: the pilot sample, the trial's raw and derived data for 486 participants, fidelity and employment files, analysis outputs and scripts. Its `config/file_manifest.tsv` lists `pilot/pilot_efa_sample_n185.csv` as "pilot EFA raw", `fidelity/fidelity_coding_20pct.csv` as "inter-rater 20% sample" and `employment/employment_t4_outcomes.csv` as "T4 employment indicators", each with status "final". The data availability statement: "The original contributions presented in the study are included in the article/Supplementary material, further inquiries can be directed to the corresponding author."

**Pilot sample** (Section "Ruminative career exploration"): "Fourth, the resulting item pool was administered to an independent pilot sample of 185 final-year students who did not participate in the trial. Exploratory factor analysis in the pilot sample is reported in Table 2." Table 2 caption: "Exploratory factor analysis of the adapted ruminative career exploration item pool in the pilot sample (n = 185). Item 8 was dropped (loading below 0.75 retention criterion)."

**Fidelity coding** (Section "Fidelity and adherence"): "Two independent raters coded a random 20 percent of the participants who received a writing condition, coding every submission made by each sampled participant, for on-topic content using a rubric reported in Supplementary Table S2." Results: "Interrater agreement on on-topic coding was κ = 0.91."

**Employment indicators** (Section "Employment outcomes"): "Employment outcomes were recorded at the 3-month follow-up. Four indicators were collected. These were signed employment agreement status and number of offers received. They also included satisfaction with employment quality and perceived match between the position and the field of study. All four indicators were single-item self-reports and are treated as exploratory throughout." Table 11 reports them by condition; Figure 8C plots satisfaction and field match.

The only random number generator the paper mentions is the allocation sequence (Section "Randomization and blinding"): "The allocation sequence was generated by an independent statistician using a computerized random number generator in R." The streams here are NumPy's.

## Finding

The complete program below writes all three files' reproduced columns. The pilot and fidelity outputs are byte-for-byte identical to the published files (the fidelity `pid` column is copied in, not generated). The employment part writes all 486 rows; the published file has 69 of them blank.

```python
import csv
import numpy as np

# ============ Part A: pilot/pilot_efa_sample_n185.csv (seed 77) ============
N_RESPONDENTS = 185
N_ITEMS = 8

np.random.seed(77)

# Step 1: item-specific noise, one row of 8 values per respondent
noise = np.random.normal(0, 1, size=(N_RESPONDENTS, N_ITEMS))

# Step 2: one common (latent) score per respondent
latent = np.random.normal(0, 1, size=N_RESPONDENTS)

# Step 3: sex, coded 0/1
sex = np.random.binomial(1, 0.57, size=N_RESPONDENTS)

# Step 4: age in years, printed to one decimal
age = np.random.normal(22.1, 1.1, size=N_RESPONDENTS)

# Step 5: the eight 1-5 items rce_1 to rce_8, and the file
rows = []
for i in range(N_RESPONDENTS):
    items = []
    for j in range(N_ITEMS):
        value = 3.2 + 0.5 * latent[i] + 0.85 * noise[i, j]
        value = np.clip(np.round(value), 1, 5)
        items.append(f"{value:.1f}")
    sid = f"PIL{i + 1:03d}"
    rows.append([sid] + items + [sex[i], round(age[i], 1)])

with open("pilot_efa_sample_n185_generated.csv", "w", newline="") as f:
    writer = csv.writer(f, lineterminator="\n")
    writer.writerow(["sid"] + [f"rce_{j}" for j in range(1, N_ITEMS + 1)] + ["sex", "age"])
    writer.writerows(rows)

# ============ Part B: fidelity/fidelity_coding_20pct.csv (seed 88) ============
# The 64 participant IDs are copied from the published file (their order is not reproduced).
PIDS = "P0435 P0156 P0057 P0425 P0158 P0449 P0166 P0176 P0251 P0110 P0455 P0004 P0208 P0109 P0098 P0415 P0188 P0135 P0086 P0020 P0099 P0012 P0270 P0179 P0450 P0247 P0013 P0198 P0040 P0095 P0314 P0406 P0088 P0052 P0360 P0338 P0272 P0392 P0453 P0084 P0340 P0385 P0170 P0474 P0034 P0401 P0233 P0344 P0022 P0051 P0362 P0299 P0319 P0379 P0335 P0059 P0065 P0246 P0469 P0053 P0207 P0481 P0448 P0420".split()
N_CODED = 64

np.random.seed(88)
session = np.random.randint(1, 5, size=N_CODED)                   # session 1-4
rater1_ontopic = (np.random.random_sample(N_CODED) < 0.93) * 1     # 1 = on topic
rater2_ontopic = (np.random.random_sample(N_CODED) < 0.9) * 1
rater1_wordcount = np.random.randint(180, 380, size=N_CODED)
rater2_wordcount = np.random.randint(175, 385, size=N_CODED)
rater1_elaboration = np.random.uniform(2.5, 5.0, size=N_CODED)    # printed to one decimal
rater2_elaboration = np.random.uniform(2.4, 5.0, size=N_CODED)

with open("fidelity_coding_20pct_generated.csv", "w", newline="") as f:
    writer = csv.writer(f, lineterminator="\n")
    writer.writerow(["pid", "session", "rater1_ontopic", "rater2_ontopic", "rater1_wordcount",
                     "rater2_wordcount", "rater1_elaboration", "rater2_elaboration"])
    for i in range(N_CODED):
        writer.writerow([PIDS[i], session[i], rater1_ontopic[i], rater2_ontopic[i],
                         rater1_wordcount[i], rater2_wordcount[i],
                         round(rater1_elaboration[i], 1), round(rater2_elaboration[i], 1)])

# ============ Part C: employment/employment_t4_outcomes.csv (seed 88) ============
# Condition of participants P0001-P0486 (1 = FWS, 2 = active control, 3 = waitlist),
# copied from the published file.
COND = "313231131221121331221231232221333231123133233332221223231113212323332232111111121231321221312122322332112132123212213322123113233331331231223322222322121311311333321113111212221321231131112233132222112333132133121333112211332332331312111223231132131122121313121221332111121331122233233122231111122122123113133321223113232123222233323313212222323323131312231322223333132333233322122111233222122313333211233121113311122131132311112323331111233111311221312213233133223323131232311123221321"
N_PARTICIPANTS = 486
MEAN_SATISFACTION = {1: 3.68, 2: 3.49, 3: 3.44}
MEAN_FIELD_MATCH = {1: 3.54, 2: 3.29, 3: 3.23}

np.random.seed(88)
# Draws made before the two columns; what they were used for is not identified.
np.random.random_sample(1)
np.random.standard_normal(4128)
z_satisfaction = np.random.standard_normal(N_PARTICIPANTS)
z_field_match = np.random.standard_normal(N_PARTICIPANTS)

with open("employment_satisfaction_field_match_generated.csv", "w", newline="") as f:
    writer = csv.writer(f, lineterminator="\n")
    writer.writerow(["pid", "cond", "satisfaction", "field_match"])
    for i in range(N_PARTICIPANTS):
        cond = int(COND[i])
        satisfaction = MEAN_SATISFACTION[cond] + 0.72 * z_satisfaction[i]
        field_match = MEAN_FIELD_MATCH[cond] + 0.81 * z_field_match[i]
        satisfaction = np.clip(np.round(satisfaction, 2), 1, 5)
        field_match = np.clip(np.round(field_match, 2), 1, 5)
        writer.writerow([f"P{i + 1:04d}", cond, satisfaction, field_match])
```

- **Pilot, items** `rce_1` to `rce_8`: one standard normal common score per respondent and eight standard normal noise values; each item is `3.2 + 0.5*latent + 0.85*noise`, rounded and clipped to 1-5 (7 cells clipped at 1, 11 at 5). All eight items share the constants; values within about ±0.005 of them also work (`checks.py`, observation 4).
- **Pilot, sex**: 1 when the uniform draw is below a cut-off between 0.5628 and 0.5808; `binomial(1, 0.57)` is one such call. **Age**: `normal(22.1, 1.1)`, to one decimal.
- **Fidelity**: `session` 1-4 uniform; each rater's on-topic code is a separate draw (1 with probability 0.93 and 0.9); word counts uniform integers 180-379 and 175-384, drawn separately for the two raters; elaboration uniform on 2.5-5.0 and 2.4-5.0, to one decimal. The rows' `pid` order is not reproduced.
- **Employment**: `satisfaction` and `field_match` are normal with one mean per condition (satisfaction 3.68, 3.49, 3.44; field match 3.54, 3.29, 3.23) and one SD (0.72, 0.81), rounded to two decimals and clipped at 5 (13 and 7 cells). They are consecutive blocks of one normal stream; the one uniform draw and 4,128 normal draws before them are not identified. `signed_agreement` and `n_offers` are not reproduced.
- **Stream positions**: pilot, normal draws 0-1664, 185 uniform draws, then normal draws for age; fidelity, from the first draw after seeding (uniform draws 0-31 as 32-bit integers for `session`, then 32-159, then integers, then 242-369 for elaboration); employment, normal draws 4128-5099 counting from 0, after one uniform draw (see Technical notes).
- No reproduced column is derived from another. The paper does not say that any of these values were simulated.

Running and checking it: see "How to reproduce".

## Published vs generated values

"Generated" is rounded (and clipped) as printed; `compare.csv` has every cell with the unrounded values.

`pilot_efa_sample_n185.csv` (5 of 10 columns):

<table>
<tr><th rowspan="2">row</th><th rowspan="2">id</th><th colspan="2"><code>rce_1</code></th><th colspan="2"><code>rce_2</code></th><th colspan="2"><code>rce_8</code></th><th colspan="2"><code>sex</code></th><th colspan="2"><code>age</code></th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>2</td><td>PIL001</td><td>3.0</td><td>3.0</td><td>3.0</td><td>3.0</td><td>1.0</td><td>1.0</td><td>0</td><td>0</td><td>22.1</td><td>22.1</td></tr>
<tr><td>3</td><td>PIL002</td><td>4.0</td><td>4.0</td><td>2.0</td><td>2.0</td><td>4.0</td><td>4.0</td><td>1</td><td>1</td><td>25.4</td><td>25.4</td></tr>
<tr><td>4</td><td>PIL003</td><td>2.0</td><td>2.0</td><td>3.0</td><td>3.0</td><td>3.0</td><td>3.0</td><td>0</td><td>0</td><td>22.5</td><td>22.5</td></tr>
<tr><td>5</td><td>PIL004</td><td>2.0</td><td>2.0</td><td>5.0</td><td>5.0</td><td>2.0</td><td>2.0</td><td>0</td><td>0</td><td>21.2</td><td>21.2</td></tr>
<tr><td>6</td><td>PIL005</td><td>3.0</td><td>3.0</td><td>3.0</td><td>3.0</td><td>2.0</td><td>2.0</td><td>1</td><td>1</td><td>21.4</td><td>21.4</td></tr>
<tr><td colspan="12"><i>rows 7-183 in <code>compare.csv</code></i></td></tr>
<tr><td>184</td><td>PIL183</td><td>3.0</td><td>3.0</td><td>3.0</td><td>3.0</td><td>2.0</td><td>2.0</td><td>0</td><td>0</td><td>23.1</td><td>23.1</td></tr>
<tr><td>185</td><td>PIL184</td><td>3.0</td><td>3.0</td><td>3.0</td><td>3.0</td><td>3.0</td><td>3.0</td><td>0</td><td>0</td><td>20.6</td><td>20.6</td></tr>
<tr><td>186</td><td>PIL185</td><td>4.0</td><td>4.0</td><td>2.0</td><td>2.0</td><td>4.0</td><td>4.0</td><td>0</td><td>0</td><td>22.1</td><td>22.1</td></tr>
</table>

`fidelity_coding_20pct.csv`:

<table>
<tr><th rowspan="2">row</th><th rowspan="2">id</th><th colspan="2"><code>session</code></th><th colspan="2"><code>rater1_ontopic</code></th><th colspan="2"><code>rater2_ontopic</code></th><th colspan="2"><code>rater1_wordcount</code></th><th colspan="2"><code>rater2_wordcount</code></th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>2</td><td>P0435</td><td>1</td><td>1</td><td>1</td><td>1</td><td>0</td><td>0</td><td>278</td><td>278</td><td>335</td><td>335</td></tr>
<tr><td>3</td><td>P0156</td><td>1</td><td>1</td><td>1</td><td>1</td><td>1</td><td>1</td><td>297</td><td>297</td><td>269</td><td>269</td></tr>
<tr><td>4</td><td>P0057</td><td>4</td><td>4</td><td>1</td><td>1</td><td>1</td><td>1</td><td>285</td><td>285</td><td>215</td><td>215</td></tr>
<tr><td colspan="12"><i>rows 5-63 in <code>compare.csv</code></i></td></tr>
<tr><td>64</td><td>P0448</td><td>3</td><td>3</td><td>1</td><td>1</td><td>0</td><td>0</td><td>282</td><td>282</td><td>366</td><td>366</td></tr>
<tr><td>65</td><td>P0420</td><td>1</td><td>1</td><td>1</td><td>1</td><td>1</td><td>1</td><td>188</td><td>188</td><td>376</td><td>376</td></tr>
</table>

<table>
<tr><th rowspan="2">row</th><th rowspan="2">id</th><th colspan="2"><code>rater1_elaboration</code></th><th colspan="2"><code>rater2_elaboration</code></th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>2</td><td>P0435</td><td>3.9</td><td>3.9</td><td>3.7</td><td>3.7</td></tr>
<tr><td>3</td><td>P0156</td><td>4.7</td><td>4.7</td><td>3.5</td><td>3.5</td></tr>
<tr><td>4</td><td>P0057</td><td>2.6</td><td>2.6</td><td>5.0</td><td>5.0</td></tr>
<tr><td colspan="6"><i>rows 5-63 in <code>compare.csv</code></i></td></tr>
<tr><td>64</td><td>P0448</td><td>3.7</td><td>3.7</td><td>4.0</td><td>4.0</td></tr>
<tr><td>65</td><td>P0420</td><td>4.6</td><td>4.6</td><td>2.8</td><td>2.8</td></tr>
</table>

`employment_t4_outcomes.csv` (filled rows):

<table>
<tr><th rowspan="2">row</th><th rowspan="2">id</th><th colspan="2"><code>satisfaction</code></th><th colspan="2"><code>field_match</code></th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>2</td><td>P0001</td><td>2.33</td><td>2.33</td><td>3.14</td><td>3.14</td></tr>
<tr><td>3</td><td>P0002</td><td>3.83</td><td>3.83</td><td>2.2</td><td>2.2</td></tr>
<tr><td>4</td><td>P0003</td><td>3.98</td><td>3.98</td><td>3.56</td><td>3.56</td></tr>
<tr><td>6</td><td>P0005</td><td>3.93</td><td>3.93</td><td>3.22</td><td>3.22</td></tr>
<tr><td>7</td><td>P0006</td><td>4.23</td><td>4.23</td><td>3.47</td><td>3.47</td></tr>
<tr><td colspan="6"><i>filled rows 8-484 in <code>compare.csv</code></i></td></tr>
<tr><td>485</td><td>P0484</td><td>3.35</td><td>3.35</td><td>3.34</td><td>3.34</td></tr>
<tr><td>486</td><td>P0485</td><td>3.1</td><td>3.1</td><td>2.91</td><td>2.91</td></tr>
<tr><td>487</td><td>P0486</td><td>2.23</td><td>2.23</td><td>2.42</td><td>2.42</td></tr>
</table>

## Figure 8 compared with the employment file

Figure 8C plots satisfaction and field match by condition as bars ("error bars denote 95% confidence intervals"). Bar heights and error-bar ends were read off the published image, calibrated on the y-axis ticks 2.6 and 4.2 (about ±0.005 per pixel); the file's values are all reproduced cells.

| bar | file n (reproduced) | published bar | published error bar | file mean | file 95% CI | Table 11 mean | bar − file mean |
|---|---|---|---|---|---|---|---|
| satisfaction FWS | 142 (142) | 3.40 | 3.33–3.49 | 3.71 | 3.60–3.83 | 3.41 | -0.31 |
| satisfaction Active ctrl | 136 (136) | 3.28 | 3.20–3.36 | 3.39 | 3.28–3.51 | 3.28 | -0.12 |
| satisfaction Waitlist | 139 (139) | 3.23 | 3.15–3.31 | 3.49 | 3.37–3.62 | 3.23 | -0.27 |
| field match FWS | 142 (142) | 3.52 | 3.44–3.60 | 3.56 | 3.43–3.69 | 3.52 | -0.04 |
| field match Active ctrl | 136 (136) | 3.33 | 3.26–3.42 | 3.26 | 3.12–3.40 | 3.34 | +0.07 |
| field match Waitlist | 139 (139) | 3.28 | 3.21–3.37 | 3.23 | 3.08–3.37 | 3.29 | +0.06 |

- **Satisfaction**: the published bars equal Table 11's means (3.41, 3.28, 3.23), not the file's. The file's means are higher by 0.31 (FWS), 0.12 (active control) and 0.27 (waitlist); the file's waitlist mean (3.49) is above its active-control mean (3.39), while the figure has the waitlist lowest.
- **Field match**: the bars equal Table 11 (3.52, 3.34, 3.29). The file's means differ by -0.04 to +0.07.
- The file's SDs (0.66 to 0.87) are smaller than Table 11's (0.89 to 0.97), and the file has 417 respondents where Table 11's F(2, 412) implies 415 (`checks.py`, observations 17-18).

## Figure overlays

Red open circles with caps: the file's condition mean and 95% confidence interval, every value of which `replay.py` reproduces; drawn in the figure's own axis units over the published bars.

![Fig. 8C: published, and with the employment_t4_outcomes.csv values drawn on top](overlays/figure_8c_overlay.png)

Fig. 8C of Sun et al. 2026 (CC BY 4.0), with the employment_t4_outcomes.csv values drawn on top.

## Blocks by seed

Two seeds of NumPy's legacy generator.

| seed | generator | blocks | cells | draws used | where |
|---|---|---|---|---|---|
| 77 | NumPy legacy `RandomState` | 1 program (items, sex, age) | 1,850 | normal 0-1664 and the next 185; uniform 185 | `pilot_efa_sample_n185.csv`, B2:K186 |
| 88 | NumPy legacy `RandomState` | 7 columns | 448 | from the first draw: uniform 0-369 (part as 32-bit integers) | `fidelity_coding_20pct.csv`, B2:H65 |
| 88 | NumPy legacy `RandomState` | 2 columns | 834 | normal 4128-5099 (one uniform draw first) | `employment_t4_outcomes.csv`, E2:F487 (filled rows) |
| total | | | 3,132 | | |

The fidelity columns start at the first draw after seeding 88; the employment block lies at normal-stream position 4128 of seed 88, after draws that are not identified.

## Supporting observations

`python checks.py` prints 22 numbered observations. The main ones:

- **Pilot (1-11).** The screen's age block is the block after the item and sex draws (observation 1). The item constants are pinned to about ±0.005 (4). The file does not give the paper's factor analysis: KMO 0.78 against 0.91, Bartlett χ²(28) 176.59 against 987.64 (5); first eigenvalue 2.57 (32.2%) against 4.98 (62.3%) (6); loadings 0.33-0.58 against Table 2's 0.73-0.84, communalities 0.11-0.34 against 0.53-0.71, corrected item-total correlations 0.27-0.47 against 0.67-0.78 (7). The paper drops item 8 as the lowest-loading item; in the file item 1 is lowest (8). The generated file is byte-for-byte identical to the published one (11).
- **Fidelity (12-16, 22).** The two raters' on-topic codes are separate draws; they agree on 45 of 64 submissions, Cohen's κ = -0.07, where the paper reports κ = 0.91 (13). The file has one session for each of 64 participants, although the paper says every submission of each sampled participant was coded (14). The raters' word counts for the same submission agree on 0 of 64 rows (15).
- **Employment (17-21).** The same 69 rows are blank in all four indicators (17). Against Table 11 the file gives satisfaction 3.71/3.39/3.49 (paper 3.41/3.28/3.23) and one-way F = 7.61 and 6.78 for satisfaction and field match (paper 2.84 and 3.51); `signed_agreement` and `n_offers` also differ from Table 11 (18).

## Other files in the supplementary ZIP

The screen saw only the pilot file. Selected columns of the trial files were screened here (`screen/`): the 486 baseline ages of `raw/demographics_clean.csv` match none of the 34,246 streams of 1,105 seeds in the detector's index; the fidelity file's screen found the two elaboration columns (seed 88), from which the rest of that file was worked out. A sliding correlation over seeds 0-200 and a few common seeds (`satisfaction`, `field_match`, `n_offers`, adherence word counts, baseline age) found the employment columns at seed 88 and nothing else; this scan is not part of the repository's scripts. The item-level trial files were not screened.

## Not explained

- The fidelity file's `pid` column (which 64 participants, in which order).
- `signed_agreement` and `n_offers` in the employment file, the 69 blank employment rows, and the 4,128 normal draws before the employment block.
- Why Table 2, the factorability statistics and `efa_eigenvalues.csv` (4.98, 62.3%), the reported κ = 0.91, and Table 11 / Figure 8C do not match the deposited files.
- What `sex` = 1 means in the pilot file.

## Open checks

- Whether an earlier version of this work (preprint, thesis, conference paper) exists; none was looked up.
- The trial's item-level files, scale scores, demographics other than age, and adherence log were not screened exhaustively; other seeds may be present.
- Figures 4 and 8A-B (adherence, signed agreement, offers) were not compared with the files.
- Supplementary Table S4 (`Table_1.docx`) was not compared with the pilot items.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-spreadsheet screen, 2026-12-21).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper presents
as data or results exactly from a standard random-number generator with a well-known seed. The
scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the authors probably used
that language), so you do not need to trust any detection tool: run them and compare the output
with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and
this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
cell it reports as reproduced equals the published value, and any published cell that does
not reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's
output. It does not show how they got there. There can be innocent explanations, such as a
placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
anonymisation. The sections above state what the paper says about the values and what is still
unexplained.

## Technical notes

- NumPy's legacy normal generator makes normals in pairs and keeps the second of a pair for the next call. In the pilot program the 1,665 normal draws before the sex column are an odd number, so one normal is held across the 185 uniform draws and becomes the first age value. The screen's stream (one uniform draw, then normals) has a different value at that position (0.0179 instead of -0.0423); both give age 22.1, and the following 184 values are identical.
- `binomial(1, p)` with p above 0.5 consumes one uniform draw per value and returns 1 when the draw is at or below p.
- `randint(1, 5)` consumes one 32-bit word per value (64 words = 32 uniform doubles); `randint(180, 380)` and `randint(175, 385)` draw masked 8-bit values from 32-bit words and reject values outside the range, so they consume a variable number of words. The elaboration columns start at uniform draw 242.
- The employment block is reproduced as normal draws 4128-5099 of the stream that starts after one uniform draw (the screen's `numpy_legacy:normal:odd` alignment). Any program that consumes an odd number of uniform doubles and a matching number of normals before it gives the same values; which one was used is not known.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | , column 'age' | `np.random.seed(77)`, then `np.random.random_sample()`, then `np.random.normal(22.1, 1.1, 1968)` | — | 1783–1967 | 185 of 185 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `pilot_efa_sample_n185.csv`, `fidelity_coding_20pct.csv`, `employment_t4_outcomes.csv` | the published files, unchanged copies from `Data_Sheet_1.zip` |
| `replay.py` | regenerates every reproduced cell with NumPy and compares; writes `compare.csv` |
| `generate.py` | the complete generating program shown under "Finding" |
| `compare.csv` | file, row, id, column, published, generated (unrounded), difference for each of the 3,132 cells |
| `checks.py` | stream bookkeeping, constant ranges, the paper's statistics recomputed from the files |
| `make_overlays.py` | reads Figure 8 (from `sources/`, not committed) and draws the file's values on panel C; writes `figure_comparison.csv` and `overlays/figure_8c_overlay.png` |
| `figure_comparison.csv`, `overlays/figure_8c_overlay.png` | Figure 8C against the file |
| `screen/` | `rngdetect screen` output for the trial columns screened, and their input CSVs |
| `requirements.txt` | `numpy`, `scipy`, `matplotlib`, `pillow` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
python make_overlays.py   # needs sources/fpsyg-17-1965900-g0008.webp (download link in the script)
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "The author(s) declared that financial support was received for this work and/or its publication. This research was funded by the research topic of Anhui Provincial Entrepreneurship Research Institute Project in 2025 [grant number cyyj2025-06]; the General Project of Humanities and Social Sciences Research of the Ministry of Education in 2023 [grant number 23JDSZ3081]; the key research project of Anhui University of Science and Technology's school-level teaching reform in 2023 [grant number JG202344]; and the key research project of Anhui University of Science and Technology's school level teaching reform in 2023 [grant number JG202343]."
