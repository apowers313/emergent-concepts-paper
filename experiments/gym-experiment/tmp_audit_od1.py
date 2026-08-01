"""Audit probe: is ObjectWorld fragmentation per-INDIVIDUAL (OD-1)?

Joins match_committed events to truth tokens on (tick, token_idx) and
measures:
  - concept -> majority object_id purity (is each concept one individual?)
  - object_id -> number of distinct concepts it was matched to
  - whether object ids recur across episodes (roster resampling), i.e.
    whether the per-individual concept count must grow forever
  - novelty_won per window vs distinct new object ids per window

Usage: python3 tmp_audit_od1.py <run-dir>
"""
from __future__ import annotations

import collections
import json
import sys


def main() -> None:
    rd = sys.argv[1]
    truth_tok = {}
    obj_first_tick = {}
    obj_last_tick = {}
    with open(f"{rd}/truth.jsonl") as f:
        for line in f:
            t = json.loads(line)
            for tok in t["tokens"]:
                truth_tok[(t["tick"], tok["idx"])] = (tok["object_id"],
                                                      tok["kind"])
                oid = tok["object_id"]
                obj_first_tick.setdefault(oid, t["tick"])
                obj_last_tick[oid] = t["tick"]

    concept_objs = collections.defaultdict(collections.Counter)
    concept_kinds = collections.defaultdict(collections.Counter)
    obj_concepts = collections.defaultdict(collections.Counter)
    nov_per_window = collections.Counter()
    match_ticks = []
    with open(f"{rd}/events.jsonl") as f:
        for line in f:
            if '"match_committed"' in line:
                e = json.loads(line)
                key = (e["tick"], e["token_idx"])
                if key not in truth_tok:
                    continue
                oid, kind = truth_tok[key]
                cid = e["concept_id"]
                concept_objs[cid][oid] += 1
                concept_kinds[cid][kind] += 1
                obj_concepts[oid][cid] += 1
                match_ticks.append(e["tick"])
            elif '"novelty_won"' in line:
                e = json.loads(line)
                nov_per_window[e["tick"] // 500] += 1

    n_concepts = len(concept_objs)
    n_objs = len(obj_concepts)
    print(f"concepts with bindings: {n_concepts}; distinct objects seen: "
          f"{n_objs}")

    # concept -> individual purity
    tot = 0
    maj = 0
    single_obj_concepts = 0
    for cid, ctr in concept_objs.items():
        s = sum(ctr.values())
        m = ctr.most_common(1)[0][1]
        tot += s
        maj += m
        if len(ctr) == 1:
            single_obj_concepts += 1
    print(f"concept->object majority purity: {maj / tot:.3f}")
    print(f"concepts bound to exactly one object: {single_obj_concepts}"
          f" / {n_concepts}")

    # object -> concept spread
    spread = collections.Counter(len(ctr) for ctr in obj_concepts.values())
    print("objects by number of concepts they matched:",
          dict(sorted(spread.items())))

    # object lifetime (do individuals recur across the run?)
    lifetimes = [obj_last_tick[o] - obj_first_tick[o] for o in obj_concepts]
    lifetimes.sort()
    print(f"object lifetime ticks: median {lifetimes[len(lifetimes)//2]}, "
          f"p90 {lifetimes[int(len(lifetimes)*0.9)]}, max {lifetimes[-1]}")

    # novelty vs genuinely new objects, per 500-tick window
    obj_new_window = collections.Counter()
    for oid, ft in obj_first_tick.items():
        obj_new_window[ft // 500] += 1
    print("window(x500) novelty_won vs first-seen objects:")
    for w in sorted(set(nov_per_window) | set(obj_new_window)):
        print(f"  w{w:3d}: novelty {nov_per_window.get(w, 0):4d} "
              f"new objects {obj_new_window.get(w, 0):4d}")


if __name__ == "__main__":
    main()
