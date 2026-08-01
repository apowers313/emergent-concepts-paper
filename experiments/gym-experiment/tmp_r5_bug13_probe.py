"""Round-5 BUG-13 probe: concept-tier re-arbitration verdict mix and
incumbent scoring, new runs vs round-4 baseline runs (whose incumbents
and rivals scored STRUCTURELESS, R4-F2-4). Also context-tier summary
for the R4-V-4 GC re-lock validation. Usage:
    python3 tmp_r5_bug13_probe.py <run_dir> [<run_dir> ...]
ASCII only."""

import json
import sys


def load(path):
    out = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line:
                out.append(json.loads(line))
    return out


def probe(run_dir):
    evs = load(run_dir + "/events.jsonl")
    re_c = [e for e in evs if e["ev"] == "rearbitration"]
    verdicts = {}
    inc_beats_shadow = 0
    s_inc = []
    for e in re_c:
        verdicts[e["verdict"]] = verdicts.get(e["verdict"], 0) + 1
        s_inc.append(e["s_incumbent"])
        if e["s_incumbent"] > e["s_shadow"]:
            inc_beats_shadow += 1
    n = len(re_c)
    print("== %s" % run_dir)
    print("  concept re-arbitrations: %d  verdicts: %s" % (n, dict(
        sorted(verdicts.items()))))
    if n:
        bif = verdicts.get("bifurcate", 0)
        print("  bifurcate share: %.3f  incumbent>shadow: %d/%d (%.3f)"
              % (bif / n, inc_beats_shadow, n, inc_beats_shadow / n))
        print("  mean s_incumbent: %.2f  min/max: %.2f / %.2f"
              % (sum(s_inc) / n, min(s_inc), max(s_inc)))
    # context tier summary (task 2 validation)
    born = sum(1 for e in evs if e["ev"] == "context_acquired")
    merged = sum(1 for e in evs if e["ev"] == "context_merge")
    routes = {}
    for e in evs:
        if e["ev"] == "context_merge":
            routes[e.get("route", "?")] = routes.get(e.get("route", "?"),
                                                     0) + 1
    summ = [e for e in evs if e["ev"] == "tick_summary"]
    live = summ[-1].get("n_contexts") if summ else None
    trajectory = []
    for t in (1000, 2000, 3000):
        pre = [e for e in summ if e["tick"] <= t]
        trajectory.append(pre[-1].get("n_contexts") if pre else None)
    print("  contexts: born %d, merged %d (%s), live %s, "
          "traj@1k/2k/3k %s" % (born, merged, dict(sorted(
              routes.items())), live, trajectory))
    # day/night split check (GC): committed context per truth label
    try:
        truth = load(run_dir + "/truth.jsonl")
    except FileNotFoundError:
        truth = []
    labels = {line["tick"]: line.get("context_label") for line in truth}
    cm = {}
    for e in evs:
        if e["ev"] == "context_matched":
            cm[e["tick"]] = e["context_id"]
    # resolve context aliases
    parent = {e["absorbed_id"]: e["survivor_id"] for e in evs
              if e["ev"] == "context_merge"}

    def res(k):
        seen = set()
        while k in parent and k not in seen:
            seen.add(k)
            k = parent[k]
        return k

    by_label = {}
    for t, kid in cm.items():
        lab = labels.get(t)
        if lab is None:
            continue
        by_label.setdefault(lab, {})
        r = res(kid)
        by_label[lab][r] = by_label[lab].get(r, 0) + 1
    for lab in sorted(by_label):
        top = sorted(by_label[lab].items(), key=lambda kv: -kv[1])[:3]
        tot = sum(by_label[lab].values())
        print("  label %-16s n=%5d top ctx: %s" % (
            lab, tot, ["%s:%d" % kv for kv in top]))


if __name__ == "__main__":
    for rd in sys.argv[1:]:
        probe(rd)
