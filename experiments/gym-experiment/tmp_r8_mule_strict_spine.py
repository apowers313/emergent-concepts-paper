"""Round-8 strict-arm mule spine comparison (D5 / R7-G-1).

Compares the round-8 STRICT-dedup mule 20k run against the round-6
same-seed headline run (r6-mule-20k-s1, pre-BUG-14 build) and the
round-7 per-bucket run (r7-mule-20k-s1) on the CONCEPT SPINE:
  - novelty_won tick lists (acquisition history);
  - live concept census at dump (alias-resolved), commits per concept
    from match_committed;
  - per-1k monitor_fired / rearbitration / bifurcation / merge;
  - merge timelines (survivor, absorbed, lambda);
  - event census side by side.
Read-only over runs/<id>/. Usage:
  python3 tmp_r8_mule_strict_spine.py <run-a> <run-b> [...]
ASCII only.
"""

import json
import os
import sys
from collections import Counter

RUNS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "runs")


def load_events(run):
    out = []
    with open(os.path.join(RUNS, run, "events.jsonl")) as f:
        for line in f:
            line = line.strip()
            if line:
                out.append(json.loads(line))
    return out


def alias_resolve(con, cid):
    seen = set()
    k = str(cid)
    while k in con and con[k].get("alias_of") is not None and k not in seen:
        seen.add(k)
        k = str(con[k]["alias_of"])
    return int(k)


def spine(run):
    evs = load_events(run)
    dump = json.load(open(os.path.join(RUNS, run, "ontology.json")))
    con = dump["concepts"]
    live = sorted(int(k) for k, v in con.items()
                  if v.get("alias_of") is None)
    commits = Counter()
    for e in evs:
        if e["ev"] == "match_committed":
            commits[alias_resolve(con, e["concept_id"])] += 1
    return {
        "run": run,
        "census": Counter(e["ev"] for e in evs),
        "novelty_ticks": [e["tick"] for e in evs
                          if e["ev"] == "novelty_won"],
        "live": live,
        "commits": commits,
        "fires": [(e["tick"], e["chain_id"], e["concept_id"])
                  for e in evs if e["ev"] == "monitor_fired"],
        "verdicts": Counter(e["verdict"] for e in evs
                            if e["ev"] == "rearbitration"),
        "merges": [(e["tick"], e["survivor_id"], e["absorbed_id"],
                    round(e["lambda"], 2)) for e in evs
                   if e["ev"] == "merge"],
        "bifs": [(e["tick"], e.get("parent_concept"), e.get("new_concept"))
                 for e in evs if e["ev"] == "bifurcation"],
        "last_tick": max(e["tick"] for e in evs),
    }


def perk(ticks, last):
    h = Counter(t // 1000 for t in ticks)
    return " ".join(str(h.get(w, 0)) for w in range(last // 1000 + 1))


def main(runs):
    sp = [spine(r) for r in runs]
    keys = sorted(set(k for s in sp for k in s["census"]))
    print("== event census ==")
    print("%-26s" % "event" + "".join("%14s" % s["run"][:14] for s in sp))
    for k in keys:
        print("%-26s" % k + "".join("%14d" % s["census"].get(k, 0)
                                    for s in sp))
    for s in sp:
        print()
        print("== %s ==" % s["run"])
        print("novelty ticks (%d): %s" % (len(s["novelty_ticks"]),
                                          s["novelty_ticks"]))
        print("live concepts (%d): %s" % (len(s["live"]), s["live"]))
        print("commits/concept (alias-resolved): %s"
              % sorted(s["commits"].items(), key=lambda x: -x[1]))
        print("per-1k monitor_fired: %s"
              % perk([t for t, _, _ in s["fires"]], s["last_tick"]))
        print("rearb verdicts: %s" % dict(s["verdicts"]))
        print("bifurcations (%d): %s" % (len(s["bifs"]), s["bifs"]))
        print("merges (%d): %s" % (len(s["merges"]), s["merges"]))


if __name__ == "__main__":
    main(sys.argv[1:] if len(sys.argv) > 1 else
         ["r6-mule-20k-s1", "r8-mule-20k-s1-strict"])
