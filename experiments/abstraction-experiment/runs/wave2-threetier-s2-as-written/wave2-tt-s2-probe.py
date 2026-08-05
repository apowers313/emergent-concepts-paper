# wave2-tt-s2-probe.py -- run-owner analysis probe for
# runs/wave2-threetier-s2-as-written (wave-2 slot: threetier seed 2,
# 60000 ticks, as-written; manifest slot name wave2-threetier-t60000-s2).
# Computes the wave-watch quantities the evaluator must not miss:
#   1. consolidation shape census + certified FULL MERGE count (Qa/W2-1)
#   2. hierarchy formation timeline (first parent tick, parents at end,
#      formation vs teardown trend) (Qb/W2-2)
#   3. inherited-provenance emission share by quarter + rung census (Qc)
#   4. context-tier trajectory (W2-3)
#   5. cost trend vs the r5 wall model (W2-4) + 50k checkpoint
#      re-derivation (R-3 / pace_cap_contingency)
# Pure analysis over retained artifacts; writes nothing into the run.
# ASCII only; numpy only; PYTHONHASHSEED=0.

import json
import os
import sys

import numpy as np

RUN = sys.argv[1] if len(sys.argv) > 1 else \
    "runs/wave2-threetier-s2-as-written"
CAP = 10800.0
PLANNED_WALL = 3956.0        # manifest expected_wall (seed-1 fit basis)
FIT_A = 0.00935              # registered threetier fit (wall-model r5)
FIT_B = 2.512e-05


def load_jsonl(path):
    out = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line:
                out.append(json.loads(line))
    return out


timing = load_jsonl(os.path.join(RUN, "timing.jsonl"))
observed = timing[-1]["window_end_tick"] if timing else 0
print("== RUN {} ==".format(RUN))
print("observed span (last timing window): {}".format(observed))

# ---- 1. consolidation shape census -----------------------------------
shapes = {}
first_full_merge = None
starved = 0
merge_verdicts = {}
first_parent_event = {}
pair_cert_states = {}
prov_q = {}      # quarter -> {provenance: count}
rung_q = {}
ctx_acquired = 0
n_pred = 0
first_inh_tick = None
quarter = max(1, observed // 4)

ev_counts = {}
path = os.path.join(RUN, "events.jsonl")
with open(path) as f:
    for line in f:
        d = json.loads(line)
        ev = d.get("ev")
        ev_counts[ev] = ev_counts.get(ev, 0) + 1
        if ev == "consolidation_fired":
            key = (d.get("tier"), d.get("shape"))
            shapes[key] = shapes.get(key, 0) + 1
            if d.get("starved"):
                starved += 1
            if d.get("shape") == "full_merge" and first_full_merge is None:
                first_full_merge = d
        elif ev == "merge_test":
            key = (d.get("tier"), d.get("verdict"))
            merge_verdicts[key] = merge_verdicts.get(key, 0) + 1
        elif ev == "pair_channel_certified":
            key = (d.get("tier"), d.get("state"))
            pair_cert_states[key] = pair_cert_states.get(key, 0) + 1
        elif ev == "context_acquired":
            ctx_acquired += 1
        elif ev == "prediction_emitted":
            n_pred += 1
            q = min(3, (d.get("tick", 0) - 1) // quarter)
            rq = rung_q.setdefault(q, {})
            r = d.get("rung")
            rq[r] = rq.get(r, 0) + 1
            pq = prov_q.setdefault(q, {})
            for ch in d.get("channels", []):
                p = ch.get("provenance", "own")
                pq[p] = pq.get(p, 0) + 1
                if p == "inherited" and first_inh_tick is None:
                    first_inh_tick = d.get("tick")

print("\n-- event census --")
for k in sorted(ev_counts, key=lambda k: -ev_counts[k]):
    print("  {:>8} {}".format(ev_counts[k], k))

print("\n-- 1. consolidation shape census (tier, shape) --")
for k in sorted(shapes):
    print("  {} {}: {}".format(k[0], k[1], shapes[k]))
print("  starved fires: {}".format(starved))
print("  CERTIFIED FULL MERGES: {}".format(
    sum(v for k, v in shapes.items() if k[1] == "full_merge")))
if first_full_merge:
    print("  first full merge: {}".format(json.dumps(first_full_merge)))
print("  merge_test verdicts (tier, verdict):")
for k in sorted(merge_verdicts):
    print("    {} {}: {}".format(k[0], k[1], merge_verdicts[k]))
print("  pair_channel_certified states (tier, state):")
for k in sorted(pair_cert_states):
    print("    {} {}: {}".format(k[0], k[1], pair_cert_states[k]))

# ---- 2. hierarchy formation timeline ---------------------------------
print("\n-- 2. hierarchy formation timeline (timing.jsonl windows) --")
first_cp = None
first_xp = None
for w in timing:
    if w.get("concept_parents", 0) > 0 and first_cp is None:
        first_cp = w["window_end_tick"]
    if w.get("context_parents", 0) > 0 and first_xp is None:
        first_xp = w["window_end_tick"]
print("  first window with concept parents > 0: {}".format(first_cp))
print("  first window with context parents > 0: {}".format(first_xp))
last = timing[-1] if timing else {}
print("  at end: concept_parents={} context_parents={}".format(
    last.get("concept_parents"), last.get("context_parents")))
cp_series = [(w["window_end_tick"], w.get("concept_parents", 0),
              w.get("context_parents", 0)) for w in timing]
step = max(1, len(cp_series) // 12)
print("  parent trajectory (tick: concept/context):")
for t, c, x in cp_series[::step]:
    print("    {:>6}: {}/{}".format(t, c, x))

# ---- 3. inherited-provenance emission share --------------------------
print("\n-- 3. provenance share by quarter (channel emissions) --")
for q in sorted(prov_q):
    tot = sum(prov_q[q].values())
    row = "  Q{} (n={}): ".format(q + 1, tot)
    for p in ("own", "inherited", "fallback"):
        c = prov_q[q].get(p, 0)
        row += "{}={} ({:.3f}) ".format(p, c, c / tot if tot else 0.0)
    print(row)
print("  first inherited-provenance emission tick: {}".format(
    first_inh_tick))
print("  rung census by quarter:")
for q in sorted(rung_q):
    print("    Q{}: {}".format(q + 1, sorted(
        rung_q[q].items(), key=lambda kv: -kv[1])))

# ---- 4. context-tier trajectory --------------------------------------
print("\n-- 4. context tier --")
print("  context_acquired events: {}".format(ctx_acquired))
lc = [(w["window_end_tick"], w.get("live_contexts")) for w in timing]
print("  live_contexts trajectory:")
for t, c in lc[::step]:
    print("    {:>6}: {}".format(t, c))

# ---- 5. cost trend vs wall model -------------------------------------
print("\n-- 5. cost vs r5 wall model --")
secs = np.array([w["seconds"] for w in timing])
ticks = np.array([w["window_ticks"] for w in timing])
M = np.array([w["live_concepts"] + w["live_contexts"]
              + w["relationship_nodes"] for w in timing])
spt = secs / ticks
cum = float(np.sum(secs))
print("  cumulative wall: {:.0f} s ({:.2f} h); planned 3956 s; cap 10800 s"
      .format(cum, cum / 3600.0))
print("  pace: first window {:.2f} t/s, last window {:.2f} t/s, "
      "cumulative {:.2f} t/s".format(
          ticks[0] / secs[0], ticks[-1] / secs[-1],
          float(np.sum(ticks)) / cum))
print("  M range: {} -> {}".format(int(M[0]), int(M[-1])))
pred_spt = FIT_A + FIT_B * M
print("  registered fit prediction on own M: predicted total {:.0f} s"
      .format(float(np.sum(pred_spt * ticks))))
# own OLS fit sec/tick = a + b*M
A = np.vstack([np.ones_like(M, dtype=float), M.astype(float)]).T
coef, res, _, _ = np.linalg.lstsq(A, spt, rcond=None)
ss_tot = float(np.sum((spt - spt.mean()) ** 2))
r2 = 1.0 - float(res[0]) / ss_tot if len(res) and ss_tot > 0 else float("nan")
print("  own fit: a={:.5f} b={:.4g} R2={:.3f}".format(
    coef[0], coef[1], r2))
# R-3 50k checkpoint re-derivation (post-hoc from retained timing)
idx50 = [i for i, w in enumerate(timing) if w["window_end_tick"] >= 50000]
if idx50:
    i50 = idx50[0]
    elapsed50 = float(np.sum(secs[: i50 + 1]))
    M50 = M[: i50 + 1]
    A50 = np.vstack([np.ones(i50 + 1), M50.astype(float)]).T
    c50, _, _, _ = np.linalg.lstsq(A50, spt[: i50 + 1], rcond=None)
    dM = (M50[-1] - M50[0]) / max(1, i50) if i50 else 0.0
    rem = 0.0
    m = float(M50[-1])
    for _ in range(10):  # 10 x 1000-tick windows to 60k
        rem += (c50[0] + c50[1] * m) * 1000.0
        m += dM
    print("  R-3 50k checkpoint (post-hoc, own timing, r5 form):")
    print("    elapsed at 50k: {:.0f} s; re-derived remainder to 60k: "
          "{:.0f} s; remaining cap budget: {:.0f} s -> {}".format(
              elapsed50, rem, CAP - elapsed50,
              "WITHIN CAP" if rem <= CAP - elapsed50 else "EXPECT TRUNCATE"))
else:
    print("  run did not reach 50k: no checkpoint row")

# truncation note?
tn = os.path.join(RUN, "TRUNCATION-NOTE.md")
print("\nTRUNCATION-NOTE.md present: {}".format(os.path.exists(tn)))
