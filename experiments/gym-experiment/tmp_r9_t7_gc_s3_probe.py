# Round-9 T-7 probe: refused merge_test breakdown for the r9 GC s3 20k run.
# Artifact reads only (events.jsonl + truth.jsonl). PYTHONHASHSEED=0 in the
# parent env per BUG-16 discipline. ASCII only.
#
# Questions (round-8 audit T-7):
#  1. Of all REFUSED concept-tier merge tests, how many are same-true-kind
#     pairs (concept -> kind via majority label of its match_committed
#     commitments joined to truth tokens)?
#  2. Lambda decomposition: is the transform (behavior) family the DECIDING
#     anti-pooling term? Deciding = actual Lambda >= theta_m - eta (refused,
#     i.e. not-merge) AND Lambda - transform_family < theta_m - eta (feature+
#     relation evidence alone would have merged). merge.py rule: MERGE iff
#     Lambda < theta_m - eta.
#  3. Age of the YOUNGER member at test time (test tick - birth tick; births
#     from novelty_won.new_concept_id and bifurcation-created ids).
# "Young" bucket reported at age <= 1000 ticks alongside the full histogram.

import json
import sys
import collections

RUN = sys.argv[1]

# ---- truth: (tick, idx) -> kind ----
tok_kind = {}
with open(RUN + "/truth.jsonl") as f:
    for line in f:
        t = json.loads(line)
        for tok in t["tokens"]:
            tok_kind[(t["tick"], tok["idx"])] = tok["kind"]

# ---- events pass ----
birth = {}                     # concept_id -> birth tick
commits = collections.defaultdict(collections.Counter)  # cid -> kind counter
merge_tests = []
ev_counter = collections.Counter()
birth_route = {}
with open(RUN + "/events.jsonl") as f:
    for line in f:
        e = json.loads(line)
        ev = e["ev"]
        ev_counter[ev] += 1
        if ev == "novelty_won":
            birth.setdefault(e["new_concept_id"], e["tick"])
            birth_route.setdefault(e["new_concept_id"], "novelty")
        elif ev == "match_committed":
            k = tok_kind.get((e["tick"], e["token_idx"]))
            if k is not None:
                commits[e["concept_id"]][k] += 1
        elif ev == "merge_test":
            merge_tests.append(e)
        else:
            # birth via bifurcation / split: catch any event carrying a new id
            # bifurcation carries "new_concept"; split carries "new_concept_id"
            for key in ("new_concept", "new_concept_id"):
                if key in e and e.get(key) is not None and ev != "novelty_won":
                    birth.setdefault(e[key], e["tick"])
                    birth_route.setdefault(e[key], ev)

print("event census:", dict(ev_counter))

def kind_of(cid):
    c = commits.get(cid)
    if not c:
        return None
    return c.most_common(1)[0][0]

n_total = len(merge_tests)
by_verdict = collections.Counter(m["verdict"] for m in merge_tests)
by_route = collections.Counter((m["route"], m["verdict"]) for m in merge_tests)
print("merge_tests total:", n_total)
print("by verdict:", dict(by_verdict))
print("by route x verdict:", dict(by_route))

refused = [m for m in merge_tests if m["verdict"] == "refused"]
same_kind = []
diff_kind = []
unknown_kind = []
for m in refused:
    ka, kb = kind_of(m["a_id"]), kind_of(m["b_id"])
    m["_ka"], m["_kb"] = ka, kb
    if ka is None or kb is None:
        unknown_kind.append(m)
    elif ka == kb:
        same_kind.append(m)
    else:
        diff_kind.append(m)

print()
print("REFUSED:", len(refused))
print("  same-true-kind pairs :", len(same_kind))
print("  diff-true-kind pairs :", len(diff_kind))
print("  kind-unknown (a or b has zero commits):", len(unknown_kind))

def younger_age(m):
    ba = birth.get(m["a_id"])
    bb = birth.get(m["b_id"])
    if ba is None and bb is None:
        return None
    yb = max(x for x in (ba, bb) if x is not None)
    return m["tick"] - yb

def decompose(pop, label):
    # pop: refused non-deferred tests with lambda present
    print()
    print("== %s (n=%d) ==" % (label, len(pop)))
    n_dec = 0        # transform is the deciding anti-pooling term
    n_tr_anti = 0    # transform anti-pooling (>0) but not deciding
    n_tr_pro = 0     # transform pro-pooling (<0) or zero
    n_feat_alone = 0 # feature alone already refuses (transform not needed)
    ages_dec, ages_all = [], []
    young_dec = young_all = 0
    for m in pop:
        lam = m["lambda"]
        th = m["theta_m"] - m["eta"]  # merge boundary
        tr = m["lam_families"]["transform"]
        rest = lam - tr
        age = younger_age(m)
        if age is not None:
            ages_all.append(age)
            if age <= 1000:
                young_all += 1
        deciding = (lam >= th) and (tr > 0.0) and (rest < th)
        if deciding:
            n_dec += 1
            if age is not None:
                ages_dec.append(age)
                if age <= 1000:
                    young_dec += 1
        elif tr > 0.0:
            n_tr_anti += 1
            if rest >= th:
                n_feat_alone += 1
        else:
            n_tr_pro += 1
            if rest >= th:
                n_feat_alone += 1
    print("transform DECIDING anti-pooling term:", n_dec)
    print("transform anti-pooling but not deciding:", n_tr_anti)
    print("transform pro-pooling or zero:", n_tr_pro)
    print("feature(+relation) alone would still refuse:", n_feat_alone)
    if ages_all:
        s = sorted(ages_all)
        print("younger-member age: min %d p25 %d med %d p75 %d max %d; <=1000: %d/%d"
              % (s[0], s[len(s)//4], s[len(s)//2], s[3*len(s)//4], s[-1],
                 young_all, len(ages_all)))
    if ages_dec:
        s = sorted(ages_dec)
        print("younger age (deciding subset): min %d med %d max %d; <=1000: %d/%d"
              % (s[0], s[len(s)//2], s[-1], young_dec, len(ages_dec)))

live = [m for m in refused if m.get("lambda") is not None]
deferred = [m for m in merge_tests if m["verdict"] == "deferred"]
print("deferred (skipped before Lambda):", len(deferred),
      dict(collections.Counter(m["reason"] for m in deferred)))

decompose([m for m in same_kind if m.get("lambda") is not None],
          "REFUSED same-true-kind")
decompose([m for m in diff_kind if m.get("lambda") is not None],
          "REFUSED diff-true-kind")

# young same-kind detail rows (the T-7 population proper)
print()
print("== young (age<=1000) same-kind refused detail (first 25 by tick) ==")
rows = [m for m in same_kind if m.get("lambda") is not None
        and younger_age(m) is not None and younger_age(m) <= 1000]
rows.sort(key=lambda m: m["tick"])
for m in rows[:25]:
    print("t%-6d %-10s a=%d(%s) b=%d(%s) age_y=%-5d lam=%8.2f th-eta=%6.2f "
          "feat=%8.2f trans=%8.2f rel=%.2f raw=%s"
          % (m["tick"], m["route"], m["a_id"], m["_ka"], m["b_id"], m["_kb"],
             younger_age(m), m["lambda"], m["theta_m"] - m["eta"],
             m["lam_families"]["feature"], m["lam_families"]["transform"],
             m["lam_families"]["relation"], m["raw_verdict"]))
print("young same-kind refused rows total:", len(rows))

# families-sum-to-lambda sanity
bad = 0
for m in merge_tests:
    if m.get("lambda") is None:
        continue
    s = sum(m["lam_families"].values())
    if abs(s - m["lambda"]) > 1e-6:
        bad += 1
print()
print("family-sum mismatches (>1e-6):", bad)

# merged census for the summary
merged = [m for m in merge_tests if m["verdict"] == "merged"]
print("merged merge_tests:", len(merged))
print("merge events (ev=merge):", ev_counter.get("merge", 0))
