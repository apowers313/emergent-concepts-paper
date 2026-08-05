# Wave-2 gridcreatures s1 as-written -- run-owner analysis (wave-watch
# W2-1..W2-4 quantities for this run). ASCII only; numpy-only; reads
# retained artifacts only (events.jsonl, timing.jsonl, truth_sidecar.jsonl,
# ontology.json). Run-owner summaries are never evidence (charter 2.4):
# every number printed here is re-derivable from the artifacts; the
# adversarial evaluator re-derives independently.
#
# Usage: PYTHONHASHSEED=0 python3 tmp/wave2-gc-s1-analysis.py <run_dir>

import json
import os
import sys
from collections import Counter, defaultdict

RUN = sys.argv[1] if len(sys.argv) > 1 else (
    "runs/wave2-gridcreatures-t16000-s1")


def iter_events(path):
    with open(path) as f:
        for line in f:
            yield json.loads(line)


def main():
    ev_path = os.path.join(RUN, "events.jsonl")

    shape_census = Counter()          # (tier, shape, starved)
    full_merges = []                  # certified full merges, any tier
    record_hoists = []                # ev=hoist (record route + monitor route)
    monitor_hoist_ticks = []
    dissolutions = []                 # (tick, tier)
    devolves = 0
    first_hoist_tick = {"concept": None, "context": None}
    context_acquired_ticks = []
    ctx_births_monitor = 0
    pred_channels_total = 0
    pred_channels_by_prov = Counter()
    inherited_by_quarter = Counter()
    total_by_quarter = Counter()
    chains_first = {}                 # chain_id -> had inherited on first emission
    cert_states = Counter()
    last_tick = 0
    fresh_children = 0
    pair_nominated = Counter()        # tier
    pair_closed = Counter()           # reason

    for d in iter_events(ev_path):
        ev = d["ev"]
        t = d.get("tick", 0)
        if t > last_tick:
            last_tick = t
        if ev == "consolidation_fired":
            key = (d.get("tier"), d.get("shape"),
                   bool(d.get("starved")))
            shape_census[key] += 1
            if d.get("shape") == "full_merge":
                full_merges.append(d)
            if d.get("shape") == "hoist":
                monitor_hoist_ticks.append((t, d.get("tier")))
        elif ev == "hoist":
            record_hoists.append((t, d.get("tier"), d.get("fired_by")))
            tier = d.get("tier")
            if first_hoist_tick.get(tier) is None:
                first_hoist_tick[tier] = t
        elif ev == "dissolution":
            dissolutions.append((t, d.get("tier")))
        elif ev == "devolve":
            devolves += 1
        elif ev == "context_acquired":
            context_acquired_ticks.append(t)
        elif ev == "context_birth_by_monitor":
            ctx_births_monitor += 1
        elif ev == "fresh_child_born":
            fresh_children += 1
        elif ev == "pair_nominated":
            pair_nominated[d.get("tier")] += 1
        elif ev == "pair_monitor_closed":
            pair_closed[d.get("reason")] += 1
        elif ev == "pair_channel_certified":
            cert_states[(d.get("tier"), d.get("state"))] += 1
        elif ev == "prediction_emitted":
            chans = d.get("channels", [])
            pred_channels_total += len(chans)
            inh = 0
            for c in chans:
                pred_channels_by_prov[c.get("provenance", "own")] += 1
                if c.get("provenance") == "inherited":
                    inh += 1
            cid = d.get("chain_id")
            if cid is not None and cid not in chains_first:
                chains_first[cid] = inh > 0
            # quarters filled in second pass once span known
            d["_inh"] = inh

    span = last_tick
    q = max(1, span // 4)

    # second pass for by-quarter provenance (cheap re-read)
    for d in iter_events(ev_path):
        if d["ev"] != "prediction_emitted":
            continue
        t = d.get("tick", 0)
        qi = min(3, (t - 1) // q)
        chans = d.get("channels", [])
        total_by_quarter[qi] += len(chans)
        inherited_by_quarter[qi] += sum(
            1 for c in chans if c.get("provenance") == "inherited")

    print("== span ==")
    print("last event tick:", span)

    print("\n== W2-1 consolidation shape census (tier, shape, starved) ==")
    for k in sorted(shape_census):
        print("  {}: {}".format(k, shape_census[k]))
    print("CERTIFIED FULL MERGES (all tiers):", len(full_merges))
    for d in full_merges[:20]:
        print("  ", json.dumps({k: d[k] for k in (
            "tick", "tier", "pair") if k in d}))
    print("pair_nominated by tier:", dict(pair_nominated))
    print("pair_monitor_closed reasons:", dict(pair_closed))
    print("channel certificates by (tier,state):")
    for k in sorted(cert_states):
        print("  {}: {}".format(k, cert_states[k]))

    print("\n== W2-2 hierarchy formation timeline ==")
    print("first hoist event tick by tier:", first_hoist_tick)
    print("total hoist events (record+monitor route):", len(record_hoists))
    hb = Counter()
    for t, tier, fb in record_hoists:
        hb[(tier, fb)] += 1
    print("hoist events by (tier, fired_by):", dict(hb))
    print("dissolutions:", len(dissolutions), "devolves:", devolves)
    print("fresh_child_born:", fresh_children)
    # formation vs teardown by quarter
    fq = Counter()
    for t, tier, fb in record_hoists:
        fq[("hoist", tier, min(3, (t - 1) // q))] += 1
    for t, tier in dissolutions:
        fq[("dissolve", tier, min(3, (t - 1) // q))] += 1
    print("hoist/dissolve by quarter:")
    for k in sorted(fq):
        print("  {}: {}".format(k, fq[k]))

    # timing series: parents, contexts, pace
    print("\n== timing series (window_end, t/s, live_concepts, "
          "live_contexts, concept_parents, context_parents, rel_nodes) ==")
    rows = []
    with open(os.path.join(RUN, "timing.jsonl")) as f:
        for line in f:
            rows.append(json.loads(line))
    for r in rows:
        print("  {:>6} {:>7} {:>6} {:>7} {:>5} {:>5} {:>8}".format(
            r["window_end_tick"], r["ticks_per_sec"], r["live_concepts"],
            r["live_contexts"], r.get("concept_parents", "?"),
            r.get("context_parents", "?"),
            r.get("relationship_nodes", "?")))
    total_secs = sum(r["seconds"] for r in rows)
    print("total wall seconds (sum of windows): {:.0f} "
          "(registered plan 7465 s, cap 10800 s)".format(total_secs))

    print("\n== W2-3 context-tier trajectory ==")
    print("context_acquired total:", len(context_acquired_ticks),
          " (+{} by monitor)".format(ctx_births_monitor))
    per2k = Counter(min((t - 1) // 2000, 9) for t in context_acquired_ticks)
    print("context_acquired per 2k-tick block:",
          [per2k.get(i, 0) for i in range(8)])
    if rows:
        print("live_contexts final:", rows[-1]["live_contexts"],
              "(wave-1 s1 baseline: 13664 at 20k)")

    print("\n== inherited-provenance emissions ==")
    print("total predicted channels:", pred_channels_total)
    for k, v in pred_channels_by_prov.most_common():
        print("  {}: {} ({:.2%})".format(
            k, v, v / max(1, pred_channels_total)))
    print("by quarter share inherited:",
          ["{:.3f}".format(inherited_by_quarter[i] /
                           max(1, total_by_quarter[i])) for i in range(4)])
    nf = sum(1 for v in chains_first.values() if v)
    print("chains with inherited channels on FIRST emission: {}/{}".format(
        nf, len(chains_first)))


if __name__ == "__main__":
    main()
