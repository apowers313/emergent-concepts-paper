# Wave-2 objectworld run-owner analysis probe (wave2-objectworld-t10000-s1).
# Read-only over retained artifacts; computes the wave-watch quantities:
#   W2-1 consolidation shape census + certified full merges
#   W2-2 hierarchy formation timeline (first parent tick, parents at end,
#        formation vs teardown per quarter)
#   Qc   inherited-provenance emission share (per quarter, first tick)
#   Qd/K27 context-tier trajectory vs wave-1 ow baseline
#   W2-4 cost trend vs the wall-model prediction (a=-0.04809, b=8.330e-05,
#        expected wall 5554 s, cap 10800 s)
# ASCII only. PYTHONHASHSEED=0.
import json
import os
import sys
from collections import Counter, defaultdict

RD = sys.argv[1] if len(sys.argv) > 1 else "runs/wave2-objectworld-t10000-s1"
W1 = "runs/wave1-objectworld-t20000-s1"
A_FIT = -0.04809
B_FIT = 8.330e-05
EXPECTED_WALL = 5554.0
CAP = 10800.0


def events(run_dir):
    with open(os.path.join(run_dir, "events.jsonl")) as f:
        for ln in f:
            yield json.loads(ln)


def main():
    print("== wave2-objectworld-t10000-s1 run-owner probe ==")
    # ---- pass over events ----
    shape_census = Counter()          # (tier, shape, starved)
    cert_states = Counter()           # (tier, state)
    full_merges = []                  # (tick, tier, a, b)
    hoists = []                       # (tick, tier, parent, fired_by)
    dissolutions = []                 # (tick, tier, parent, child)
    merges = []                       # (tick, survivor, absorbed)
    prov_q = defaultdict(Counter)     # quarter -> provenance counter
    first_inherited = None
    inh_first_emission_chains = set()
    chains_first_emission = set()
    ctx_acquired = Counter()          # window(1000t) -> births
    pair_nominated = Counter()        # tier -> n
    last_tick = 0
    novelty_by_half = Counter()
    fresh_child_by_half = Counter()
    tick_summary_last = None
    spawn_viol = 0

    for d in events(RD):
        t = d.get("tick", 0)
        last_tick = max(last_tick, t)
        ev = d["ev"]
        if ev == "consolidation_fired":
            shape_census[(d["tier"], d["shape"], bool(d.get("starved")))] += 1
            if d["shape"] == "full_merge":
                full_merges.append((t, d["tier"], d["a_id"], d["b_id"]))
        elif ev == "pair_channel_certified":
            cert_states[(d["tier"], d["state"])] += 1
        elif ev == "hoist":
            hoists.append((t, d.get("tier", "?"), d.get("parent_id"),
                           d.get("fired_by", "?")))
        elif ev == "channel_hoisted":
            pass
        elif ev == "dissolution":
            dissolutions.append((t, d.get("tier", "?"), d.get("parent_id"),
                                 d.get("child_id")))
        elif ev == "merge":
            merges.append((t, d.get("survivor_id"), d.get("absorbed_id")))
        elif ev == "pair_nominated":
            pair_nominated[d.get("tier", "?")] += 1
        elif ev == "prediction_emitted":
            q = t  # quarter assigned after we know span; store raw
            provs = Counter(ch.get("provenance", "own")
                            for ch in d.get("channels", []))
            prov_q[t // 1000].update(provs)
            if provs.get("inherited"):
                if first_inherited is None:
                    first_inherited = t
                cid = d.get("chain_id")
                if cid not in chains_first_emission:
                    inh_first_emission_chains.add(cid)
            chains_first_emission.add(d.get("chain_id"))
        elif ev == "context_acquired":
            ctx_acquired[t // 1000] += 1
        elif ev == "novelty_won":
            novelty_by_half[0 if t <= 5000 else 1] += 1
        elif ev == "fresh_child_born":
            fresh_child_by_half[0 if t <= 5000 else 1] += 1
        elif ev == "tick_summary":
            tick_summary_last = d

    span = last_tick
    print("observed span: {} ticks".format(span))
    truncated = os.path.exists(os.path.join(RD, "TRUNCATION-NOTE.md"))
    print("truncated: {}".format(truncated))

    print("\n-- W2-1 consolidation census --")
    for (tier, shape, starved), n in sorted(shape_census.items()):
        print("  {:8s} {:12s} starved={:5s} {}".format(
            tier, shape, str(starved), n))
    print("  certified FULL MERGES total: {}".format(len(full_merges)))
    for fm in full_merges[:20]:
        print("    full_merge tick={} tier={} pair=({},{})".format(*fm))
    print("  pair nominations by tier: {}".format(dict(pair_nominated)))
    print("  channel certificates by (tier,state):")
    for k, v in sorted(cert_states.items()):
        print("    {} {}".format(k, v))

    print("\n-- W2-2 hierarchy formation timeline --")
    choists = [h for h in hoists if h[1] == "concept"]
    xhoists = [h for h in hoists if h[1] != "concept"]
    print("  first concept-tier hoist tick: {}".format(
        choists[0][0] if choists else None))
    print("  first context-tier hoist tick: {}".format(
        xhoists[0][0] if xhoists else None))
    print("  hoists by fired_by: {}".format(
        dict(Counter(h[3] for h in hoists))))
    qlen = max(1, span // 4)
    for lo in range(0, 4):
        a, b = lo * qlen + 1, (lo + 1) * qlen if lo < 3 else span
        hq = sum(1 for h in hoists if a <= h[0] <= b)
        dq = sum(1 for x in dissolutions if a <= x[0] <= b)
        mq = sum(1 for m in merges if a <= m[0] <= b)
        print("  Q{} [{}-{}]: hoists={} dissolutions={} merges={}".format(
            lo + 1, a, b, hq, dq, mq))
    # parents at end from timing.jsonl
    timing = [json.loads(ln) for ln in
              open(os.path.join(RD, "timing.jsonl"))]
    if timing:
        print("  concept_parents per window: {}".format(
            [w.get("concept_parents") for w in timing]))
        print("  context_parents per window: {}".format(
            [w.get("context_parents") for w in timing]))
    # ontology end-state
    onto_path = os.path.join(RD, "ontology.json")
    if os.path.exists(onto_path):
        onto = json.load(open(onto_path))
        cs = onto.get("concepts", {})
        if isinstance(cs, dict):
            cvals = list(cs.values())
        else:
            cvals = cs
        n_parent = 0
        depth_ids = 0
        for c in cvals:
            if isinstance(c, dict) and c.get("parent_link"):
                n_parent += 1
        print("  ontology end: {} concepts, {} with parent_link".format(
            len(cvals), n_parent))

    print("\n-- Qc inherited-provenance emissions --")
    print("  first inherited-provenance emission tick: {}".format(
        first_inherited))
    tot = Counter()
    for w in sorted(prov_q):
        c = prov_q[w]
        tot.update(c)
        s = sum(c.values())
        print("  window {:2d}k: own={} inherited={} fallback={} "
              "inh_share={:.3f}".format(
                  w + 1, c.get("own", 0), c.get("inherited", 0),
                  c.get("fallback", 0),
                  (c.get("inherited", 0) / s) if s else 0.0))
    s = sum(tot.values())
    print("  TOTAL: own={} inherited={} fallback={} inh_share={:.4f}".format(
        tot.get("own", 0), tot.get("inherited", 0), tot.get("fallback", 0),
        (tot.get("inherited", 0) / s) if s else 0.0))

    print("\n-- Qd context-tier trajectory --")
    print("  context_acquired per 1000t window: {}".format(
        [ctx_acquired.get(w, 0) for w in range(0, (span // 1000) + 1)]))
    print("  live_contexts per window (timing): {}".format(
        [w.get("live_contexts") for w in timing]))
    print("  live_concepts per window (timing): {}".format(
        [w.get("live_concepts") for w in timing]))
    ctx_consol = {k: v for k, v in shape_census.items() if k[0] == "context"}
    print("  context-tier consolidation shapes: {}".format(ctx_consol))
    if tick_summary_last:
        print("  last tick_summary: n_concepts={} n_contexts={}".format(
            tick_summary_last.get("n_concepts"),
            tick_summary_last.get("n_contexts")))
    # wave-1 comparison
    try:
        w1t = [json.loads(ln) for ln in
               open(os.path.join(W1, "timing.jsonl"))]
        print("  WAVE-1 ow live_contexts per window: {}".format(
            [w.get("live_contexts") for w in w1t]))
        print("  WAVE-1 ow live_concepts per window: {}".format(
            [w.get("live_concepts") for w in w1t]))
    except OSError:
        print("  (wave-1 timing unavailable)")

    print("\n-- W2-4 cost vs wall model --")
    cum = 0.0
    for w in timing:
        cum += w["seconds"]
        m = (w.get("live_concepts", 0) + w.get("live_contexts", 0) +
             w.get("relationship_nodes", 0))
        pred = A_FIT + B_FIT * m
        act = w["seconds"] / max(1, w["window_ticks"])
        print("  win_end={:6d} t/s={:6.2f} sec/tick={:.4f} M={:6d} "
              "model_sec/tick={:.4f} ratio={:5.2f}".format(
                  w["window_end_tick"], w["ticks_per_sec"], act, m, pred,
                  act / pred if pred > 0 else float("nan")))
    print("  cumulative wall: {:.0f} s (model expected {:.0f} s, "
          "cap {:.0f} s)".format(cum, EXPECTED_WALL, CAP))

    print("\n-- misc --")
    print("  novelty_won by half: {}".format(dict(novelty_by_half)))
    print("  fresh_child_born by half: {}".format(dict(fresh_child_by_half)))


if __name__ == "__main__":
    main()
