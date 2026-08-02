"""Round-6 mechanism audit probe (item 4): ObjectWorld context-tier
dynamics in the as-written configuration (no merge machinery, no
detector births -- births only via the 4.1 nu_K argmax).

From events.jsonl + truth.jsonl per OW headline run:
  (a) context birth ticks vs episode boundaries (scene cuts) and
      situation labels at birth;
  (b) per-context committed census over situation labels (the blob
      face) and over time (quarters) -- is purity falling because one
      blob absorbs everything, or because new labels arrive?
  (c) the p_new_ctx trajectory proxy: context_acquired score_novelty
      vs incumbent scores (from the event fields), plus context
      monitor fires per quarter (only reopen the argmax);
  (d) label coverage: which of the 6 situation labels ever won a
      distinct context.
ASCII only, read-only. Usage: python3 tmp_audit6_ow_ctx.py
"""

import json
import os
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
RUNS = os.path.join(HERE, "runs")

OW = ["r6-objectworld-s1", "r6-objectworld-s2", "r6-objectworld-s3"]


def load_jsonl(path):
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line:
                yield json.loads(line)


def main():
    for run in OW:
        d = os.path.join(RUNS, run)
        print("=" * 72)
        print("run", run)
        label_at = {}
        prev = None
        cuts = []
        for t in load_jsonl(os.path.join(d, "truth.jsonl")):
            lab = t.get("context_label") or t.get("situation") or "?"
            label_at[t["tick"]] = lab
            if prev is not None and lab != prev:
                cuts.append(t["tick"])
            prev = lab
        last = max(label_at)
        q = max(1, last // 4)
        print("ticks observed: %d  label changes (episode cuts): %d  "
              "labels: %s" % (last, len(cuts),
                              sorted(set(label_at.values()))))

        births = []
        ctx_census = defaultdict(Counter)      # ctx -> label counts
        ctx_census_q = defaultdict(Counter)    # (ctx, quarter) -> n
        fires_q = Counter()
        for e in load_jsonl(os.path.join(d, "events.jsonl")):
            ev = e["ev"]
            tk = e.get("tick", 0)
            if ev == "context_acquired":
                births.append(e)
            elif ev == "context_matched":
                k = e["context_id"]
                ctx_census[k][label_at.get(tk, "?")] += 1
                ctx_census_q[(k, min(3, (tk - 1) // q))] += Counter([1])
            elif ev == "context_monitor_fired":
                fires_q[min(3, (tk - 1) // q)] += 1

        print("-- (a) context births --")
        for e in births:
            tk = e["tick"]
            near_cut = min((abs(tk - c) for c in cuts), default=None)
            print("   ctx %-3d tick %-6d label=%s nearest_cut_dist=%s "
                  "n_members=%s"
                  % (e["context_id"], tk, label_at.get(tk),
                     near_cut, e.get("n_members")))
        print("-- (b) per-context committed census (labels) --")
        for k, c in sorted(ctx_census.items(),
                           key=lambda kv: -sum(kv[1].values())):
            tot = sum(c.values())
            top = c.most_common(3)
            byq = [sum(ctx_census_q.get((k, i), Counter()).values())
                   for i in range(4)]
            print("   ctx %-3d n=%-6d purity=%.3f by_quarter=%s top=%s"
                  % (k, tot, top[0][1] / tot, byq, top))
        print("-- (c) context monitor fires per quarter: %s --"
              % [fires_q.get(i, 0) for i in range(4)])
        # (d) label -> majority context
        lab_ctx = defaultdict(Counter)
        for k, c in ctx_census.items():
            for lab, n in c.items():
                lab_ctx[lab][k] += n
        print("-- (d) label coverage (label -> top contexts) --")
        for lab, c in sorted(lab_ctx.items()):
            print("   %-16s %s" % (lab, c.most_common(3)))


if __name__ == "__main__":
    main()
