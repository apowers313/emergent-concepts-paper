# Observed-last-quarter prediction stats for the truncated headline run
# r6-objectworld-s3 (SIGTERM at tick 11580 of 20000 at the 3-hour pace cap).
# The analysis module's prediction_final_quarter is defined against the
# CONFIGURED span (ticks 15001-20000, unobserved), so this probe computes the
# same statistics over the last quarter of the OBSERVED span:
# ticks in (ceil(3*T_obs/4), T_obs] = (8685, 11580].
# Join conventions copied from src/trace.py / src/analysis.py:
#   - a prediction_resolved at tick t pairs with the same chain's
#     prediction_emitted at tick t-1 (the emission the transform was
#     selected under); rung comes from that emission (bold = L1).
#   - success excludes expired channels (IC-18): success = conf/(conf+fail).
#   - phase = truth situation label at the EMISSION tick, segment before
#     the first "-" (R6-T-2 convention).
#   - kind join: the chain's match_committed token at the emission tick ->
#     truth token kind at that tick (same join _tag_moving uses).
# ASCII only. Read-only.

import json
from collections import defaultdict

RUN = ("/home/apowers/Projects/emergent-concepts-paper/tmp/gym-experiment/"
       "runs/r6-objectworld-s3")
T_OBS = 11580
LO = (3 * T_OBS) // 4  # 8685; quarter = ticks 8686..11580

MOTION = ("pos_x", "pos_y", "speed", "heading_cos", "heading_sin")

# truth: tick -> (phase, {token_idx: kind})
phase_by_tick = {}
kind_by_tick_tok = {}
for line in open(RUN + "/truth.jsonl"):
    d = json.loads(line)
    t = d["tick"]
    if t < LO - 1:
        continue
    lab = d.get("context_label") or ""
    phase_by_tick[t] = lab.split("-")[0] if lab else "?"
    kind_by_tick_tok[t] = {tok["idx"]: tok["kind"] for tok in d["tokens"]}

# events: emissions keyed (chain, tick); commits keyed (tick, chain)->token
emit = {}          # (chain_id, tick) -> rung
commit_tok = {}    # (tick, chain_id) -> token_idx
res = []           # (tick, chain_id, [(type, status)])
for line in open(RUN + "/events.jsonl"):
    ev = json.loads(line)
    t = ev.get("tick", 0)
    if t < LO - 1:
        continue
    k = ev.get("ev")
    if k == "prediction_emitted":
        emit[(ev["chain_id"], t)] = ev["rung"]
    elif k == "match_committed":
        commit_tok[(t, ev["chain_id"])] = ev["token_idx"]
    elif k == "prediction_resolved" and t > LO:
        res.append((t, ev["chain_id"],
                    [(c["type"], c["status"]) for c in ev["channels"]]))

tot = {"confirmed": 0, "failed": 0, "expired": 0}
by_rung = defaultdict(lambda: {"confirmed": 0, "failed": 0, "expired": 0})
by_ch_phase = defaultdict(lambda: defaultdict(lambda: [0, 0]))  # [conf, n]
by_kind_phase = defaultdict(lambda: defaultdict(lambda: [0, 0]))  # motion
unjoined_rung = 0
unjoined_kind = 0
for (t, chain, channels) in res:
    rung = emit.get((chain, t - 1))
    if rung is None:
        unjoined_rung += 1
    phase = phase_by_tick.get(t - 1, "?")
    tok = commit_tok.get((t - 1, chain))
    kind = None
    if tok is not None:
        kind = kind_by_tick_tok.get(t - 1, {}).get(tok)
    for (ctype, status) in channels:
        tot[status] += 1
        if rung is not None:
            by_rung[rung][status] += 1
        if status in ("confirmed", "failed"):
            cell = by_ch_phase[ctype][phase]
            cell[1] += 1
            cell[0] += 1 if status == "confirmed" else 0
            if ctype in MOTION:
                if kind is None:
                    unjoined_kind += 1
                else:
                    kc = by_kind_phase[kind][phase]
                    kc[1] += 1
                    kc[0] += 1 if status == "confirmed" else 0

n_scored = tot["confirmed"] + tot["failed"]
print("observed span 1..%d; last quarter = ticks %d..%d" %
      (T_OBS, LO + 1, T_OBS))
print("scored=%d confirmed=%d failed=%d expired=%d success=%.4f "
      "expired_frac=%.4f" %
      (n_scored, tot["confirmed"], tot["failed"], tot["expired"],
       tot["confirmed"] / max(1, n_scored),
       tot["expired"] / max(1, sum(tot.values()))))
print("unjoined resolutions (no emission at t-1): %d" % unjoined_rung)
print("by rung (scored n, success, share of scored):")
for rung in sorted(by_rung):
    d = by_rung[rung]
    ns = d["confirmed"] + d["failed"]
    print("  %s n=%6d success=%.4f share=%.4f (expired %d)" %
          (rung, ns, d["confirmed"] / max(1, ns), ns / max(1, n_scored),
           d["expired"]))
print()
print("channel x phase (scored n, success):")
for ch in sorted(by_ch_phase):
    parts = []
    for ph in sorted(by_ch_phase[ch]):
        conf, n = by_ch_phase[ch][ph]
        parts.append("%s n=%d s=%.3f" % (ph, n, conf / max(1, n)))
    print("  %-12s %s" % (ch, " | ".join(parts)))
print()
print("kind x phase, motion channels pooled (unjoined %d):" % unjoined_kind)
for kind in sorted(by_kind_phase):
    for ph in sorted(by_kind_phase[kind]):
        conf, n = by_kind_phase[kind][ph]
        print("  kind %-10s phase %-8s n=%5d success=%.3f" %
              (kind, ph, n, conf / max(1, n)))
