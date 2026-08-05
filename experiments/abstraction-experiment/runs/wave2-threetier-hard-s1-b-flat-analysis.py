# Wave-2 run-owner analysis probe: wave2-threetier-hard-s1-b-flat
# (B-FLAT twin of runs/wave2-threetier-hard-t60000-s1 per
# waves/wave2-manifest.json launch slot wave2-threetier-hard-t60000-s1-bflat;
# tasked run-id differs from the manifest's -- recorded in the run summary).
# Read-only over retained artifacts; PYTHONHASHSEED=0.
# Sections: (1) span/truncation, (2) timing/cost vs wall model,
# (3) twin-integrity census (parents / consolidations / inherited
# provenance MUST be absent under b-flat), (4) emission coverage and
# confirm rates per channel per quarter (D-6 watch; FILL-32 off-ceiling
# check), (5) context tier trajectory, (6) event census.

import json
import os
import sys
import collections

RD = sys.argv[1] if len(sys.argv) > 1 else (
    "/home/apowers/Projects/emergent-concepts-paper/experiments/"
    "abstraction-experiment/runs/wave2-threetier-hard-s1-b-flat")
PLANNED_WALL_S = 3886.0   # manifest expected_wall (own-fit), cap 10800
CONFIG_TICKS = 60000

print("== run dir:", RD)

# ---- (1) span / truncation ------------------------------------------------
trunc = os.path.join(RD, "TRUNCATION-NOTE.md")
truncated = os.path.exists(trunc)
timing = [json.loads(l) for l in open(os.path.join(RD, "timing.jsonl"))]
observed = max(t["window_end_tick"] for t in timing) if timing else 0
total_wall = sum(t["seconds"] for t in timing)
print("observed_span_ticks:", observed, "of configured", CONFIG_TICKS)
print("truncated:", truncated)
if truncated:
    print(open(trunc).read())

# ---- (2) cost vs wall model ----------------------------------------------
print("\n== timing (window_end, t/s, live_concepts, live_contexts,"
      " transforms, rel_nodes, concept_parents, context_parents)")
for t in timing:
    print("  {:6d} {:7.2f} {:5d} {:5d} {:6d} {:6d} {:3d} {:3d}".format(
        t["window_end_tick"], t["ticks_per_sec"], t["live_concepts"],
        t["live_contexts"], t["live_transforms"], t["relationship_nodes"],
        t.get("concept_parents", -1), t.get("context_parents", -1)))
print("total_wall_seconds: {:.0f} (planned {:.0f}, cap 10800)".format(
    total_wall, PLANNED_WALL_S))
if timing:
    print("pace first/last window: {:.2f} / {:.2f} t/s; cumulative {:.2f}"
          .format(timing[0]["ticks_per_sec"], timing[-1]["ticks_per_sec"],
                  observed / total_wall if total_wall else float("nan")))

# ---- (3)-(6) one pass over events.jsonl ----------------------------------
Q = max(1, observed // 4)


def quarter(tick):
    return min(3, (tick - 1) // Q)


ev_census = collections.Counter()
consol_shapes = collections.Counter()      # expect empty under b-flat
full_merges = 0
hoists = 0
first_parent_tick = None
prov_census = collections.Counter()        # emitted channel provenance
prov_by_q = collections.defaultdict(collections.Counter)
emit_by_chan_q = collections.defaultdict(collections.Counter)
resolve_by_chan_q = collections.defaultdict(
    lambda: collections.defaultdict(collections.Counter))
ctx_acquired_by_q = collections.Counter()
flat_merges = 0
rungs = collections.Counter()

with open(os.path.join(RD, "events.jsonl")) as fh:
    for line in fh:
        e = json.loads(line)
        ev = e.get("ev", "?")
        ev_census[ev] += 1
        tick = e.get("tick", 0)
        q = quarter(tick) if tick else 0
        if ev == "consolidation_fired":
            consol_shapes[e.get("shape", "?")] += 1
            if e.get("shape") == "full_merge":
                full_merges += 1
        elif ev in ("hoist", "hoist_executed", "parent_created"):
            hoists += 1
            if first_parent_tick is None:
                first_parent_tick = tick
        elif ev == "merge":
            flat_merges += 1
        elif ev == "prediction_emitted":
            rungs[e.get("rung", "?")] += 1
            for ch in e.get("channels", []):
                p = ch.get("provenance", "MISSING")
                prov_census[p] += 1
                prov_by_q[q][p] += 1
                emit_by_chan_q[ch.get("type", "?")][q] += 1
        elif ev == "prediction_resolved":
            for ch in e.get("channels", []):
                resolve_by_chan_q[ch.get("type", "?")][q][
                    ch.get("status", "?")] += 1
        elif ev == "context_acquired":
            ctx_acquired_by_q[q] += 1

print("\n== event census")
for k, v in ev_census.most_common():
    print("  {:24s} {}".format(k, v))

print("\n== twin-integrity census (b-flat MUST be structure-flat)")
print("certified FULL MERGES (consolidation shape=full_merge):", full_merges)
print("consolidation_fired shape mix:", dict(consol_shapes) or "NONE (expected)")
print("hoist/parent events:", hoists,
      "| first parent tick:", first_parent_tick,
      "| timing concept_parents max:",
      max((t.get("concept_parents", 0) for t in timing), default=0),
      "| context_parents max:",
      max((t.get("context_parents", 0) for t in timing), default=0))
print("flat record-tier merges (carried machinery, lawful under b-flat):",
      flat_merges)
print("emitted-channel provenance census:", dict(prov_census))
inh = prov_census.get("inherited", 0)
tot = sum(prov_census.values())
print("inherited-provenance emission share: {}/{} = {:.6f}".format(
    inh, tot, inh / tot if tot else float("nan")))
print("rung census:", dict(rungs))

print("\n== per-quarter provenance (quarter size {} ticks)".format(Q))
for q in range(4):
    print("  Q{}: {}".format(q + 1, dict(prov_by_q[q])))

print("\n== emission coverage per channel per quarter (D-6 watch:"
      " silent channel = below-persistence under K23 coverage clause)")
chans = sorted(emit_by_chan_q)
for c in chans:
    row = [emit_by_chan_q[c].get(q, 0) for q in range(4)]
    dead = [q + 1 for q in range(4) if row[q] == 0]
    print("  {:8s} {} {}".format(
        c, row, "DEAD in Q" + str(dead) if dead else ""))

print("\n== confirm rate per channel (overall and Q4)"
      " -- FILL-32 off-ceiling check (base-world b-flat was ~0.983;"
      " hard-world probe 0.9501)")
overall_c = overall_n = 0
for c in sorted(resolve_by_chan_q):
    tot_conf = tot_all = q4_conf = q4_all = 0
    for q in range(4):
        st = resolve_by_chan_q[c][q]
        n = sum(st.values())
        conf = st.get("confirmed", 0)
        tot_all += n
        tot_conf += conf
        if q == 3:
            q4_all, q4_conf = n, conf
    overall_c += tot_conf
    overall_n += tot_all
    print("  {:8s} overall {:6d}/{:6d} = {:.4f}   Q4 {:6d}/{:6d} = {}".format(
        c, tot_conf, tot_all, tot_conf / tot_all if tot_all else float("nan"),
        q4_conf, q4_all,
        "{:.4f}".format(q4_conf / q4_all) if q4_all else "n/a"))
print("  ALL      overall {}/{} = {:.4f}".format(
    overall_c, overall_n, overall_c / overall_n if overall_n else float("nan")))

print("\n== context tier trajectory")
print("context_acquired by quarter:", [ctx_acquired_by_q.get(q, 0)
                                       for q in range(4)])
print("live_contexts per window:", [t["live_contexts"] for t in timing])

print("\n== ontology end-state")
try:
    onto = json.load(open(os.path.join(RD, "ontology.json")))
    for key in ("concepts", "contexts"):
        if key in onto and isinstance(onto[key], (list, dict)):
            print("  {}: {}".format(key, len(onto[key])))
    parents = 0
    cdict = onto.get("concepts")
    if isinstance(cdict, dict):
        for cid, c in cdict.items():
            if isinstance(c, dict) and c.get("parent_link"):
                parents += 1
        print("  concepts with parent_link:", parents)
except Exception as exc:  # noqa: BLE001 - report-only probe
    print("  ontology read issue:", exc)
print("\ndone.")
