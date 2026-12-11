"""Agreement statistics and AI-judge analysis.

Usage (from the repository root):
    python analysis/agreement_and_judge.py

Reads  scoring/scores_by_criterion.csv  and  ai_judge/runs/*.json
Needs Python 3 only (no extra packages).
"""
import csv, glob, itertools, json, os, statistics

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEVELS = [0, 10, 25, 50, 75, 90, 100]
AREAS = {"4.1": (.25, ["4.1.1", "4.1.2", "4.1.3", "4.1.4"]),
         "4.2": (.20, ["4.2.1", "4.2.2", "4.2.3", "4.2.4", "4.2.5", "4.2.6"]),
         "4.3": (.20, ["4.3.1", "4.3.2"]), "4.4": (.20, ["4.4.1", "4.4.2"]),
         "4.5": (.10, ["4.5.1", "4.5.2", "4.5.3"]), "4.6": (.05, ["4.6.1", "4.6.2", "4.6.3"])}
CRIT = [c for _, cs in AREAS.values() for c in cs]          # SaferAI's 20 governance criteria


def total(s):
    """Governance total with SaferAI's area weights."""
    return sum(w * sum(s[c] for c in cs) / len(cs) for w, cs in AREAS.values())


def kappa(a, b, weighted=False):
    """Cohen's kappa on the seven scale levels; linear weights if weighted=True."""
    k = len(LEVELS); n = len(a)
    ia = [LEVELS.index(x) for x in a]; ib = [LEVELS.index(x) for x in b]
    obs = [[0.0] * k for _ in range(k)]
    for x, y in zip(ia, ib):
        obs[x][y] += 1 / n
    pa = [sum(row) for row in obs]; pb = [sum(obs[i][j] for i in range(k)) for j in range(k)]
    w = lambda i, j: (abs(i - j) / (k - 1)) if weighted else (0 if i == j else 1)
    d_obs = sum(w(i, j) * obs[i][j] for i in range(k) for j in range(k))
    d_exp = sum(w(i, j) * pa[i] * pb[j] for i in range(k) for j in range(k))
    return 1 - d_obs / d_exp


def avg_ranks(v):
    order = sorted(range(len(v)), key=lambda i: v[i]); r = [0.0] * len(v); i = 0
    while i < len(v):
        j = i
        while j + 1 < len(v) and v[order[j + 1]] == v[order[i]]:
            j += 1
        for m in range(i, j + 1):
            r[order[m]] = (i + j) / 2 + 1
        i = j + 1
    return r


def spearman(a, b):
    ra, rb = avg_ranks(a), avg_ranks(b); n = len(a); ma = sum(ra) / n; mb = sum(rb) / n
    return sum((x - ma) * (y - mb) for x, y in zip(ra, rb)) / (
        sum((x - ma) ** 2 for x in ra) * sum((y - mb) ** 2 for y in rb)) ** .5


def agreement(a, b):
    steps = [abs(LEVELS.index(x) - LEVELS.index(y)) for x, y in zip(a, b)]
    return {"same": sum(s == 0 for s in steps), "within_one_step": sum(s <= 1 for s in steps),
            "kappa": round(kappa(a, b), 2), "weighted_kappa": round(kappa(a, b, True), 2)}


rows = {r["id"]: r for r in csv.DictReader(open(os.path.join(ROOT, "scoring", "scores_by_criterion.csv")))}
saferai = {c: int(rows[c]["saferai_v3_0"]) for c in CRIT}
mine30 = {c: int(rows[c]["my_v3_0"]) for c in CRIT}
mine31 = {c: int(rows[c]["my_v3_1"]) for c in CRIT}
vec = lambda s: [s[c] for c in CRIT]

print("== Rater effect: my v3.0 scores against SaferAI's (20 criteria)")
res = agreement(vec(mine30), vec(saferai))
res["spearman"] = round(spearman(vec(mine30), vec(saferai)), 2)
res["higher"] = sum(mine30[c] > saferai[c] for c in CRIT); res["lower"] = sum(mine30[c] < saferai[c] for c in CRIT)
res["mean_abs_difference"] = round(sum(abs(mine30[c] - saferai[c]) for c in CRIT) / 20, 1)
print(res)
print("totals: SaferAI %.1f, mine v3.0 %.1f, mine v3.1 %.1f" % (total(saferai), total(mine30), total(mine31)))

print("\n== Update effect: my v3.1 against my v3.0")
print({"rose": [c for c in CRIT if mine31[c] > mine30[c]], "fell": [c for c in CRIT if mine31[c] < mine30[c]],
       "change_in_total": round(total(mine31) - total(mine30), 1)})

runs = []
for f in sorted(glob.glob(os.path.join(ROOT, "ai_judge", "runs", "v3.0_run*.json")),
                key=lambda p: int(p.split("run")[-1].split(".")[0])):
    runs.append({s["id"]: s["score"] for s in json.load(open(f))["scores"]})
print("\n== AI judge: %d runs on v3.0" % len(runs))
totals = [round(total(r), 1) for r in runs]
print("governance total per run:", totals, "range %.1f" % (max(totals) - min(totals)))
allc = list(runs[0])
print("criteria identical in all runs: %d of %d (%d of the 20)" % (
    sum(len({r[c] for r in runs}) == 1 for c in allc), len(allc), sum(len({r[c] for r in runs}) == 1 for c in CRIT)))
pairs = list(itertools.combinations(range(len(runs)), 2))
pw = [sum(runs[i][c] == runs[j][c] for c in allc) / len(allc) for i, j in pairs]
print("pairwise identical scores: mean %.0f%%, min %.0f%%, max %.0f%%" % (100 * statistics.mean(pw), 100 * min(pw), 100 * max(pw)))
for label, human in (("me", mine30), ("SaferAI", saferai)):
    ag = [agreement([r[c] for c in CRIT], vec(human)) for r in runs]
    print("judge vs %s: same %.1f (%d to %d), within one step %.1f, weighted kappa %.2f (%.2f to %.2f)" % (
        label, statistics.mean(a["same"] for a in ag), min(a["same"] for a in ag), max(a["same"] for a in ag),
        statistics.mean(a["within_one_step"] for a in ag), statistics.mean(a["weighted_kappa"] for a in ag),
        min(a["weighted_kappa"] for a in ag), max(a["weighted_kappa"] for a in ag)))

print("\n== How the result depends on the number of runs")
print("(every subset of k runs, median score per criterion, SaferAI's weights)")
for k in (1, 3, 5, 7):
    ts = sorted(total({c: statistics.median_low([runs[i][c] for i in comb]) for c in CRIT})
                for comb in itertools.combinations(range(len(runs)), k))
    print("k=%d: %d subsets, totals from %.1f to %.1f" % (k, len(ts), ts[0], ts[-1]))
