import json, random, sys
random.seed(20261130)
d = json.load(open(sys.argv[1]))
A = d["all"]; me = d["me"]
names = ["Anthropic", "OpenAI", "G42", "Meta", "Google DeepMind", "Microsoft", "Amazon", "xAI", "NVIDIA", "Magic", "Naver", "Cohere"]
DM = 4
areas = {"4.1": (.25, ["4.1.1", "4.1.2", "4.1.3", "4.1.4"]), "4.2": (.20, ["4.2.1", "4.2.2", "4.2.3", "4.2.4", "4.2.5", "4.2.6"]),
         "4.3": (.20, ["4.3.1", "4.3.2"]), "4.4": (.20, ["4.4.1", "4.4.2"]), "4.5": (.10, ["4.5.1", "4.5.2", "4.5.3"]),
         "4.6": (.05, ["4.6.1", "4.6.2", "4.6.3"])}
crit = [c for _, cs in areas.values() for c in cs]

def comp(j, mine=False):
    return {c: (me[c] if (mine and j == DM) else A[c][j]) for c in crit}

def total(s, w=None, skip_zero=False):
    w = w or {k: v[0] for k, v in areas.items()}
    num = den = 0
    for k, (_, cs) in areas.items():
        vals = [s[c] for c in cs if not (skip_zero and s[c] == 0)]
        if not vals:
            continue
        num += w[k] * sum(vals) / len(vals); den += w[k]
    return num / den if den else float("nan")

def ranks(vals):
    order = sorted(range(12), key=lambda i: -vals[i])
    r = [0] * 12
    for pos, i in enumerate(order):
        r[i] = pos + 1
    return r

def spearman(a, b):
    n = len(a); ma = sum(a) / n; mb = sum(b) / n
    return sum((x - ma) * (y - mb) for x, y in zip(a, b)) / (sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b)) ** .5

out = {}
for mine in (False, True):
    tag = "mine" if mine else "saferai"
    S = [comp(j, mine) for j in range(12)]
    base = [total(s) for s in S]
    eqa = [total(s, {k: 1 / 6 for k in areas}) for s in S]
    eqc = [sum(s[c] for c in crit) / 20 for s in S]
    unk = [total(s, skip_zero=True) for s in S]
    amin = [min(sum(s[c] for c in cs) / len(cs) for _, cs in areas.values()) for s in S]
    geo = []
    for s in S:
        g = 1.0
        for k, (w, cs) in areas.items():
            g *= (sum(s[c] for c in cs) / len(cs) + 1) ** w
        geo.append(g - 1)
    rb = ranks(base)
    res = {"base": base, "equal_area": eqa, "equal_criterion": eqc, "zero_as_unknown": unk, "weakest_area": amin, "geometric": geo}
    out[tag] = {k: {"dm_score": round(v[DM], 1), "dm_rank": ranks(v)[DM], "spearman_vs_base": round(spearman(ranks(v), rb), 2),
                    "top3": [names[i] for i in sorted(range(12), key=lambda i: -v[i])[:3]],
                    "moved2plus": [names[i] for i in range(12) if abs(ranks(v)[i] - rb[i]) >= 2]} for k, v in res.items()}
    # Monte Carlo over area weights
    N = 20000; dmr = []; rk = [[] for _ in range(12)]; top1 = 0; sp = []
    for _ in range(N):
        g = [random.gammavariate(1, 1) for _ in areas]; t = sum(g)
        w = {k: x / t for k, x in zip(areas, g)}
        v = [total(s, w) for s in S]; r = ranks(v)
        dmr.append(r[DM]); sp.append(spearman(r, rb)); top1 += (r[0] == 1)
        for i in range(12): rk[i].append(r[i])
    dmr.sort()
    out[tag]["monte_carlo"] = {"dm_rank_min": dmr[0], "dm_rank_p5": dmr[int(.05 * N)], "dm_rank_median": dmr[N // 2], "dm_rank_p95": dmr[int(.95 * N)],
                               "dm_rank_max": dmr[-1], "anthropic_first_share": round(top1 / N, 2), "spearman_median": round(sorted(sp)[N // 2], 2),
                               "spearman_p5": round(sorted(sp)[int(.05 * N)], 2),
                               "rank_range_by_company": {names[i]: [min(rk[i]), max(rk[i])] for i in range(12)}}
    out[tag]["zeros"] = {names[i]: sum(1 for c in crit if S[i][c] == 0) for i in range(12)}
    out[tag]["base_rank"] = {names[i]: rb[i] for i in range(12)}
    out[tag]["base_scores"] = {names[i]: round(base[i], 1) for i in range(12)}
    out[tag]["unk_scores"] = {names[i]: round(unk[i], 1) for i in range(12)}
    out[tag]["unk_rank"] = {names[i]: ranks(unk)[i] for i in range(12)}
    out[tag]["zero_areas"] = {names[i]: [k for k, (_, cs) in areas.items() if sum(S[i][c] for c in cs) == 0] for i in range(12)}
json.dump(out, open(sys.argv[2], "w"), indent=1)
for tag in out:
    print("==", tag)
    for k, v in out[tag].items():
        print(k, json.dumps(v))
