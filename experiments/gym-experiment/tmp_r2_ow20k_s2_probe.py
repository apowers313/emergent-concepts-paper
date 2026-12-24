# Round-2 probe for the objectworld 20k seed-2 rerun (run owner agent).
# Adapted from tmp_r2_gc20k_s2_probe.py (R2-GC2-1 conventions, see
# implementation-choices.md R2-OW2-2). Adds OW mission checks:
# spinner late-gate acquisition (novelty_won joined to truth kinds) and
# mimic bifurcation attribution (bifurcation chain_id joined via
# match_committed to truth kinds). ASCII only. Read-only over run dir.

import json
import sys
from collections import defaultdict


def iter_jsonl(path):
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line:
                yield json.loads(line)


def main(run_dir):
    # truth: tick -> {token_idx: (object_id, kind)}
    truth_tok = {}
    individuals = set()
    kind_of_obj = {}
    last_tick = 0
    for row in iter_jsonl(run_dir + "/truth.jsonl"):
        t = row.get("tick", 0)
        last_tick = max(last_tick, t)
        m = {}
        for tok in row.get("tokens", []):
            m[tok["idx"]] = (tok["object_id"], tok["kind"])
            individuals.add(tok["object_id"])
            kind_of_obj[tok["object_id"]] = tok["kind"]
        truth_tok[t] = m

    counts = defaultdict(int)
    final_summary = None
    cre_first = cre_last = 0
    first_hi = min(2000, last_tick)
    last_lo = max(1, last_tick - 2000 + 1)
    rung_of = {}
    # chain -> last (tick, token_idx) binding, for bifurcation kind join
    chain_last_tok = {}
    bifurcations = []
    novelty_by_kind = defaultdict(int)
    spinner_novelty_ticks = []
    blocks = defaultdict(int)
    q = last_tick / 4.0
    conf = [0] * 4
    fail = [0] * 4
    bold_conf = bold_fail = 0
    all_conf = all_fail = 0
    rung_resolved = defaultdict(lambda: [0, 0])  # rung -> [conf, fail]

    for ev in iter_jsonl(run_dir + "/events.jsonl"):
        name = ev["ev"]
        counts[name] += 1
        t = ev.get("tick", 0)
        last_tick = max(last_tick, t)
        if name == "tick_summary":
            final_summary = ev
        elif name == "match_committed":
            chain_last_tok[ev["chain_id"]] = (t, ev["token_idx"])
        elif name == "novelty_won":
            if 1 <= t <= first_hi:
                cre_first += 1
            if last_lo <= t:
                cre_last += 1
            blocks[(t - 1) // 2000] += 1
            tok = truth_tok.get(t, {}).get(ev["token_idx"])
            kind = tok[1] if tok else "UNKNOWN"
            novelty_by_kind[kind] += 1
            if kind == "spinner":
                spinner_novelty_ticks.append(t)
            chain_last_tok[ev["chain_id"]] = (t, ev["token_idx"])
        elif name == "bifurcation":
            bind = chain_last_tok.get(ev["chain_id"])
            kind = None
            if bind is not None:
                tok = truth_tok.get(bind[0], {}).get(bind[1])
                kind = tok[1] if tok else None
            bifurcations.append({"tick": t, "chain_id": ev["chain_id"],
                                 "parent": ev["parent_concept"],
                                 "new": ev["new_concept"],
                                 "kind": kind})
        elif name == "prediction_emitted":
            rung_of[(t + 1, ev["chain_id"])] = ev["rung"]
        elif name == "prediction_resolved":
            rung = rung_of.get((t, ev["chain_id"]))
            qi = min(int((t - 1) / q), 3) if q > 0 else 0
            for ch in ev["channels"]:
                st = ch["status"]
                if st == "confirmed":
                    conf[qi] += 1
                    all_conf += 1
                    rung_resolved[rung][0] += 1
                elif st == "failed":
                    fail[qi] += 1
                    all_fail += 1
                    rung_resolved[rung][1] += 1
                else:
                    continue  # expired etc: not a resolved channel
                if rung in ("L1", "L2"):
                    if st == "confirmed":
                        bold_conf += 1
                    else:
                        bold_fail += 1

    timing = list(iter_jsonl(run_dir + "/timing.jsonl"))

    def rate(c, f):
        return (c / (c + f)) if (c + f) else None

    n_resolved = all_conf + all_fail
    out = {
        "last_observed_tick": last_tick,
        "event_counts": dict(sorted(counts.items())),
        "final_tick_summary": final_summary,
        "distinct_individuals": len(individuals),
        "true_kind_count": len(set(kind_of_obj.values())),
        "creation_first_2k": cre_first,
        "creation_last_2k": cre_last,
        "novelty_won_by_2k_block": [blocks.get(i, 0)
                                    for i in range((last_tick + 1999) // 2000)],
        "novelty_won_by_kind": dict(sorted(novelty_by_kind.items())),
        "spinner_first_novelty_tick": (spinner_novelty_ticks[0]
                                       if spinner_novelty_ticks else None),
        "spinner_novelty_count": len(spinner_novelty_ticks),
        "bifurcations_detail": bifurcations,
        "bifurcation_kinds": sorted(set(b["kind"] for b in bifurcations
                                        if b["kind"])),
        "pred_success_by_quarter": [rate(conf[i], fail[i]) for i in range(4)],
        "resolved_channels_by_quarter": [conf[i] + fail[i] for i in range(4)],
        "bold_pred_share": ((bold_conf + bold_fail) / n_resolved
                            if n_resolved else None),
        "bold_pred_success": rate(bold_conf, bold_fail),
        "resolved_by_rung": {str(r): {"confirmed": v[0], "failed": v[1],
                                      "rate": rate(v[0], v[1])}
                             for r, v in sorted(rung_resolved.items(),
                                                key=lambda kv: str(kv[0]))},
        "monitor_fired_concept": counts.get("monitor_fired", 0),
        "monitor_fired_context": counts.get("context_monitor_fired", 0),
        "rearbitrations": counts.get("rearbitration", 0),
        "bifurcations": counts.get("bifurcation", 0),
        "merges": counts.get("merge", 0),
        "ticks_per_sec_first_window": timing[0]["ticks_per_sec"] if timing else None,
        "ticks_per_sec_last_window": timing[-1]["ticks_per_sec"] if timing else None,
        "wall_seconds_sum_windows": round(sum(w["seconds"] for w in timing), 1),
    }
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main(sys.argv[1].rstrip("/"))
