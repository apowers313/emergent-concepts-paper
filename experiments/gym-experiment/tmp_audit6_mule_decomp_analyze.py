"""Round-6 mechanism audit (item 5): analyze the instrumented-replay
component log for the mule re-encounter novelty wins.

Reads runs/r6a-mule-decomp-replay/decomp.jsonl (written by
tmp_audit6_mule_decomp_replay.py) + the HEADLINE run's events/truth
(prefix determinism is asserted separately by diffing events.jsonl).

For each of the 7 re-encounter novelty wins (ticks 12079-13876): the
winning novelty weight vs the best existing interpretation and vs the
individual's HOME concept (the concept that served it in its previous
encounter), decomposed into prior / llr / priming / count / relations /
w_id. Also, for CONTROL, the same decomposition at the first commit of
the same individual's nearest successful re-encounter (match won).
ASCII only, read-only. Usage: python3 tmp_audit6_mule_decomp_analyze.py
"""

import json
import os
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
RUNS = os.path.join(HERE, "runs")
HEAD = "r6-mule-20k-s1"
REPLAY = "r6a-mule-decomp-replay"


def load_jsonl(path):
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line:
                try:
                    yield json.loads(line)
                except json.JSONDecodeError:
                    return  # partial trailing line of a live file


def main():
    # truth join: (tick, token_idx) -> object_id
    tick_tok = {}
    for t in load_jsonl(os.path.join(RUNS, HEAD, "truth.jsonl")):
        if t["tick"] > 14100:
            break
        tick_tok[t["tick"]] = {tok["idx"]: tok["object_id"]
                               for tok in t["tokens"]}

    # events: novelty wins in window; per-object commit history
    nov = []
    commits = defaultdict(list)  # oid -> [(tick, token_idx, cid)]
    for e in load_jsonl(os.path.join(RUNS, HEAD, "events.jsonl")):
        tk = e.get("tick", 0)
        if tk > 14100:
            break
        if e["ev"] == "novelty_won":
            oid = tick_tok.get(tk, {}).get(e["token_idx"])
            if tk > 1000:
                nov.append((tk, e["token_idx"], e["new_concept_id"], oid))
        elif e["ev"] == "match_committed":
            oid = tick_tok.get(tk, {}).get(e["token_idx"])
            if oid is not None:
                commits[oid].append((tk, e["token_idx"], e["concept_id"]))

    # decomp log: (tick, call_idx) -> row
    decomp = {}
    for row in load_jsonl(os.path.join(RUNS, REPLAY, "decomp.jsonl")):
        decomp[(row["tick"], row["call_idx"])] = row

    def fmt_interp(i):
        c = i.get("comp") or {}
        parts = " ".join("%s=%+.2f" % (k, v) for k, v in sorted(c.items())
                         if isinstance(v, float))
        return ("%-7s w=%+9.3f cid=%-4s track=%-5s %s"
                % (i["kind"], i["w"], i.get("cid"), i.get("track"), parts))

    for tk, tox, ncid, oid in nov:
        print("=" * 76)
        print("novelty win tick %d token %d -> concept %d  individual %s"
              % (tk, tox, ncid, oid))
        row = decomp.get((tk, tox))
        if row is None:
            print("  !! no decomp row (tick outside window?)")
            continue
        interps = row["interps"]
        # previous home concept = last commit before this tick
        prev = [c for c in commits.get(oid, []) if c[0] < tk]
        home = prev[-1][2] if prev else None
        gap_prev = tk - prev[-1][0] if prev else None
        print("  home concept %s (last commit %s ticks before)"
              % (home, gap_prev))
        top = interps[:3]
        for i in top:
            print("   TOP  %s" % fmt_interp(i))
        for i in interps:
            if i["kind"] == "concept" and i.get("cid") == home:
                print("   HOME %s" % fmt_interp(i))
        novi = [i for i in interps if i["kind"] == "novelty"]
        if novi:
            print("   NOV  %s" % fmt_interp(novi[0]))
        # control: first commit of the nearest successful re-encounter
        # AFTER an absence >= 100 ticks, before this win
        ctrl = None
        for j in range(1, len(prev)):
            if prev[j][0] - prev[j - 1][0] >= 100:
                ctrl = prev[j]
        if ctrl is not None and (ctrl[0], ctrl[1]) in decomp:
            crow = decomp[(ctrl[0], ctrl[1])]
            print("  CONTROL re-match commit tick %d (same individual):"
                  % ctrl[0])
            for i in crow["interps"][:2]:
                print("   ctop %s" % fmt_interp(i))
            for i in crow["interps"]:
                if i["kind"] == "concept" and i.get("cid") == ctrl[2]:
                    print("   cwin %s" % fmt_interp(i))
        else:
            print("  (control re-match outside decomp window)")


if __name__ == "__main__":
    main()
