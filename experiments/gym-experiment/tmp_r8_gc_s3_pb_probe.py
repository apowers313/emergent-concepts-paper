# Round 8, R7-A-1 seed-matrix arm: gridcreatures seed 3, dedup=per-bucket.
# Artifact-read-only probe (no learner replay; BUG-16 does not bite, but
# run with PYTHONHASHSEED=0 exported anyway per round discipline).
# Emits: totals, monitor/bifurcation timing vs per-window purity/ARI/pred,
# and lead/lag correlations (fires before vs after purity/ARI drops).
# ASCII only.
import json
import math
import sys
import collections

run_dir = sys.argv[1]


def rows(path):
    out = []
    with open(path) as f:
        for line in f:
            out.append(json.loads(line))
    return out


# Window rows carry per-window counters (monitor_fired etc.); the final
# cumulative summary row lacks them -- exclude it from the series.
allrows = rows(run_dir + "/metrics.jsonl")
win = [r for r in allrows if "window" in r and "monitor_fired" in r]
summary = [r for r in allrows if "monitor_fired" not in r]
summary = summary[-1] if summary else {}

fires = [r.get("monitor_fired", 0) for r in win]
bifs = [r.get("bifurcation", 0) for r in win]
merges = [r.get("merge", 0) for r in win]
ctxfires = [r.get("context_monitor_fired", 0) for r in win]
purity = [r["matching"].get("purity") for r in win]
ari = [r["matching"].get("ari") for r in win]
pred = [r["prediction"].get("success") for r in win]
ncon = [r.get("n_concepts") for r in win]

print("RUN", run_dir)
print("windows", len(win))
print("totals: fires", sum(fires), "bifs", sum(bifs), "merges", sum(merges),
      "ctx_fires", sum(ctxfires),
      "novelty", sum(r.get("novelty_won", 0) for r in win),
      "rearb", sum(r.get("rearbitration", 0) for r in win))
print("fires/w  ", fires)
print("bifs/w   ", bifs)
print("merges/w ", merges)
print("ctxfire/w", ctxfires)
print("purity/w ", [round(x, 3) for x in purity])
print("ari/w    ", [round(x, 3) for x in ari])
print("pred/w   ", [round(x, 3) for x in pred])
print("ncon/w   ", ncon)

q = max(1, len(win) // 4)
print("pred first-quarter mean %.4f last-quarter mean %.4f"
      % (sum(pred[:q]) / q, sum(pred[-q:]) / q))
print("fires by quarter", [sum(fires[i * q:(i + 1) * q]) for i in range(4)])
print("bifs by quarter", [sum(bifs[i * q:(i + 1) * q]) for i in range(4)])


def corr(a, b):
    n = len(a)
    if n < 3:
        return float("nan")
    ma = sum(a) / n
    mb = sum(b) / n
    va = sum((x - ma) ** 2 for x in a)
    vb = sum((x - mb) ** 2 for x in b)
    if va == 0 or vb == 0:
        return float("nan")
    cv = sum((a[i] - ma) * (b[i] - mb) for i in range(n))
    return cv / math.sqrt(va * vb)


# Lead/lag: do fires in window w precede (lead) or follow (lag) drops?
for name, series in (("purity", purity), ("ari", ari), ("pred", pred)):
    d = [series[i + 1] - series[i] for i in range(len(series) - 1)]
    # fires lead: fires[w] vs delta into w+1 ; fires lag: fires[w+1] vs same delta
    lead = corr(fires[:-1], d)
    lag = corr(fires[1:], d)
    same = corr(fires, series)
    print("corr fires vs %-6s : level %+.3f  lead(fires_w, d%s_{w->w+1}) %+.3f"
          "  lag(fires_{w+1}, same delta) %+.3f" % (name, same, name, lead, lag))

# Event-level timing.
ev_ticks = collections.defaultdict(list)
for e in rows(run_dir + "/events.jsonl"):
    k = e.get("ev")
    if k in ("monitor_fired", "bifurcation", "merge", "rearbitration",
             "novelty_won"):
        ev_ticks[k].append(e)

print("fire ticks", [e["tick"] for e in ev_ticks["monitor_fired"]])
print("bif ticks ", [e["tick"] for e in ev_ticks["bifurcation"]])
verd = collections.Counter(e["verdict"] for e in ev_ticks["rearbitration"])
print("rearbitration verdicts", dict(verd))
lam0 = sum(1 for e in ev_ticks["merge"] if e.get("lambda") == 0.0)
print("merges with lambda==0.0 (T-6 empty-record face):", lam0,
      "of", len(ev_ticks["merge"]))
# bifurcation children later absorbed (T-6)
children = {e["new_concept"]: e["tick"] for e in ev_ticks["bifurcation"]}
absorbed = [(e["absorbed_id"], e["tick"]) for e in ev_ticks["merge"]
            if e["absorbed_id"] in children]
print("bifurcation children absorbed by merge:", len(absorbed), "of",
      len(children), "->",
      [(c, children[c], t) for c, t in absorbed])
