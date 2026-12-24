"""Round-8 STRICT-arm analysis: r8-strict-mi-20k-s1 vs the round-6
same-seed MI headline run (mule-insight-s1-t20000-20260802-094516).

Purpose (D5 comparison, strict arm): report monitor supply, fires, and
whether the concept spine matches the round-6 rows. Artifact reads
only; no learner replay. ASCII only.

Usage: python3 tmp_r8_mi_strict_analysis.py
"""

import hashlib
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
R8 = os.path.join(HERE, "runs", "r8-strict-mi-20k-s1")
R6 = os.path.join(HERE, "runs", "mule-insight-s1-t20000-20260802-094516")
PROBE = os.path.join(HERE, "runs", "r8-strict-mi-20k-s1-probe")


def spine(run_dir):
    nov = []
    concepts = {}
    counts = {}
    last_tick = 0
    for line in open(os.path.join(run_dir, "events.jsonl")):
        e = json.loads(line)
        ev = e.get("ev")
        last_tick = max(last_tick, e.get("tick", 0))
        counts[ev] = counts.get(ev, 0) + 1
        if ev == "novelty_won":
            nov.append((e["tick"], e["new_concept_id"]))
        elif ev == "match_committed":
            c = e["concept_id"]
            concepts[c] = concepts.get(c, 0) + 1
    return {"novelty": nov, "commits": concepts, "counts": counts,
            "last_tick": last_tick}


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()[:16]


def live_concepts(run_dir):
    o = json.load(open(os.path.join(run_dir, "ontology.json")))
    cs = o.get("concepts", o)
    if isinstance(cs, dict):
        return sorted(cs.keys())
    return sorted(c.get("id") for c in cs)


def main():
    s8 = spine(R8)
    s6 = spine(R6)
    print("=== spine: r8-strict vs r6 same-seed ===")
    print("r8 novelty ticks:", [t for t, _ in s8["novelty"]])
    print("r6 novelty ticks:", [t for t, _ in s6["novelty"]])
    print("r8 event counts:", json.dumps(
        {k: v for k, v in sorted(s8["counts"].items())
         if k in ("novelty_won", "merge", "monitor_fired", "bifurcation",
                  "rearbitration", "split", "rollup_fired",
                  "context_acquired", "context_monitor_fired",
                  "edge_acquired", "transform_acquired")}))
    print("r6 event counts:", json.dumps(
        {k: v for k, v in sorted(s6["counts"].items())
         if k in ("novelty_won", "merge", "monitor_fired", "bifurcation",
                  "rearbitration", "split", "rollup_fired",
                  "context_acquired", "context_monitor_fired",
                  "edge_acquired", "transform_acquired")}))
    c8 = sorted(s8["commits"].values(), reverse=True)
    c6 = sorted(s6["commits"].values(), reverse=True)
    print("r8 per-concept commit multiset:", c8)
    print("r6 per-concept commit multiset:", c6)
    try:
        l8 = live_concepts(R8)
        l6 = live_concepts(R6)
        print("live concepts r8: %d, r6: %d" % (len(l8), len(l6)))
    except Exception as ex:
        print("ontology read issue:", ex)
    print("events.jsonl sha16 r8=%s r6=%s (identity NOT expected: "
          "post-BUG-14 build feeds behavior events)" % (
              sha(os.path.join(R8, "events.jsonl")),
              sha(os.path.join(R6, "events.jsonl"))))
    print()
    print("=== probe twin integrity ===")
    for fn in ("events.jsonl", "ontology.json", "truth.jsonl"):
        a = os.path.join(R8, fn)
        b = os.path.join(PROBE, fn)
        if os.path.exists(a) and os.path.exists(b):
            ha, hb = sha(a), sha(b)
            print("%s: headline %s probe %s %s" % (
                fn, ha, hb, "IDENTICAL" if ha == hb else "MISMATCH"))
        else:
            print("%s: missing (headline %s probe %s)" % (
                fn, os.path.exists(a), os.path.exists(b)))
    print()
    print("=== monitor supply (probe wealth.jsonl) ===")
    wpath = os.path.join(PROBE, "wealth.jsonl")
    if os.path.exists(wpath):
        rows = [json.loads(l) for l in open(wpath)]
        kinds = {}
        per_chain = {}
        first_t = {}
        last_t = {}
        maxW = {}
        for r in rows:
            k = r["key"][0].split("#")[0]
            kinds[k] = kinds.get(k, 0) + 1
            c = r["chain"]
            per_chain[c] = max(per_chain.get(c, 0), r["n_events"])
            first_t.setdefault(c, r["tick"])
            last_t[c] = r["tick"]
            maxW[c] = max(maxW.get(c, -1e9), r["W"])
        hist = {}
        for c, n in per_chain.items():
            hist[n] = hist.get(n, 0) + 1
        print("event-key kind census:", json.dumps(kinds, sort_keys=True))
        print("monitors seen:", len(per_chain))
        print("n_events histogram:",
              json.dumps({str(k): v for k, v in sorted(hist.items())}))
        print("monitors with events on >1 tick:",
              sum(1 for c in per_chain if last_t[c] > first_t[c]))
        boundary = 6.908  # log(1/alpha_s0), alpha_s0=1e-3
        over = [c for c in maxW if maxW[c] >= boundary]
        print("chains whose max logged W >= 6.908:", len(over),
              "max W overall: %.3f" % max(maxW.values()))
        chain_len = {}
        for line in open(os.path.join(PROBE, "events.jsonl")):
            e = json.loads(line)
            if e.get("ev") == "match_committed":
                chain_len[e["chain_id"]] = chain_len.get(
                    e["chain_id"], 0) + 1
        buckets = [(1, 9), (10, 49), (50, 199), (200, 999),
                   (1000, 10**9)]
        print("chain-length bucket -> mean/max monitor n_events:")
        for lo, hi in buckets:
            sel = [per_chain[c] for c in per_chain
                   if lo <= chain_len.get(c, 0) <= hi]
            if sel:
                print("  len %d-%s: n=%d mean=%.2f max=%d" % (
                    lo, str(hi) if hi < 10**9 else "+", len(sel),
                    sum(sel) / len(sel), max(sel)))
            else:
                print("  len %d-%s: n=0" % (
                    lo, str(hi) if hi < 10**9 else "+"))
    else:
        print("probe wealth.jsonl missing")


if __name__ == "__main__":
    main()
