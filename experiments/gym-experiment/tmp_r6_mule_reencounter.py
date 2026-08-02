"""Round 6 headline mule probe: re-encounter-recall failure documentation.

For the as-written headline run (r6-mule-20k-s1): derive per-individual
attention encounters from truth.jsonl (contiguous attended spans), join
learner match_committed / novelty_won events through token idx, and report:
  - novelty wins per encounter and specifically per RE-encounter
    (encounter index >= 2 for an individual), with tick evidence;
  - duplicate concepts per individual (distinct resolved concepts that
    ever committed on the individual; live duplicates at dump);
  - concept purity at dump (which objects each live concept served).
Read-only; ASCII only. Usage: python3 tmp_r6_mule_reencounter.py <run-id>
"""

import json
import os
import sys
from collections import Counter, defaultdict

RUNS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "runs")


def load_jsonl(run, name):
    out = []
    with open(os.path.join(RUNS, run, name)) as f:
        for line in f:
            line = line.strip()
            if line:
                out.append(json.loads(line))
    return out


def alias_resolve(dump, cid):
    seen = set()
    k = str(cid)
    con = dump["concepts"]
    while k in con and con[k].get("alias_of") is not None and k not in seen:
        seen.add(k)
        k = str(con[k]["alias_of"])
    return int(k)


def main(run):
    print("=" * 70)
    print("RUN", run)
    truth = load_jsonl(run, "truth.jsonl")
    evs = load_jsonl(run, "events.jsonl")
    dump = json.load(open(os.path.join(RUNS, run, "ontology.json")))

    # tick -> {token_idx: object_id}
    tick_tok = {}
    attended = defaultdict(list)  # object_id -> sorted attended ticks
    for t in truth:
        tick_tok[t["tick"]] = {tok["idx"]: tok["object_id"]
                               for tok in t["tokens"]}
        for tok in t["tokens"]:
            attended[tok["object_id"]].append(t["tick"])

    # encounters: contiguous attended spans per object
    encounters = {}  # object_id -> list of (start, end)
    for oid, ticks in attended.items():
        ticks.sort()
        spans = []
        s = p = ticks[0]
        for tk in ticks[1:]:
            if tk == p + 1:
                p = tk
            else:
                spans.append((s, p))
                s = p = tk
        spans.append((s, p))
        encounters[oid] = spans

    # join events to objects
    # per object: list of (tick, ev, resolved_cid, raw_cid)
    obj_evs = defaultdict(list)
    for e in evs:
        if e["ev"] == "match_committed":
            cid = e["concept_id"]
        elif e["ev"] == "novelty_won":
            cid = e["new_concept_id"]
        else:
            continue
        toks = tick_tok.get(e["tick"])
        if toks is None:
            continue
        oid = toks.get(e["token_idx"])
        if oid is None:
            continue
        obj_evs[oid].append((e["tick"], e["ev"], alias_resolve(dump, cid),
                             cid))

    live = sorted(int(k) for k, v in dump["concepts"].items()
                  if v.get("alias_of") is None)

    n_enc = 0
    n_reenc = 0
    reenc_nov = 0          # re-encounters containing >= 1 novelty win
    first_enc_nov = 0
    nov_total = 0
    nov_in_reenc = 0
    dup_rows = []
    reenc_evidence = []
    for oid in sorted(encounters):
        spans = encounters[oid]
        oevs = sorted(obj_evs.get(oid, []))
        concepts_seen = []
        line_spans = []
        for i, (s, epnd) in enumerate(spans):
            in_span = [x for x in oevs if s <= x[0] <= epnd]
            novs = [x for x in in_span if x[1] == "novelty_won"]
            cids = Counter(x[2] for x in in_span if x[1] == "match_committed")
            for x in in_span:
                if x[2] not in concepts_seen:
                    concepts_seen.append(x[2])
            n_enc += 1
            nov_total += len(novs)
            if i == 0:
                first_enc_nov += 1 if novs else 0
            else:
                n_reenc += 1
                if novs:
                    reenc_nov += 1
                    nov_in_reenc += len(novs)
                    reenc_evidence.append(
                        (oid, i + 1, s, epnd,
                         [(x[0], x[3], x[2]) for x in novs],
                         cids.most_common(3)))
            line_spans.append(
                "enc%d[%d-%d]%s->%s"
                % (i + 1, s, epnd,
                   "NOV" + str([x[3] for x in novs]) if novs else "",
                   dict(cids.most_common(2))))
        distinct = sorted(set(concepts_seen))
        live_distinct = [c for c in distinct if c in live]
        dup_rows.append((oid, len(spans), distinct, live_distinct))

    print("-- encounter summary --")
    print("individuals: %d   encounters: %d   re-encounters: %d"
          % (len(encounters), n_enc, n_reenc))
    print("novelty wins total: %d  (in first encounters: %d objects, "
          "in re-encounters: %d wins)" % (nov_total, first_enc_nov,
                                          nov_in_reenc))
    print("re-encounters with >= 1 novelty win: %d / %d  (rate %.3f)"
          % (reenc_nov, n_reenc,
             reenc_nov / n_reenc if n_reenc else float("nan")))

    print("-- duplicate concepts per individual (resolved) --")
    for oid, nsp, distinct, live_d in dup_rows:
        print("  %-14s encounters=%-3d distinct_concepts=%-3d live=%-3d %s"
              % (oid, nsp, len(distinct), len(live_d),
                 live_d if len(live_d) <= 12 else live_d[:12] + ["..."]))

    print("-- re-encounter novelty evidence (first 25) --")
    for oid, encno, s, epnd, novs, topc in reenc_evidence[:25]:
        print("  %-14s enc%-2d [%5d-%5d] novelty %s top_commits %s"
              % (oid, encno, s, epnd, novs, topc))

    # live concept purity at dump
    con_obj = defaultdict(Counter)
    for oid, oevlist in obj_evs.items():
        for tk, ev, rcid, raw in oevlist:
            if ev == "match_committed":
                con_obj[rcid][oid] += 1
    print("-- live concepts at dump: %d --" % len(live))
    pure = 0
    for cid in live:
        cnt = con_obj.get(cid, Counter())
        tot = sum(cnt.values())
        top = cnt.most_common(1)
        if top and top[0][1] / max(tot, 1) >= 0.9:
            pure += 1
        kinds = Counter(o.split("#")[0] for o in cnt)
        print("  concept %-4d n=%-6d kinds=%s top=%s"
              % (cid, tot, dict(kinds), top[:1]))
    print("live concepts >=0.9 single-individual: %d / %d" % (pure, len(live)))

    # per-1000-tick novelty rate trend
    novt = [e["tick"] for e in evs if e["ev"] == "novelty_won"]
    hist = Counter(tk // 1000 for tk in novt)
    print("-- novelty wins per 1000-tick window --")
    print("  " + " ".join("%d:%d" % (w * 1000, hist.get(w, 0))
                          for w in range(0, max(hist) + 1 if hist else 1)))


if __name__ == "__main__":
    for r in sys.argv[1:]:
        main(r)
