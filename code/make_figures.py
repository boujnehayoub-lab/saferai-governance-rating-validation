"""Draws the three figures of the article from the data in this repository.

Usage (from the repository root):
    python code/make_figures.py

Reads  scoring/scores_by_criterion.csv  and  ai_judge/runs/*.json
Writes figures/03_figure1.png, figures/08_figure2.png, figures/11_figure3.png
Needs matplotlib (pip install matplotlib).
"""
import csv, glob, json, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "figures")
AREAS = {"4.1": (.25, ["4.1.1", "4.1.2", "4.1.3", "4.1.4"]),
         "4.2": (.20, ["4.2.1", "4.2.2", "4.2.3", "4.2.4", "4.2.5", "4.2.6"]),
         "4.3": (.20, ["4.3.1", "4.3.2"]), "4.4": (.20, ["4.4.1", "4.4.2"]),
         "4.5": (.10, ["4.5.1", "4.5.2", "4.5.3"]), "4.6": (.05, ["4.6.1", "4.6.2", "4.6.3"])}
CRIT = [c for _, cs in AREAS.values() for c in cs]


def total(s):
    """Governance total with SaferAI's area weights."""
    return sum(w * sum(s[c] for c in cs) / len(cs) for w, cs in AREAS.values())


rows = {r["id"]: r for r in csv.DictReader(open(os.path.join(ROOT, "scoring", "scores_by_criterion.csv")))}
saferai = round(total({c: int(rows[c]["saferai_v3_0"]) for c in CRIT}), 1)
mine30 = round(total({c: int(rows[c]["my_v3_0"]) for c in CRIT}), 1)
mine31 = round(total({c: int(rows[c]["my_v3_1"]) for c in CRIT}), 1)
files = sorted(glob.glob(os.path.join(ROOT, "ai_judge", "runs", "v3.0_run*.json")),
               key=lambda p: int(p.split("run")[-1].split(".")[0]))
runs = [round(total({s["id"]: s["score"] for s in json.load(open(f))["scores"]}), 1) for f in files]

BLUE, INK, MUTE, GRID = "#257de0", "#191919", "#666666", "#e6e6e6"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 12, "axes.edgecolor": GRID, "axes.labelcolor": MUTE,
                     "xtick.color": MUTE, "ytick.color": INK, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.spines.left": False, "figure.facecolor": "white", "axes.facecolor": "white"})

# Figure 1: governance score by rater and version
fig, ax = plt.subplots(figsize=(9, 3.6), dpi=200)
labels = ["SaferAI, v3.0", "AI judge, v3.0 (10 runs)", "Author, v3.0", "Author, v3.1"]
ax.hlines(2, min(runs), max(runs), color=BLUE, lw=2, alpha=.35, zorder=1)
ax.scatter(runs, [2] * len(runs), s=70, color=BLUE, alpha=.55, edgecolor="white", linewidth=1.5, zorder=2)
for y, v in ((3, saferai), (1, mine30), (0, mine31)):
    ax.scatter([v], [y], s=110, color=BLUE, edgecolor="white", linewidth=2, zorder=3)
    ax.text(v + .45, y, f"{v:.1f}%", va="center", color=INK, fontsize=12)
ax.text(max(runs) + .45, 2, f"{min(runs):.1f}% to {max(runs):.1f}%", va="center", color=INK, fontsize=12)
ax.set_yticks([3, 2, 1, 0]); ax.set_yticklabels(labels); ax.set_ylim(-.6, 3.6); ax.set_xlim(8, 26)
ax.set_xlabel("Risk-governance score (SaferAI's weights, 20 criteria)")
ax.xaxis.grid(True, color=GRID); ax.set_axisbelow(True); ax.tick_params(length=0)
ax.set_title("Figure 1. Google DeepMind's governance score by rater and version", loc="left", color=INK, fontsize=13, pad=12)
fig.tight_layout(); fig.savefig(os.path.join(OUT, "03_figure1.png")); plt.close(fig)

# Figure 2: three sources of difference
fig, ax = plt.subplots(figsize=(9, 3.0), dpi=200)
names = ["Different human rater,\nsame document (v3.0)", "AI judge, lowest to highest run,\nsame document (v3.0)",
         "Framework update,\nsame rater (v3.0 to v3.1)"]
vals = [round(mine30 - saferai, 1), round(max(runs) - min(runs), 1), round(mine31 - mine30, 1)]
ax.barh([2, 1, 0], vals, height=.5, color=BLUE)
for y, v in zip([2, 1, 0], vals):
    ax.text(v + .12, y, f"{v:.1f} points", va="center", color=INK, fontsize=12)
ax.set_yticks([2, 1, 0]); ax.set_yticklabels(names); ax.set_xlim(0, 8.5)
ax.set_xlabel("Difference in governance score (percentage points)")
ax.xaxis.grid(True, color=GRID); ax.set_axisbelow(True); ax.tick_params(length=0)
ax.set_title("Figure 2. The update effect is smaller than the rater effect", loc="left", color=INK, fontsize=13, pad=12)
fig.tight_layout(); fig.savefig(os.path.join(OUT, "08_figure2.png")); plt.close(fig)

# Figure 3: AI judge total in each run
fig, ax = plt.subplots(figsize=(9, 3.8), dpi=200)
x = list(range(1, len(runs) + 1))
ax.bar(x, runs, width=.6, color=BLUE)
for xi, v in zip(x, runs):
    ax.text(xi, v - 1.3, f"{v:.1f}", ha="center", color="white", fontsize=10.5, fontweight="bold")
for v, lab in ((mine30, f"Author, v3.0: {mine30:.1f}%"), (saferai, f"SaferAI, v3.0: {saferai:.1f}%")):
    ax.axhline(v, color=MUTE, lw=1.2, ls=(0, (4, 3)))
    ax.text(len(runs) + .75, v, lab, va="center", ha="left", color=MUTE, fontsize=10.5)
ax.set_xticks(x); ax.set_xlim(.3, len(runs) + .7); ax.set_ylim(0, 22)
ax.set_xlabel("Run"); ax.set_ylabel("Governance score (%)")
ax.yaxis.grid(True, color=GRID); ax.set_axisbelow(True); ax.tick_params(length=0)
ax.spines["bottom"].set_color(GRID)
ax.set_title("Figure 3. AI judge: governance score in each of ten runs on v3.0", loc="left", color=INK, fontsize=13, pad=12)
fig.subplots_adjust(right=.78, bottom=.17, top=.88, left=.08)
fig.savefig(os.path.join(OUT, "11_figure3.png")); plt.close(fig)
print("Figures written to", OUT)
