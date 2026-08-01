# Round-2 probe for the gridcreatures 20k seed-2 rerun (run owner agent).
# Computes the structured-summary fields not directly present in report.md:
# creation counts in first/last 2000 OBSERVED ticks, distinct individuals,
# bold (L1+L2) prediction share/success, per-quarter prediction success,
# monitor/bifurcation/merge counts, first/last window throughput.
# ASCII only. Read-only over the run dir.

import json
import sys
from collections import defaultdict


def load_jsonl(path):
    out = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line:
                out.append(json.loads(line))
    return out


def main(run_dir):
    events = load_jsonl(run_dir + "/events.jsonl")
    truth = load_jsonl(run_dir + "/truth.jsonl")
    timing = load_jsonl(run_dir + "/timing.jsonl")

    last_tick = 0
    for ev in events:
        t = ev.get("tick", 0)
        if t > last_tick:
            last_tick = t
    for row in truth:
        t = row.get("tick", 0)
        if t > last_tick:
            last_tick = t

    counts = defaultdict(int)
    for ev in events:
        counts[ev["ev"]] += 1

    # final tick_summary
    final_summary = None
    for ev in events:
        if ev["ev"] == "tick_summary":
            final_summary = ev

    # distinct individuals attended (truth object_ids)
    individuals = set()
    for row in truth:
        for tok in row.get("tokens", []):
            individuals.add(tok["object_id"])

    # concept creations (novelty_won) in first/last 2000 observed ticks
    first_lo, first_hi = 1, min(2000, last_tick)
    last_lo = max(1, last_tick - 2000 + 1)
    cre_first = cre_last = 0
    for ev in events:
        if ev["ev"] != "novelty_won":
            continue
        t = ev["tick"]
        if first_lo <= t <= first_hi:
            cre_first += 1
        if last_lo <= t <= last_tick:
            cre_last += 1

    # rung map: emitted at tick t resolves at tick t+1, keyed by chain_id
    rung_of = {}
    for ev in events:
        if ev["ev"] == "prediction_emitted":
            rung_of[(ev["tick"] + 1, ev["chain_id"])] = ev["rung"]

    # per-channel resolution stats
    q = last_tick / 4.0
    conf = [0] * 4
    fail = [0] * 4
    bold_conf = bold_fail = 0
    all_conf = all_fail = 0
    rung_resolved = defaultdict(int)
    for ev in events:
        if ev["ev"] != "prediction_resolved":
            continue
        rung = rung_of.get((ev["tick"], ev["chain_id"]))
        qi = min(int((ev["tick"] - 1) / q), 3) if q > 0 else 0
        for ch in ev["channels"]:
            st = ch["status"]
            if st == "confirmed":
                conf[qi] += 1
                all_conf += 1
            elif st == "failed":
                fail[qi] += 1
                all_fail += 1
            else:
                continue  # expired etc: not a resolved channel
            rung_resolved[rung] += 1
            if rung in ("L1", "L2"):
                if st == "confirmed":
                    bold_conf += 1
                else:
                    bold_fail += 1

    def rate(c, f):
        return (c / (c + f)) if (c + f) else None

    n_resolved = all_conf + all_fail
    out = {
        "last_observed_tick": last_tick,
        "event_counts": dict(sorted(counts.items())),
        "final_tick_summary": final_summary,
        "distinct_individuals": len(individuals),
        "creation_first_2k": cre_first,
        "creation_last_2k": cre_last,
        "pred_success_by_quarter": [rate(conf[i], fail[i]) for i in range(4)],
        "resolved_channels_by_quarter": [conf[i] + fail[i] for i in range(4)],
        "bold_pred_share": (bold_conf + bold_fail) / n_resolved if n_resolved else None,
        "bold_pred_success": rate(bold_conf, bold_fail),
        "resolved_by_rung": dict(sorted(rung_resolved.items(), key=lambda kv: str(kv[0]))),
        "monitor_fired_concept": counts.get("monitor_fired", 0),
        "monitor_fired_context": counts.get("context_monitor_fired", 0),
        "rearbitrations": counts.get("rearbitration", 0),
        "bifurcations": counts.get("bifurcation", 0),
        "merges": counts.get("merge", 0),
        "ticks_per_sec_first_window": timing[0]["ticks_per_sec"] if timing else None,
        "ticks_per_sec_last_window": timing[-1]["ticks_per_sec"] if timing else None,
        "wall_seconds_sum_windows": round(sum(w["seconds"] for w in timing), 1),
        "novelty_won_by_2k_block": None,
    }
    # creation trajectory in 2k blocks for the "creation rate not falling" check
    blocks = defaultdict(int)
    for ev in events:
        if ev["ev"] == "novelty_won":
            blocks[(ev["tick"] - 1) // 2000] += 1
    out["novelty_won_by_2k_block"] = [blocks.get(i, 0)
                                      for i in range((last_tick + 1999) // 2000)]
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main(sys.argv[1].rstrip("/"))
