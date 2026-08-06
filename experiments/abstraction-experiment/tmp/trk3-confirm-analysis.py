# Track-3(a) confirmation: 6k GC, routes abcde (control) vs abcdef
# (treated).  Bars: verdict-to-attrition materially improves; no new
# false verdicts (K17(iii)/K18(i) budgets); retirement anatomy via the
# TRK3-LOG-1 fields (lapsed vs active traffic).
import json
import os
import sys
from collections import Counter, defaultdict

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE)
from src.kpi import (RunBundle, k17_confusion_matrix,  # noqa: E402
                     k18_false_fire, _pair_class)

RUNS = ["runs/trk3-confirm-gc-t6000-s1-rabcde",
        "runs/trk3-confirm-gc-t6000-s1-rabcdef"]


def census(run):
    print("=" * 72)
    print("RUN %s" % run)
    reasons = Counter()
    tiers = Counter()
    ret_anatomy = Counter()
    lapse_gaps = []
    noms = 0
    ch_died = []
    consols = Counter()
    with open(os.path.join(BASE, run, "events.jsonl")) as f:
        for line in f:
            head = line[:44]
            if '"pair_nominated"' in head:
                noms += 1
            elif '"consolidation_fired"' in head:
                e = json.loads(line)
                consols[e["shape"]] += 1
            elif '"challenge_died"' in head:
                e = json.loads(line)
                ch_died.append(e)
            elif '"pair_monitor_closed"' in head:
                e = json.loads(line)
                reasons[e["reason"]] += 1
                tiers[(e["tier"], e["reason"])] += 1
                if e["reason"] == "retired":
                    let = e.get("last_event_tick", 0)
                    gap = e["tick"] - let
                    lapse_gaps.append(gap)
                    one = (e["n_events_a"] == 0) != (e["n_events_b"] == 0)
                    ret_anatomy["one_sided" if one else "two_sided"] += 1
    verd = reasons["consolidated"] + reasons["challenge_dead"]
    attr = reasons["retired"] + reasons["member_dead"]
    print("  nominations %d; closures %d" % (noms, sum(reasons.values())))
    print("  closure reasons: %s" % dict(reasons.most_common()))
    print("  by tier: %s" % {k: v for k, v in sorted(tiers.items())})
    print("  consolidation fires by shape: %s" % dict(consols))
    print("  VERDICTS (consolidated+challenge_dead) %d vs ATTRITION "
          "(retired+member_dead) %d -> ratio %.4f"
          % (verd, attr, verd / float(attr) if attr else 0.0))
    if lapse_gaps:
        lapse_gaps.sort()
        n = len(lapse_gaps)
        print("  retired: %d (%s); close-minus-last-event ticks "
              "p10/p50/p90: %d / %d / %d"
              % (n, dict(ret_anatomy), lapse_gaps[n // 10],
                 lapse_gaps[n // 2], lapse_gaps[9 * n // 10]))
        active = sum(1 for g in lapse_gaps if g <= 20)
        print("  active-traffic retirements (gap <= 20 ticks): %d "
              "(%.1f%%)" % (active, 100.0 * active / n))
    return ch_died


for run in RUNS:
    ch_died = census(run)
    b = RunBundle(os.path.join(BASE, run))
    ctx = {"alpha_e": 1e-3}
    # false challenge deaths by oracle class
    cls_count = Counter()
    for e in ch_died:
        cls = _pair_class(b, b.resolve(e["a_id"]), b.resolve(e["b_id"]))
        cls_count[cls] += 1
    print("  challenge_died by ground-truth class: %s"
          % dict(cls_count.most_common()))
    r17 = k17_confusion_matrix(b, ctx)
    for c in r17["clauses"]:
        print("  K17 %-30s %-14s %s"
              % (c["clause"], c["verdict"], c["detail"][:110]))
    r18 = k18_false_fire(b, ctx)
    for c in r18["clauses"]:
        print("  K18 %-6s %-14s %s"
              % (c["clause"], c["verdict"], c["detail"][:110]))
