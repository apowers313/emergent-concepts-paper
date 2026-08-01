# Probe for run ow-50k-s4-r2 (round 2, objectworld 50k seed 4, truncated).
# Computes structured-summary fields not in report.md:
#   creation_first_2k / creation_last_2k (novelty_won concept events in
#     first / last 2000 OBSERVED ticks),
#   prediction success in first / last quarter of the OBSERVED span,
#   bold prediction share and success (L1+L2 rungs, scored channels only,
#     expired excluded per IC-18),
#   distinct individuals attended (truth.jsonl object_ids),
#   ground-truth kind of each bifurcated chain (mimic check),
#   spinner presence check (late gate = ceil(0.6*50000) = 30000 > 19728).
import json
import os
from collections import defaultdict, deque

RUN = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "runs", "ow-50k-s4-r2")
LAST_TICK = 19728
FIRST2K_END = 2000
LAST2K_START = LAST_TICK - 2000 + 1          # 17729
Q1_END = LAST_TICK // 4                       # 4932
Q4_START = LAST_TICK - LAST_TICK // 4 + 1     # 14797

nov_first2k = 0
nov_last2k = 0
nov_total = 0
rung_q = defaultdict(deque)      # chain_id -> deque of rungs (emitted order)
scored = defaultdict(int)        # rung -> scored channel count
confirmed = defaultdict(int)     # rung -> confirmed channel count
q1_scored = q1_conf = q4_scored = q4_conf = 0
tot_scored = tot_conf = tot_expired = 0
bifs = []                        # (tick, chain_id)
match_tok = {}                   # (tick, chain_id) -> token_idx
unmatched_resolved = 0

with open(os.path.join(RUN, "events.jsonl")) as f:
    for line in f:
        ev = json.loads(line)
        t = ev.get("tick", 0)
        kind = ev["ev"]
        if kind == "novelty_won":
            nov_total += 1
            if t <= FIRST2K_END:
                nov_first2k += 1
            if t >= LAST2K_START:
                nov_last2k += 1
        elif kind == "prediction_emitted":
            rung_q[ev["chain_id"]].append(ev["rung"])
        elif kind == "prediction_resolved":
            q = rung_q.get(ev["chain_id"])
            if q:
                rung = q.popleft()
            else:
                rung = "UNKNOWN"
                unmatched_resolved += 1
            for ch in ev["channels"]:
                st = ch["status"]
                if st == "expired":
                    tot_expired += 1
                    continue
                ok = 1 if st == "confirmed" else 0
                tot_scored += 1
                tot_conf += ok
                scored[rung] += 1
                confirmed[rung] += ok
                if t <= Q1_END:
                    q1_scored += 1
                    q1_conf += ok
                if t >= Q4_START:
                    q4_scored += 1
                    q4_conf += ok
        elif kind == "match_committed":
            match_tok[(t, ev["chain_id"])] = ev.get("token_idx")
        elif kind == "bifurcation":
            bifs.append((t, ev["chain_id"]))

bif_ticks = set(t for t, _ in bifs)
ids = set()
kinds_seen = set()
bif_truth = {}                   # tick -> {idx: (object_id, kind)}
with open(os.path.join(RUN, "truth.jsonl")) as f:
    for line in f:
        rec = json.loads(line)
        toks = rec["tokens"]
        for tk in toks:
            ids.add(tk["object_id"])
            kinds_seen.add(tk["kind"])
        if rec["tick"] in bif_ticks:
            bif_truth[rec["tick"]] = {
                tk["idx"]: (tk["object_id"], tk["kind"]) for tk in toks}

print("novelty_won total:", nov_total)
print("creation_first_2k (ticks 1-%d):" % FIRST2K_END, nov_first2k)
print("creation_last_2k (ticks %d-%d):" % (LAST2K_START, LAST_TICK),
      nov_last2k)
print("distinct_individuals:", len(ids))
print("kinds seen:", sorted(kinds_seen))
print("spinner present:", "spinner" in kinds_seen)
print("scored channels:", tot_scored, "confirmed:", tot_conf,
      "cum success: %.4f" % (tot_conf / tot_scored))
print("expired channels:", tot_expired,
      "expired fraction: %.4f" % (tot_expired / (tot_expired + tot_scored)))
print("unmatched resolved events:", unmatched_resolved)
for r in sorted(scored):
    print("rung %s: scored %d success %.4f"
          % (r, scored[r], confirmed[r] / scored[r]))
bold_s = scored.get("L1", 0) + scored.get("L2", 0)
bold_c = confirmed.get("L1", 0) + confirmed.get("L2", 0)
print("bold_pred_share (L1+L2 / all scored): %.4f" % (bold_s / tot_scored))
print("bold_pred_success (L1+L2): %.4f" % (bold_c / bold_s))
print("pred_success first quarter (resolved tick <= %d): %.4f (n=%d)"
      % (Q1_END, q1_conf / q1_scored, q1_scored))
print("pred_success last quarter (resolved tick >= %d): %.4f (n=%d)"
      % (Q4_START, q4_conf / q4_scored, q4_scored))
print("bifurcations:")
for t, cid in bifs:
    idx = match_tok.get((t, cid))
    info = bif_truth.get(t, {}).get(idx) if idx is not None else None
    print("  tick %d chain %d token_idx %s truth %s" % (t, cid, idx, info))
