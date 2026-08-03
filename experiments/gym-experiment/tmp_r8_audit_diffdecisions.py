# Round-8 audit: are two runs decision-identical? Compare the ordered
# stream of structural decision events (ignoring pure-bookkeeping fields).
# ASCII only. Artifact reads only.
import json, sys, hashlib

DECISION_EVS = {"novelty_won", "merge", "monitor_fired", "bifurcation",
                "rearbitration", "rollup_fired", "split", "context_acquired",
                "context_merge", "context_monitor_fired",
                "context_rearbitration", "edge_acquired", "transform_acquired"}

def stream(path, evs):
    out = []
    with open(path) as f:
        for line in f:
            e = json.loads(line)
            k = e.get("ev")
            if k in evs:
                out.append((k, e.get("tick"),
                            e.get("new_concept_id") or e.get("concept_id")
                            or e.get("child_id") or e.get("context_id"),
                            e.get("verdict")))
    return out

def main(a, b):
    for evs, label in [({"novelty_won", "merge", "bifurcation", "split"}, "concept-structure"),
                       ({"monitor_fired", "rearbitration", "rollup_fired"}, "monitor"),
                       ({"context_acquired", "context_merge", "context_monitor_fired"}, "context"),
                       (DECISION_EVS, "all-decisions")]:
        sa = stream(a, evs); sb = stream(b, evs)
        same = sa == sb
        print(label, "counts", len(sa), len(sb), "IDENTICAL" if same else "DIFFER")
        if not same:
            n = min(len(sa), len(sb))
            for i in range(n):
                if sa[i] != sb[i]:
                    print("  first divergence idx", i, "A:", sa[i], "B:", sb[i])
                    break
            else:
                print("  prefix identical; length differs")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
