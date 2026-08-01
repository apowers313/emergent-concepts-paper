"""Round-4 VERIFIER probe. ASCII only.

Per run: temporal phantom-context census (a context_matched id must
have been minted by a context_acquired event at or before the commit
tick AND not yet absorbed by a context_merge at that tick -- stronger
than the dump-set check, which is also run), BUG-12 stale
member-ladder-key census, NaN/Inf scan over ontology.json and
metrics.jsonl, tier counts, merges by route, context trajectory, and
windowed context ARI. Determinism: sha256 byte-compare of twin runs'
events.jsonl.

Usage: python3 tmp_r4_verifier_probe.py <run> [<run> ...]
       python3 tmp_r4_verifier_probe.py --det <runA> <runB>
"""

import hashlib
import json
import math
import sys

RUNS = "/home/apowers/Projects/emergent-concepts-paper/tmp/gym-experiment/runs"


def load_jsonl(run, name):
    out = []
    with open("%s/%s/%s" % (RUNS, run, name)) as f:
        for line in f:
            line = line.strip()
            if line:
                out.append(json.loads(line))
    return out


def load_dump(run):
    with open("%s/%s/ontology.json" % (RUNS, run)) as f:
        return json.load(f)


def nan_scan(obj, path=""):
    hits = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            hits += nan_scan(v, path + "/" + str(k))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            hits += nan_scan(v, path + "[%d]" % i)
    elif isinstance(obj, float) and (math.isnan(obj) or math.isinf(obj)):
        hits.append(path)
    return hits


def alias_map(dump, tier):
    out = {}
    for sid, node in dump.get(tier, {}).items():
        if node.get("alias_of") is not None:
            out[int(sid)] = node["alias_of"]
    return out


def resolve(aliases, i):
    seen = set()
    while i in aliases and i not in seen:
        seen.add(i)
        i = aliases[i]
    return i


def probe(run):
    print("=" * 64)
    print("RUN", run)
    evs = load_jsonl(run, "events.jsonl")
    dump = load_dump(run)

    # --- temporal phantom census ---
    minted = set()
    absorbed = set()
    commits = 0
    phantom_never = []   # id never minted as a context
    phantom_dead = []    # id already absorbed by a context merge
    cmerges = {}
    for e in evs:
        ev = e["ev"]
        if ev == "context_acquired":
            minted.add(e["context_id"])
        elif ev == "context_merge":
            absorbed.add(e["absorbed_id"])
            cmerges[e.get("route")] = cmerges.get(e.get("route"), 0) + 1
        elif ev == "context_matched":
            commits += 1
            cid = e["context_id"]
            if cid not in minted:
                phantom_never.append(e)
            elif cid in absorbed:
                phantom_dead.append(e)
    ctx_ids = {int(k) for k in dump.get("contexts", {})}
    dump_missing = [e for e in evs if e["ev"] == "context_matched"
                    and e["context_id"] not in ctx_ids]
    print("context_matched commits: %d" % commits)
    print("PHANTOM (never minted): %d  %s"
          % (len(phantom_never), "PASS" if not phantom_never else "FAIL"))
    print("DEAD-ID commits (post-absorption): %d  %s"
          % (len(phantom_dead), "PASS" if not phantom_dead else "FAIL"))
    print("commits missing from dump node set: %d  %s"
          % (len(dump_missing), "PASS" if not dump_missing else "FAIL"))
    for lst in (phantom_never[:2], phantom_dead[:2]):
        for e in lst:
            print("  sample:", e)

    # --- counts ---
    n_ctx_acq = len(minted)
    merges = sum(1 for e in evs if e["ev"] == "merge")
    live_ctx = sum(1 for v in dump.get("contexts", {}).values()
                   if v.get("alias_of") is None)
    live_con = sum(1 for v in dump.get("concepts", {}).values()
                   if v.get("alias_of") is None)
    nov = sum(1 for e in evs if e["ev"] == "novelty_won")
    print("concepts live: %d, novelty wins: %d, concept merges: %d"
          % (live_con, nov, merges))
    print("contexts acquired: %d, context merges: %d %s, live at dump: %d"
          % (n_ctx_acq, sum(cmerges.values()), cmerges, live_ctx))
    fires_c = sum(1 for e in evs if e["ev"] == "monitor_fired")
    fires_k = sum(1 for e in evs if e["ev"] == "context_monitor_fired")
    print("monitor fires: concept %d, context %d" % (fires_c, fires_k))

    # --- context trajectory every 1k ticks ---
    traj = []
    for e in evs:
        if e["ev"] == "tick_summary" and e["tick"] % 1000 == 0:
            traj.append((e["tick"], e.get("n_contexts")))
    if traj:
        print("n_contexts trajectory:", traj)

    # --- BUG-12 stale ladder keys ---
    con_alias = alias_map(dump, "concepts")
    stale = 0
    total_keys = 0
    for kid, node in dump.get("contexts", {}).items():
        if node.get("alias_of") is not None:
            continue
        for cid in node.get("member_ladders", {}):
            total_keys += 1
            if resolve(con_alias, int(cid)) != int(cid):
                stale += 1
    print("stale member-ladder keys: %d / %d  %s"
          % (stale, total_keys, "PASS" if stale == 0 else "FAIL"))

    # --- NaN scan: dump + metrics ---
    hits = nan_scan(dump)
    try:
        mrows = load_jsonl(run, "metrics.jsonl")
        hits_m = nan_scan(mrows)
    except FileNotFoundError:
        mrows = []
        hits_m = ["<no metrics.jsonl>"]
    print("NaN/Inf: dump %d, metrics %d  %s"
          % (len(hits), len(hits_m),
             "PASS" if not hits and not hits_m else "FAIL"))
    if hits:
        print("  dump sample:", hits[:3])

    # --- windowed context ARI (metrics.jsonl) ---
    aris = []
    for row in mrows:
        if row.get("scope") == "window":
            cm = row.get("context_matching") or {}
            if "ari" in cm:
                aris.append((row.get("window"), round(cm["ari"], 3)))
    if aris:
        print("windowed context ARI:", aris)
    return {"phantom": len(phantom_never) + len(phantom_dead),
            "stale": stale, "nan": len(hits) + len(hits_m)}


if __name__ == "__main__":
    args = sys.argv[1:]
    if args and args[0] == "--det":
        a, b = args[1], args[2]
        ha = hashlib.sha256(open("%s/%s/events.jsonl" % (RUNS, a),
                                 "rb").read()).hexdigest()
        hb = hashlib.sha256(open("%s/%s/events.jsonl" % (RUNS, b),
                                 "rb").read()).hexdigest()
        print("determinism %s vs %s: %s  (%s)"
              % (a, b, "PASS" if ha == hb else "FAIL", ha[:16]))
        sys.exit(0 if ha == hb else 1)
    bad = 0
    for run in args:
        r = probe(run)
        bad += r["phantom"] + r["stale"] + r["nan"]
    print("=" * 64)
    print("OVERALL: %s" % ("PASS" if bad == 0 else "FAIL"))
    sys.exit(0 if bad == 0 else 1)
