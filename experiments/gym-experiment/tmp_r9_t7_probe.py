"""Round-9 T-7 probe: refused-merge-test breakdown for r9-gc-20k-s1.

Artifact reads only (events.jsonl + truth.jsonl). PYTHONHASHSEED=0 in
the parent env per BUG-16 discipline. ASCII only.

For every concept-tier merge_test event (R9-T7-1 logging):
- join both concept ids to ground-truth kinds via match_committed
  (tick, token_idx) -> truth (tick, idx).kind, majority vote;
  computed BOTH cumulative-to-test-tick and whole-run.
- age of the younger member at test time (test tick - birth tick;
  births = novelty_won / bifurcation / split events).
- lambda decomposition (lam_families): MERGE iff lam < theta_m - eta
  (merge.py merge_verdict), so POSITIVE family terms are ANTI-pooling.
  A family is DECIDING for a refusal iff removing it alone would flip
  the verdict to merge: lam >= theta_eff and (lam - fam) < theta_eff,
  theta_eff = theta_m - eta.
"""
import json
import sys
from collections import Counter, defaultdict

RUN = sys.argv[1] if len(sys.argv) > 1 else \
    "/home/apowers/Projects/emergent-concepts-paper/tmp/gym-experiment/runs/r9-gc-20k-s1"


def load_jsonl(path):
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line:
                yield json.loads(line)


# truth: (tick, idx) -> kind
kind_at = {}
for row in load_jsonl(RUN + "/truth.jsonl"):
    for tok in row["tokens"]:
        kind_at[(row["tick"], tok["idx"])] = tok["kind"]

births = {}           # concept_id -> birth tick
commits = defaultdict(list)   # concept_id -> [(tick, kind)]
merge_tests = []
merges = []
for ev in load_jsonl(RUN + "/events.jsonl"):
    t = ev["ev"]
    if t == "match_committed":
        k = kind_at.get((ev["tick"], ev["token_idx"]))
        if k is not None:
            commits[ev["concept_id"]].append((ev["tick"], k))
    elif t == "novelty_won":
        births.setdefault(ev["new_concept_id"], ev["tick"])
        k = kind_at.get((ev["tick"], ev["token_idx"]))
        if k is not None:
            commits[ev["new_concept_id"]].append((ev["tick"], k))
    elif t == "bifurcation":
        births.setdefault(ev["new_concept"], ev["tick"])
    elif t == "split":
        births.setdefault(ev["new_concept_id"], ev["tick"])
    elif t == "merge_test":
        merge_tests.append(ev)
    elif t == "merge":
        merges.append(ev)


def kind_of(cid, upto=None):
    rows = commits.get(cid, [])
    if upto is not None:
        rows = [r for r in rows if r[0] <= upto]
    if not rows:
        return None
    return Counter(k for _, k in rows).most_common(1)[0][0]


print("run:", RUN)
print("total merge_test events:", len(merge_tests))
print("merge events:", len(merges))
by_rv = Counter((e["route"], e["verdict"]) for e in merge_tests)
for key in sorted(by_rv):
    print("  route=%-10s verdict=%-8s : %d" % (key[0], key[1], by_rv[key]))
raw_c = Counter((e["verdict"], e["raw_verdict"]) for e in merge_tests)
print("verdict x raw_verdict:", dict(raw_c))
defer_c = Counter(e["reason"] for e in merge_tests if e["verdict"] == "deferred")
print("deferred reasons:", dict(defer_c))

refused = [e for e in merge_tests if e["verdict"] == "refused"]
print("\nREFUSED tests:", len(refused))

n_same = n_cross = n_unknown = 0
same_rows = []
kind_flip = 0
for e in refused:
    ka = kind_of(e["a_id"], e["tick"])
    kb = kind_of(e["b_id"], e["tick"])
    ka_all = kind_of(e["a_id"])
    kb_all = kind_of(e["b_id"])
    same_now = (ka is not None and ka == kb)
    same_all = (ka_all is not None and ka_all == kb_all)
    if same_now != same_all:
        kind_flip += 1
    if ka is None or kb is None:
        n_unknown += 1
        continue
    if same_now:
        n_same += 1
        ba = births.get(e["a_id"])
        bb = births.get(e["b_id"])
        young_birth = None
        if ba is not None and bb is not None:
            young_birth = max(ba, bb)
        age = (e["tick"] - young_birth) if young_birth is not None else None
        fam = e.get("lam_families") or {}
        lam = e.get("lambda", e.get("lam"))
        th = e.get("theta_m")
        eta = e.get("eta")
        row = {"tick": e["tick"], "route": e["route"], "a": e["a_id"],
               "b": e["b_id"], "kind": ka, "age_young": age,
               "lam": lam, "theta_m": th, "eta": eta,
               "feature": fam.get("feature"),
               "transform": fam.get("transform"),
               "relation": fam.get("relation")}
        if lam is not None and th is not None and eta is not None:
            theta_eff = th - eta
            row["margin"] = lam - theta_eff  # >0 = refused by this much
            for f in ("feature", "transform"):
                v = fam.get(f)
                row[f + "_deciding"] = (
                    v is not None and lam >= theta_eff
                    and (lam - v) < theta_eff)
        same_rows.append(row)
    else:
        n_cross += 1

print("same-true-kind refused:", n_same)
print("cross-kind refused:", n_cross)
print("unknown-kind refused (no commits for one side):", n_unknown)
print("kind-map disagreements (at-test vs whole-run):", kind_flip)

if same_rows:
    ages = sorted(r["age_young"] for r in same_rows
                  if r["age_young"] is not None)

    def q(p):
        return ages[min(len(ages) - 1, int(p * len(ages)))]
    print("\nage of younger member at test (ticks): n=%d min=%d "
          "q25=%d median=%d q75=%d max=%d" %
          (len(ages), ages[0], q(0.25), q(0.50), q(0.75), ages[-1]))

    td = [r for r in same_rows if r.get("transform_deciding")]
    fd = [r for r in same_rows if r.get("feature_deciding")]
    both = [r for r in same_rows
            if r.get("transform_deciding") and r.get("feature_deciding")]
    neither = [r for r in same_rows
               if r.get("transform_deciding") is False
               and r.get("feature_deciding") is False]
    print("transform-deciding (removing transform alone -> merge): %d"
          % len(td))
    print("feature-deciding   (removing feature alone -> merge): %d"
          % len(fd))
    print("both individually deciding: %d" % len(both))
    print("neither alone deciding: %d" % len(neither))
    tpos = [r for r in same_rows
            if r["transform"] is not None and r["transform"] > 0]
    print("transform family anti-pooling (>0): %d / %d" %
          (len(tpos), len(same_rows)))
    fpos = [r for r in same_rows
            if r["feature"] is not None and r["feature"] > 0]
    print("feature family anti-pooling (>0): %d / %d" %
          (len(fpos), len(same_rows)))

    # age-bucketed transform-deciding rates (powers-of-2 buckets;
    # descriptive binning, not a threshold)
    print("\nage bucket : n same-kind refused : transform-deciding : "
          "feature-deciding : median transform : median feature")
    buckets = defaultdict(list)
    for r in same_rows:
        a = r["age_young"]
        if a is None:
            key = "unknown"
        else:
            lo = 1
            while lo * 2 <= max(a, 1):
                lo *= 2
            key = "%d-%d" % (lo, lo * 2 - 1) if a >= 1 else "0"
        buckets[key].append(r)

    def med(vals):
        vals = sorted(v for v in vals if v is not None)
        return vals[len(vals) // 2] if vals else None
    for key in sorted(buckets,
                      key=lambda k: (k == "unknown",
                                     int(k.split("-")[0])
                                     if k not in ("unknown",) else 0)):
        rows = buckets[key]
        ntd = sum(1 for r in rows if r.get("transform_deciding"))
        nfd = sum(1 for r in rows if r.get("feature_deciding"))
        print("  %-12s : %4d : %4d : %4d : %s : %s" %
              (key, len(rows), ntd, nfd,
               med([r["transform"] for r in rows]),
               med([r["feature"] for r in rows])))

    print("\nper-event detail: first 15 same-kind refused rows")
    for r in same_rows[:15]:
        print("  t=%-6d %-10s a=%-3d b=%-3d kind=%-8s age=%-5s "
              "lam=%.2f theta_eff=%.2f feat=%.2f trans=%.2f rel=%.2f "
              "t_dec=%s f_dec=%s" %
              (r["tick"], r["route"], r["a"], r["b"], r["kind"],
               r["age_young"], r["lam"], r["theta_m"] - r["eta"],
               r["feature"], r["transform"], r["relation"],
               r.get("transform_deciding"), r.get("feature_deciding")))

    # dump all rows for the record
    out = RUN + "/t7_refused_same_kind.json"
    with open(out, "w") as f:
        json.dump(same_rows, f, indent=1)
    print("\nfull same-kind refused rows written:", out)

# merged tests, for contrast
merged_same = 0
merged_cross = 0
for e in merge_tests:
    if e["verdict"] != "merged":
        continue
    ka = kind_of(e["a_id"], e["tick"])
    kb = kind_of(e["b_id"], e["tick"])
    if ka is not None and ka == kb:
        merged_same += 1
    elif ka is not None and kb is not None:
        merged_cross += 1
print("\nmerged tests: same-kind=%d cross-kind=%d (of %d)" %
      (merged_same, merged_cross,
       sum(1 for e in merge_tests if e["verdict"] == "merged")))
