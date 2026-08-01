"""Round-3 GC seed-2 probe: fields the report does not print.

Reads runs/gridcreatures-s2-t20000-20260801-074238 artifacts only.
Computes: wall seconds + first/last-window ticks/sec, bold (L1+L2)
prediction share and success (same emitted/resolved join as
analysis._prediction_rows), context_rearbitration verdict counts,
context_monitor_fired per 1000-tick window, context acquisitions per
window, p_new / p_new_ctx trajectory (window means), and windowed
context ARI from metrics.jsonl. ASCII only.
"""

import json
import os

RUN = os.path.join(os.path.dirname(os.path.abspath(__file__)), "runs",
                   "gridcreatures-s2-t20000-20260801-074238")
W = 1000


def load(name):
    out = []
    with open(os.path.join(RUN, name)) as f:
        for line in f:
            line = line.strip()
            if line:
                out.append(json.loads(line))
    return out


timing = load("timing.jsonl")
total_sec = sum(t["seconds"] for t in timing)
print("wall_seconds %.1f" % total_sec)
print("tps_first %.2f tps_last %.2f" % (timing[0]["ticks_per_sec"],
                                        timing[-1]["ticks_per_sec"]))

events = load("events.jsonl")

# Bold prediction share/success: join emitted->resolved per chain
# (latest emitted per chain, IC-33), score non-expired channels.
open_pred = {}
rung_n = {}
rung_ok = {}
for ev in events:
    if ev["ev"] == "prediction_emitted":
        open_pred[ev["chain_id"]] = ev
    elif ev["ev"] == "prediction_resolved":
        em = open_pred.pop(ev["chain_id"], None)
        rung = em["rung"] if em else "unknown"
        for ch in ev["channels"]:
            if ch["status"] == "expired":
                continue
            rung_n[rung] = rung_n.get(rung, 0) + 1
            rung_ok[rung] = rung_ok.get(rung, 0) + int(
                ch["status"] == "confirmed")
tot = sum(rung_n.values())
bold_rungs = [r for r in rung_n if r in ("L1", "L2")]
bn = sum(rung_n[r] for r in bold_rungs)
bok = sum(rung_ok[r] for r in bold_rungs)
print("scored_total %d bold_n %d bold_share %.4f bold_success %.4f"
      % (tot, bn, bn / tot, bok / bn))
for r in sorted(rung_n):
    print("  rung %s n %d success %.4f" % (r, rung_n[r],
                                           rung_ok[r] / rung_n[r]))

# Context rearbitration verdicts and per-window context activity.
verd = {}
fires_w = {}
acq_w = {}
rearb_w = {}
for ev in events:
    w = (ev["tick"] - 1) // W
    if ev["ev"] == "context_rearbitration":
        verd[ev["verdict"]] = verd.get(ev["verdict"], 0) + 1
        rearb_w[w] = rearb_w.get(w, 0) + 1
    elif ev["ev"] == "context_monitor_fired":
        fires_w[w] = fires_w.get(w, 0) + 1
    elif ev["ev"] == "context_acquired":
        acq_w[w] = acq_w.get(w, 0) + 1
print("context_rearbitration_verdicts", dict(sorted(verd.items())))
nw = 20
print("ctx_monitor_fires_by_window",
      [fires_w.get(i, 0) for i in range(nw)])
print("ctx_rearb_by_window", [rearb_w.get(i, 0) for i in range(nw)])
print("ctx_acquired_by_window", [acq_w.get(i, 0) for i in range(nw)])

# p_new / p_new_ctx window means from tick_summary.
pn = {}
pnc = {}
cnt = {}
for ev in events:
    if ev["ev"] != "tick_summary":
        continue
    w = (ev["tick"] - 1) // W
    pn[w] = pn.get(w, 0.0) + ev["p_new"]
    pnc[w] = pnc.get(w, 0.0) + ev["p_new_ctx"]
    cnt[w] = cnt.get(w, 0) + 1
print("p_new_by_window",
      ["%.3f" % (pn[i] / cnt[i]) for i in range(nw)])
print("p_new_ctx_by_window",
      ["%.3f" % (pnc[i] / cnt[i]) for i in range(nw)])

# Windowed context ARI from metrics.jsonl.
metrics = load("metrics.jsonl")
rows = []
for m in metrics:
    cm = m.get("context_matching")
    if cm is not None and m.get("window") is not None:
        rows.append((m["window"], cm.get("ari"), cm.get("n_contexts")))
print("ctx_ari_by_window",
      [(str(w), "%.3f" % (a if a is not None else -9.0), n)
       for w, a, n in rows])
