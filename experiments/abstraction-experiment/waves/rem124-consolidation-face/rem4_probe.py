"""REM-4 probe (wave1-evaluation Section 5, REM-4 HOW: PROBE FIRST):
classify SAME-OBJECT pairs' DIVERGENT certificates by channel against
the regime sidecar. Artifacts only; no learner code involved."""
import json
from collections import Counter, defaultdict

BASE = ("/home/apowers/Projects/emergent-concepts-paper/experiments/"
        "abstraction-experiment/runs/")
RUNS = ["wave1-mule-t20000-s1", "wave1-gridcreatures-t20000-s2"]

for name in RUNS:
    run = BASE + name
    # tick -> {token_idx: object_id}
    tok_obj = {}
    with open(run + "/truth.jsonl") as f:
        for line in f:
            r = json.loads(line)
            tok_obj[r["tick"]] = {
                t["idx"]: t["object_id"] for t in r.get("tokens", [])}
    # concept -> majority generative object (via match_committed joins)
    votes = defaultdict(Counter)
    certs = []
    with open(run + "/events.jsonl") as f:
        for line in f:
            if '"ev": "match_committed"' in line:
                r = json.loads(line)
                oid = tok_obj.get(r["tick"], {}).get(r["token_idx"])
                if oid is not None:
                    votes[r["concept_id"]][oid] += 1
            elif '"ev": "pair_channel_certified"' in line:
                certs.append(json.loads(line))
    owner = {c: v.most_common(1)[0][0] for c, v in votes.items()}
    # regime-modulated channels per the sidecar
    modulated = set()
    regime_of = {}
    with open(run + "/regime.jsonl") as f:
        for line in f:
            r = json.loads(line)
            regime_of[r["tick"]] = r.get("regime_class", "")
            for ch, mag in (r.get("channel_modulation_sigma")
                            or {}).items():
                if float(mag) > 0.0:
                    modulated.add(ch)
    div_same, div_diff, shared_same = Counter(), Counter(), Counter()
    for r in certs:
        if r.get("tier") != "concept":
            continue
        a, b = r["a_id"], r["b_id"]
        same = (a in owner and b in owner and owner[a] == owner[b])
        if r["state"] == "DIVERGENT":
            (div_same if same else div_diff)[r["channel"]] += 1
        elif r["state"] == "SHARED" and same:
            shared_same[r["channel"]] += 1
    print("==", name)
    print("sidecar-modulated channels:", sorted(modulated))
    print("SAME-OBJECT pairs' DIVERGENT certificates by channel:")
    for ch, n in div_same.most_common(20):
        base = ch.split(":")[-1]
        tag = "   <-- regime-modulated" if base in modulated else ""
        print("  %6d  %-14s%s" % (n, ch, tag))
    print("SAME-OBJECT SHARED by channel:",
          dict(shared_same.most_common(10)))
    tot = sum(div_same.values())
    mod = sum(n for c, n in div_same.items()
              if c.split(":")[-1] in modulated)
    tr = sum(n for c, n in div_same.items() if c.startswith("t:"))
    print("totals: same-object DIVERGENT %d; on modulated %d; "
          "on transform channels %d; distinct-pair DIVERGENT %d"
          % (tot, mod, tr, sum(div_diff.values())))
    print()
