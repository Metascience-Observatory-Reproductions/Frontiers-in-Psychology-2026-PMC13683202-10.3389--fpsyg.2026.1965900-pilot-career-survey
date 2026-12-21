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
