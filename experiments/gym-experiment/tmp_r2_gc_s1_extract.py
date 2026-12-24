# Extract structured-summary fields for run r2-gc-20k-s1 (round 2).
# Reads events.jsonl, truth.jsonl, timing.jsonl. ASCII only. Disposable.
import json
import sys
from collections import defaultdict

RUN = sys.argv[1] if len(sys.argv) > 1 else \
    "/home/apowers/Projects/emergent-concepts-paper/tmp/gym-experiment/runs/r2-gc-20k-s1"


def iter_jsonl(path):
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line:
                yield json.loads(line)


# ---- events ----
last_tick = 0
counts = defaultdict(int)
novelty_ticks = []           # ticks of concept novelty_won events
chain_rung = {}              # chain_id -> rung at emission
resolved = []                # (rung, status) per channel
for ev in iter_jsonl(RUN + "/events.jsonl"):
    t = ev.get("tick", 0)
    if t > last_tick:
        last_tick = t
    counts[ev["ev"]] += 1
    if ev["ev"] == "novelty_won":
        novelty_ticks.append(t)
    elif ev["ev"] == "prediction_emitted":
        chain_rung[ev["chain_id"]] = ev.get("rung")
    elif ev["ev"] == "prediction_resolved":
        rung = chain_rung.get(ev["chain_id"])
        for ch in ev.get("channels", []):
            resolved.append((rung, ch["status"]))

first2k = sum(1 for t in novelty_ticks if t <= 2000)
last2k = sum(1 for t in novelty_ticks if t > last_tick - 2000)

# bold predictions: rungs L1+L2, over RESOLVED channels
# "resolved channel" = status confirmed or failed (expired excluded per IC-18)
scored = [(r, s) for (r, s) in resolved if s in ("confirmed", "failed")]
bold = [(r, s) for (r, s) in scored if r in ("L1", "L2")]
bold_share = len(bold) / len(scored) if scored else None
bold_succ = (sum(1 for _, s in bold if s == "confirmed") / len(bold)) if bold else None
rung_hist = defaultdict(lambda: [0, 0])
for r, s in scored:
    rung_hist[r][0] += 1
    if s == "confirmed":
        rung_hist[r][1] += 1

# ---- truth: distinct individuals attended ----
indiv = set()
for row in iter_jsonl(RUN + "/truth.jsonl"):
    for tok in row.get("tokens", []):
        indiv.add(tok["object_id"])

# ---- timing ----
timing = list(iter_jsonl(RUN + "/timing.jsonl"))

out = {
    "last_observed_tick": last_tick,
    "event_counts": dict(sorted(counts.items())),
    "novelty_won_total": len(novelty_ticks),
    "creation_first_2k": first2k,
    "creation_last_2k": last2k,
    "novelty_ticks_last_2k": [t for t in novelty_ticks if t > last_tick - 2000],
    "scored_channels": len(scored),
    "bold_pred_share": bold_share,
    "bold_pred_success": bold_succ,
    "per_rung_scored_confirmed": {k: v for k, v in sorted(rung_hist.items())},
    "distinct_individuals": len(indiv),
    "ticks_per_sec_first_window": timing[0]["ticks_per_sec"] if timing else None,
    "ticks_per_sec_last_window": timing[-1]["ticks_per_sec"] if timing else None,
    "n_timing_windows": len(timing),
}
print(json.dumps(out, indent=1))
