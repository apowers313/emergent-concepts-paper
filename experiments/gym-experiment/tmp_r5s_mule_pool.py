"""r5s mule pooling investigation: per-concept object composition,
novelty-win timing, and merge activity, for r5s and v4 mule runs.
Usage: python3 tmp_r5s_mule_pool.py <run> [<run> ...]   ASCII only."""

import json
import os
import sys
from collections import Counter, defaultdict

RUNS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "runs")


def load_jsonl(run, name):
    out = []
    with open(os.path.join(RUNS, run, name)) as f:
        for line in f:
            line = line.strip()
            if line:
                out.append(json.loads(line))
    return out


def alias_resolve(dump, cid):
    seen = set()
    k = str(cid)
    con = dump["concepts"]
    while k in con and con[k].get("alias_of") is not None and k not in seen:
        seen.add(k)
        k = str(con[k]["alias_of"])
    return int(k)


def main(run):
    print("=" * 66)
    print("RUN", run)
    evs = load_jsonl(run, "events.jsonl")
    truth = {t["tick"]: t for t in load_jsonl(run, "truth.jsonl")}
    dump = json.load(open(os.path.join(RUNS, run, "ontology.json")))
    con_obj = defaultdict(Counter)
    obj_con = defaultdict(Counter)
    for e in evs:
        if e["ev"] != "match_committed":
            continue
        t = truth.get(e["tick"])
        if t is None:
            continue
        toks = {tok["idx"]: tok for tok in t["tokens"]}
        tok = toks.get(e["token_idx"])
        if tok is None:
            continue
        cid = alias_resolve(dump, e["concept_id"])
        con_obj[cid][tok["object_id"]] += 1
        obj_con[tok["object_id"]][cid] += 1
    print("-- concepts (resolved) -> objects committed --")
    for cid in sorted(con_obj):
        total = sum(con_obj[cid].values())
        kinds = Counter(o.split("#")[0] for o in con_obj[cid])
        print("  concept %-3d n=%-5d kinds=%s objs=%s"
              % (cid, total, dict(kinds),
                 con_obj[cid].most_common(4)))
    print("-- glider objects -> concepts --")
    for oid in sorted(obj_con):
        if oid.startswith("glider"):
            print("  %-14s -> %s" % (oid, obj_con[oid].most_common(3)))
    nov = [(e["tick"], e.get("concept_id")) for e in evs
           if e["ev"] == "novelty_won"]
    print("novelty wins (%d): %s" % (len(nov), nov[:20]))
    merges = [(e["tick"], e.get("winner_id"), e.get("absorbed_id"),
               e.get("route")) for e in evs if e["ev"] == "merge"]
    print("concept merges (%d): %s" % (len(merges), merges[:20]))
    live = sorted(int(k) for k, v in dump["concepts"].items()
                  if v.get("alias_of") is None)
    print("live concepts at dump: %s" % live)


if __name__ == "__main__":
    for r in sys.argv[1:]:
        main(r)
