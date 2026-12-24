# Round-9 ADVERSARIAL AUDIT probe: independent T-7 re-derivation.
# Artifact reads only. Does NOT reuse the runners' probe code or outputs.
# For each round-9 run:
#   - merge_test census (route x verdict), family-sum check vs lambda
#   - concept -> true-kind (and individual, mule) via whole-run majority
#     vote over match_committed + novelty_won joined to truth.jsonl
#   - refused same-kind decomposition: transform-family sign, deciding
#     family (removal flips MERGE iff lam < theta_m - eta), age of the
#     younger member at test time, first-refusal-per-pair table
#   - exhibits: GC s1 pair (1,5) t71-74; GC s1 near_spawn (38,33)
#     t18471; mule pair (6,12) family trajectory
# Round-6 comparison: merge counts + 0.0-lambda merges + same-kind
# share of r6 merges for GC s1/s3.
import json, sys, math, collections

RUNS = {
    "gc-s1": "runs/r9-gc-20k-s1",
    "gc-s3": "runs/gridcreatures-s3-t20000-20260802-203632",
    "mule-s1": "runs/mule-s1-t20000-20260802-203657",
}
R6 = {
    "gc-s1": "runs/r6-gridcreatures-s1",
    "gc-s3": "runs/gridcreatures-s3-t20000-20260802-094502",
}

def load_truth(d):
    kind = {}      # (tick, idx) -> kind
    indiv = {}     # (tick, idx) -> object_id
    with open(d + "/truth.jsonl") as f:
        for line in f:
            t = json.loads(line)
            for tok in t["tokens"]:
                kind[(t["tick"], tok["idx"])] = tok["kind"]
                indiv[(t["tick"], tok["idx"])] = tok["object_id"]
    return kind, indiv

def scan(d):
    mt = []          # merge_test events
    votes = collections.defaultdict(collections.Counter)   # cid -> kind votes
    ivotes = collections.defaultdict(collections.Counter)  # cid -> indiv votes
    birth = {}
    merges = []
    with open(d + "/events.jsonl") as f:
        for line in f:
            ev = json.loads(line)
            e = ev["ev"]
            if e == "merge_test":
                mt.append(ev)
            elif e == "match_committed":
                votes[ev["concept_id"]][("k", ev["tick"], ev["token_idx"])] += 1
            elif e == "novelty_won":
                votes[ev["new_concept_id"]][("k", ev["tick"], ev["token_idx"])] += 1
                birth.setdefault(ev["new_concept_id"], ev["tick"])
            elif e == "bifurcation":
                birth.setdefault(ev["new_concept"], ev["tick"])
            elif e == "split":
                for k in ("new_concept", "new_concept_id"):
                    if k in ev:
                        birth.setdefault(ev[k], ev["tick"])
            elif e == "merge":
                merges.append(ev)
    return mt, votes, birth, merges

def majority(votes, kindmap):
    out = {}
    for cid, ctr in votes.items():
        kc = collections.Counter()
        for (_, tick, idx), n in ctr.items():
            k = kindmap.get((tick, idx))
            if k is not None:
                kc[k] += n
        if kc:
            out[cid] = kc.most_common(1)[0][0]
    return out

def bucket(age):
    b = 0
    while (1 << (b + 1)) <= max(age, 1):
        b += 1
    return 1 << b if age >= 1 else 0

def analyze(name, d):
    print("=" * 70)
    print("RUN", name, d)
    kindmap, indmap = load_truth(d)
    mt, votes, birth, merges = scan(d)
    ckind = majority(votes, kindmap)
    cind = majority(votes, indmap)

    census = collections.Counter()
    famsum_bad = 0
    nondeferred = 0
    for ev in mt:
        census[(ev["route"], ev["verdict"])] += 1
        if ev["verdict"] != "deferred" and ev.get("lambda") is not None:
            nondeferred += 1
            s = sum(ev["lam_families"].values())
            if abs(s - ev["lambda"]) > 1e-6:
                famsum_bad += 1
    print("census (route,verdict):", dict(census))
    print("non-deferred", nondeferred, "family-sum mismatches >1e-6:", famsum_bad)

    refused = [e for e in mt if e["verdict"] == "refused"]
    sk, ck, unk = [], [], 0
    for e in refused:
        ka, kb = ckind.get(e["a_id"]), ckind.get(e["b_id"])
        if ka is None or kb is None:
            unk += 1
        elif ka == kb:
            sk.append(e)
        else:
            ck.append(e)
    print("refused total %d same-kind %d (%.1f%%) cross %d unknown %d" %
          (len(refused), len(sk), 100.0 * len(sk) / max(len(refused), 1),
           len(ck), unk))

    # sign + deciding decomposition over same-kind refused
    tpos = fpos = t_dec = f_dec = both_need = both_suffice = 0
    age_tdec = collections.Counter()
    age_all = collections.Counter()
    firsts = {}
    for e in sk:
        fam = e["lam_families"]; lam = e["lambda"]
        thr = e["theta_m"] - e["eta"]
        tf, ff = fam.get("transform", 0.0), fam.get("feature", 0.0)
        if tf > 0: tpos += 1
        if ff > 0: fpos += 1
        need_t = (lam - tf) < thr
        need_f = (lam - ff) < thr
        if need_t and not need_f: t_dec += 1
        elif need_f and not need_t: f_dec += 1
        elif need_t and need_f: both_need += 1
        else: both_suffice += 1
        ba, bb = birth.get(e["a_id"]), birth.get(e["b_id"])
        age = None
        if ba is not None and bb is not None:
            age = e["tick"] - max(ba, bb)
            age_all[bucket(age)] += 1
            if need_t and not need_f:
                age_tdec[bucket(age)] += 1
        pair = tuple(sorted((e["a_id"], e["b_id"])))
        if pair not in firsts:
            firsts[pair] = (e["tick"], age,
                            "T" if (need_t and not need_f) else
                            "F" if (need_f and not need_t) else
                            "BOTH-NEED" if (need_t and need_f) else "BOTH-SUFFICE")
    n = max(len(sk), 1)
    print("same-kind refused: transform>0 %d (%.1f%%), feature>0 %d (%.1f%%)" %
          (tpos, 100.0 * tpos / n, fpos, 100.0 * fpos / n))
    print("deciding: transform-only %d (%.1f%%) feature-only %d (%.1f%%) "
          "both-needed %d both-suffice %d" %
          (t_dec, 100.0 * t_dec / n, f_dec, 100.0 * f_dec / n,
           both_need, both_suffice))
    print("distinct same-kind refused pairs:", len(firsts))
    fd = collections.Counter(v[2] for v in firsts.values())
    ages = sorted(v[1] for v in firsts.values() if v[1] is not None)
    med = ages[len(ages) // 2] if ages else None
    print("first-refusal deciding:", dict(fd),
          "younger-age min/med/max:",
          (ages[0], med, ages[-1]) if ages else None)
    print("age buckets all same-kind refused:", sorted(age_all.items()))
    print("age buckets transform-only-deciding:", sorted(age_tdec.items()))

    # merged tests same/cross
    merged = [e for e in mt if e["verdict"] == "merged"]
    msk = sum(1 for e in merged
              if ckind.get(e["a_id"]) is not None
              and ckind.get(e["a_id"]) == ckind.get(e["b_id"]))
    print("merged tests %d, same-kind %d" % (len(merged), msk))

    if name == "mule-s1":
        # individual grain
        same_i = [e for e in refused
                  if cind.get(e["a_id"]) is not None
                  and cind.get(e["a_id"]) == cind.get(e["b_id"])]
        pairs_i = collections.Counter(tuple(sorted((e["a_id"], e["b_id"])))
                                      for e in same_i)
        print("SAME-INDIVIDUAL refused: %d tests, pairs: %s" %
              (len(same_i), dict(pairs_i)))
        print("indiv of 6,12,10,19:", {c: cind.get(c) for c in (6, 12, 10, 19)},
              "kinds:", {c: ckind.get(c) for c in (6, 12, 10, 19)})
        # pair (6,12) trajectory summary
        traj = [e for e in mt if tuple(sorted((e["a_id"], e["b_id"]))) == (6, 12)
                and e["verdict"] != "deferred"]
        tdec_cnt = 0
        f_neg = [e for e in traj if e["lam_families"]["feature"] < 0]
        for e in traj:
            thr = e["theta_m"] - e["eta"]
            if (e["lambda"] - e["lam_families"]["transform"]) < thr and \
               not ((e["lambda"] - e["lam_families"]["feature"]) < thr):
                tdec_cnt += 1
        print("pair(6,12): %d tests, feature<0 in %d, transform-only-deciding %d"
              % (len(traj), len(f_neg), tdec_cnt))
        if f_neg:
            e0 = f_neg[0]
            print("  first feature<0: t%d fam=%s lam=%.2f thr=%.2f" %
                  (e0["tick"], {k: round(v, 2) for k, v in e0["lam_families"].items()},
                   e0["lambda"], e0["theta_m"] - e0["eta"]))

    if name == "gc-s1":
        for e in mt:
            p = tuple(sorted((e["a_id"], e["b_id"])))
            if p == (1, 5) and 65 <= e["tick"] <= 80:
                print("EXHIBIT (1,5) t%d %s %s fam=%s lam=%.2f thr=%.3f kinds=(%s,%s)" %
                      (e["tick"], e["route"], e["verdict"],
                       {k: round(v, 2) for k, v in e["lam_families"].items()},
                       e["lambda"], e["theta_m"] - e["eta"],
                       ckind.get(1), ckind.get(5)))
            if p == (33, 38) and e["route"] == "near_spawn":
                print("EXHIBIT (38,33) t%d %s fam=%s lam=%.2f thr=%.3f kinds=(%s,%s) births=(%s,%s)" %
                      (e["tick"], e["verdict"],
                       {k: round(v, 2) for k, v in e["lam_families"].items()},
                       e["lambda"], e["theta_m"] - e["eta"],
                       ckind.get(33), ckind.get(38), birth.get(33), birth.get(38)))
    return ckind, merges

def r6_compare(name, d, r9_merges):
    print("-" * 70)
    print("R6 COMPARE", name, d)
    kindmap, _ = load_truth(d)
    mt, votes, birth, merges = scan(d)
    ckind = majority(votes, kindmap)
    zlam = sum(1 for m in merges if m.get("lambda") == 0.0)
    sk = sum(1 for m in merges
             if ckind.get(m["survivor_id"]) is not None
             and ckind.get(m["survivor_id"]) == ckind.get(m["absorbed_id"]))
    print("r6 merges %d (0.0-lambda %d), same-kind %d; r9 merges %d (0.0-lambda %d)" %
          (len(merges), zlam, sk, len(r9_merges),
           sum(1 for m in r9_merges if m.get("lambda") == 0.0)))
    print("r6 merge ticks:", sorted(m["tick"] for m in merges)[:50])

results = {}
for name, d in RUNS.items():
    ck, mg = analyze(name, d)
    results[name] = mg
for name, d in R6.items():
    r6_compare(name, d, results[name])
