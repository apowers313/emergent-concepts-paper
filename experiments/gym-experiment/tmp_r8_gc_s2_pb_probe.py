# Round-8 probe: r8-gridcreatures-s2-per-bucket (R7-A-1 seed matrix, per-bucket arm)
# Artifact reads only (metrics.jsonl + events.jsonl); no learner replay, so
# BUG-16 does not bite, but we follow the discipline anyway.
import json, os, sys

if os.environ.get("PYTHONHASHSEED") != "0":
    sys.exit("refuse: export PYTHONHASHSEED=0 in the parent env (BUG-16)")

RUN = "runs/r8-gridcreatures-s2-per-bucket"

windows = [json.loads(l) for l in open(os.path.join(RUN, "metrics.jsonl"))]
windows = [w for w in windows if "tick_lo" in w]

print("=== per-window trend (w, ticks, n_concepts, purity, ARI, pred, mon_fires, ctx_fires, bifs, merges, rearbs) ===")
for w in windows:
    m = w["matching"]
    p = w["prediction"]
    print("%2d %5d-%5d  nc=%2d  pur=%.3f ari=%.3f  pred=%.3f  fires=%2d ctxf=%3d bif=%d mrg=%d rearb=%d newc=%d newk=%d" % (
        w["window"], w["tick_lo"], w["tick_hi"], w["n_concepts"],
        m.get("purity", float("nan")) if m else float("nan"),
        m.get("ari", float("nan")) if m else float("nan"),
        p.get("success", float("nan")) if p else float("nan"),
        w["monitor_fired"], w["context_monitor_fired"], w["bifurcation"],
        w["merge"], w["rearbitration"], w["concept_creation"], w["context_creation"]))

# Event timing
fires, bifs, merges, rearbs, novel = [], [], [], [], []
for line in open(os.path.join(RUN, "events.jsonl")):
    e = json.loads(line)
    ev = e.get("ev")
    if ev == "monitor_fired": fires.append(e)
    elif ev == "bifurcation": bifs.append(e)
    elif ev == "merge": merges.append(e)
    elif ev == "rearbitration": rearbs.append(e)
    elif ev == "novelty_won": novel.append(e)

print()
print("=== counts: monitor_fired %d, bifurcation %d, merge %d, rearbitration %d, novelty_won %d ===" % (
    len(fires), len(bifs), len(merges), len(rearbs), len(novel)))
print("fire ticks:", [e["tick"] for e in fires])
print("bifurcation ticks:", [e["tick"] for e in bifs])
verd = {}
for e in rearbs:
    v = e.get("verdict", "?")
    verd[v] = verd.get(v, 0) + 1
print("rearbitration verdicts:", verd)
print("novelty_won ticks (post-1k):", [e["tick"] for e in novel if e["tick"] > 1000][:40])

# Timing vs decline: quarter aggregates and fires-before/after analysis
q = len(windows) // 4
def agg(ws, key, sub):
    vals = [w[key].get(sub) for w in ws if w.get(key) and w[key].get(sub) is not None]
    return sum(vals) / len(vals) if vals else float("nan")
print()
print("=== quarter means ===")
for i in range(4):
    ws = windows[i*q:(i+1)*q] if i < 3 else windows[3*q:]
    print("Q%d: purity=%.3f ari=%.3f pred=%.3f fires=%.2f/w bif=%.2f/w" % (
        i+1, agg(ws, "matching", "purity"), agg(ws, "matching", "ari"),
        agg(ws, "prediction", "success"),
        sum(w["monitor_fired"] for w in ws)/len(ws),
        sum(w["bifurcation"] for w in ws)/len(ws)))

# Identify worst sustained ARI decline: peak window then post-peak trough
aris = [(w["window"], w["matching"].get("ari")) for w in windows if w.get("matching") and w["matching"].get("ari") is not None]
peak_w, peak_v = max(aris, key=lambda t: t[1])
post = [t for t in aris if t[0] > peak_w]
if post:
    trough_w, trough_v = min(post, key=lambda t: t[1])
    print()
    print("ARI peak w%d=%.3f -> post-peak trough w%d=%.3f" % (peak_w, peak_v, trough_w, trough_v))
    peak_tick = windows[peak_w]["tick_hi"]
    trough_tick = windows[trough_w]["tick_hi"]
    fb = sum(1 for e in fires if e["tick"] <= peak_tick)
    fd = sum(1 for e in fires if peak_tick < e["tick"] <= trough_tick)
    fa = sum(1 for e in fires if e["tick"] > trough_tick)
    bb = sum(1 for e in bifs if e["tick"] <= peak_tick)
    bd = sum(1 for e in bifs if peak_tick < e["tick"] <= trough_tick)
    ba = sum(1 for e in bifs if e["tick"] > trough_tick)
    print("fires: before-peak %d / during-decline %d / after-trough %d" % (fb, fd, fa))
    print("bifs:  before-peak %d / during-decline %d / after-trough %d" % (bb, bd, ba))

# Cross-correlation: fires in window w vs ARI delta in w+1..w+2 (does churn precede drops?)
mon = [w["monitor_fired"] + w["bifurcation"] for w in windows]
ariv = [w["matching"].get("ari") if w.get("matching") else None for w in windows]
pairs = []
for i in range(len(windows) - 1):
    if ariv[i] is not None and ariv[i+1] is not None:
        pairs.append((mon[i], ariv[i+1] - ariv[i]))
if len(pairs) > 3:
    n = len(pairs)
    mx = sum(p[0] for p in pairs)/n; my = sum(p[1] for p in pairs)/n
    num = sum((p[0]-mx)*(p[1]-my) for p in pairs)
    dx = sum((p[0]-mx)**2 for p in pairs)**0.5; dy = sum((p[1]-my)**2 for p in pairs)**0.5
    print("corr(fires+bifs in w, ARI delta w->w+1) = %.3f (n=%d)" % (num/(dx*dy) if dx*dy else float("nan"), n))
same = []
for i in range(len(windows)):
    if ariv[i] is not None and i > 0 and ariv[i-1] is not None:
        same.append((mon[i], ariv[i] - ariv[i-1]))
if len(same) > 3:
    n = len(same)
    mx = sum(p[0] for p in same)/n; my = sum(p[1] for p in same)/n
    num = sum((p[0]-mx)*(p[1]-my) for p in same)
    dx = sum((p[0]-mx)**2 for p in same)**0.5; dy = sum((p[1]-my)**2 for p in same)**0.5
    print("corr(fires+bifs in w, ARI delta w-1->w) = %.3f (n=%d)" % (num/(dx*dy) if dx*dy else float("nan"), n))

# Prediction decline timing vs fire timing
preds = [(w["window"], w["prediction"].get("success")) for w in windows if w.get("prediction") and w["prediction"].get("success") is not None]
pp_w, pp_v = max(preds, key=lambda t: t[1])
print("pred success peak w%d=%.3f; last window w%d=%.3f" % (pp_w, pp_v, preds[-1][0], preds[-1][1]))
