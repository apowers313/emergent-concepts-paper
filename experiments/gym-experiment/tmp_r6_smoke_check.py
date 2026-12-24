"""Round 6 as-written smoke checker (R6-C-5).

Per run: completion (ticks 1..800 contiguous tick_summary, no
truncation flag), zero NaN/Inf in events/ontology/truth, config.json
records the as-written mode, ZERO forbidden events (scene-edge
acquisitions, detector-birth re-arbitrations, context merges), zero
scene edges in the dumped ontology, determinism twins byte-identical.
Informational: context census (the expected honest GC re-lock).

Run: python3 tmp_r6_smoke_check.py
"""

import hashlib
import json
import os

RUNS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "runs")
PAIRS = [("r6-%s-800-s1" % s, "r6-%s-800-s1-det" % s)
         for s in ("gc", "ow", "mule", "mi")]

FORBIDDEN_EDGE_KINDS = {"scene", "scene_delta"}
FORBIDDEN_EVS = {"context_rearbitration", "context_merge"}

def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def bad_floats(path):
    n = 0
    with open(path) as f:
        for line in f:
            if "NaN" in line or "Infinity" in line or "-Infinity" in line:
                n += 1
    return n

fails = 0
for rid, det in PAIRS:
    d = os.path.join(RUNS, rid)
    dd = os.path.join(RUNS, det)
    print("== %s ==" % rid)

    cfg = json.load(open(os.path.join(d, "config.json")))
    ok = (cfg.get("config_mode") == "as-written"
          and cfg.get("learner", {}).get("mode") == "as-written")
    print("  config_mode recorded as-written:", ok)
    fails += 0 if ok else 1

    ticks = []
    forb = {}
    ctx_committed = {}
    n_ctx_final = None
    cmf = 0
    with open(os.path.join(d, "events.jsonl")) as f:
        for line in f:
            ev = json.loads(line)
            tag = ev["ev"]
            if tag == "tick_summary":
                ticks.append(ev["tick"])
                n_ctx_final = ev["n_contexts"]
            if tag in FORBIDDEN_EVS:
                forb[tag] = forb.get(tag, 0) + 1
            if (tag == "edge_acquired"
                    and ev.get("edge_kind") in FORBIDDEN_EDGE_KINDS):
                forb["scene_edge_acquired"] = (
                    forb.get("scene_edge_acquired", 0) + 1)
            if tag in ("context_matched", "context_acquired"):
                k = ev["context_id"]
                ctx_committed[k] = ctx_committed.get(k, 0) + 1
            if tag == "context_monitor_fired":
                cmf += 1
    complete = ticks == list(range(1, 801))
    print("  complete 1..800:", complete)
    fails += 0 if complete else 1

    onto = json.load(open(os.path.join(d, "ontology.json")))
    trunc = "harness_truncated_at_tick" in onto
    print("  truncated:", trunc)
    fails += 1 if trunc else 0

    nan = sum(bad_floats(os.path.join(d, p))
              for p in ("events.jsonl", "ontology.json", "truth.jsonl"))
    print("  NaN/Inf tokens:", nan)
    fails += 1 if nan else 0

    print("  forbidden events:", forb if forb else "NONE")
    fails += 1 if forb else 0

    n_scene = 0
    for k, node in (onto.get("contexts") or {}).items():
        if isinstance(node, dict):
            n_scene += len(node.get("scene_edges") or {})
            n_scene += len(node.get("scene_delta_edges") or {})
    print("  scene edges in dumped contexts:", n_scene)
    fails += 1 if n_scene else 0

    twin = (sha(os.path.join(d, "events.jsonl"))
            == sha(os.path.join(dd, "events.jsonl"))
            and sha(os.path.join(d, "ontology.json"))
            == sha(os.path.join(dd, "ontology.json")))
    print("  determinism twin byte-identical:", twin)
    fails += 0 if twin else 1

    top = sorted(ctx_committed.items(), key=lambda kv: -kv[1])[:4]
    print("  INFO: live contexts at end %s; committed-context census "
          "(top) %s; context_monitor_fired %d" % (n_ctx_final, top, cmf))

print("TOTAL FAILURES:", fails)
