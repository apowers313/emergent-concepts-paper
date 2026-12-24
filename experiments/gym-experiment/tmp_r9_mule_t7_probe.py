# Round 9 T-7 probe: refused-merge-test breakdown for the r9 mule
# per-bucket run (artifact reads only; no learner import; ASCII only).
#
# Questions (round-9 mission, T-7):
#  1. Of all REFUSED merge tests, how many are same-true-kind pairs
#     (kind joined via truth.jsonl through match commitments)?
#  2. Lambda decomposition: is the transform/behavior family the
#     DECIDING anti-pooling term for young same-kind pairs?  Deciding
#     means: total lam >= theta_m - eta (refuse) but
#     (lam - transform_family) < theta_m - eta (feature+relation alone
#     would have merged).
#  3. Age of the younger member at test time (tick - birth tick).
#
# Merge rule (merge.py merge_verdict): MERGE iff lam < theta_m - eta;
# positive Lambda terms are anti-pooling.

import json
import sys
from collections import Counter, defaultdict

RUN = sys.argv[1]


def load_truth(path):
    tok = {}
    for line in open(path):
        t = json.loads(line)
        for token in t["tokens"]:
            tok[(t["tick"], token["idx"])] = (token["kind"],
                                              token["object_id"])
    return tok


def main():
    truth = load_truth(RUN + "/truth.jsonl")
    birth = {}
    kind_votes = defaultdict(Counter)
    obj_votes = defaultdict(Counter)
    merge_tests = []
    census = Counter()
    n_merges = 0

    for line in open(RUN + "/events.jsonl"):
        ev = json.loads(line)
        e = ev["ev"]
        if e == "novelty_won":
            birth[ev["new_concept_id"]] = ev["tick"]
            k, o = truth[(ev["tick"], ev["token_idx"])]
            kind_votes[ev["new_concept_id"]][k] += 1
            obj_votes[ev["new_concept_id"]][o] += 1
        elif e == "bifurcation":
            birth[ev["new_concept"]] = ev["tick"]
        elif e == "match_committed":
            k, o = truth[(ev["tick"], ev["token_idx"])]
            kind_votes[ev["concept_id"]][k] += 1
            obj_votes[ev["concept_id"]][o] += 1
        elif e == "merge":
            n_merges += 1
        elif e == "merge_test":
            merge_tests.append(ev)
            census[(ev["route"], ev["verdict"])] += 1

    def majority(votes):
        if not votes:
            return None
        return votes.most_common(1)[0][0]

    print("merge_test census (route, verdict):")
    for key in sorted(census):
        print("  {:12s} {:9s} {}".format(key[0], key[1], census[key]))
    print("total merge_test events:", len(merge_tests))
    print("MergeEvents (ev=merge):", n_merges)

    refused = [m for m in merge_tests if m["verdict"] == "refused"]
    deferred = [m for m in merge_tests if m["verdict"] == "deferred"]
    merged = [m for m in merge_tests if m["verdict"] == "merged"]
    print("refused/merged/deferred:", len(refused), len(merged),
          len(deferred))

    # --- Q1: same-true-kind classification of refused pairs ---
    def classify(m):
        ka = majority(kind_votes.get(m["a_id"]))
        kb = majority(kind_votes.get(m["b_id"]))
        if ka is None or kb is None:
            return "unknown", ka, kb
        return ("same-kind" if ka == kb else "cross-kind"), ka, kb

    cls_count = Counter()
    same_kind_refused = []
    for m in refused:
        c, ka, kb = classify(m)
        cls_count[c] += 1
        if c == "same-kind":
            same_kind_refused.append(m)
    print()
    print("refused pair classification:", dict(cls_count))
    kindpair = Counter()
    for m in refused:
        c, ka, kb = classify(m)
        kindpair[(str(ka), str(kb), c)] += 1
    for key in sorted(kindpair):
        print("  refused pair kinds {}: {}".format(key, kindpair[key]))

    # same-individual view (mule concepts are per-individual)
    sameobj = Counter()
    for m in refused:
        oa = majority(obj_votes.get(m["a_id"]))
        ob = majority(obj_votes.get(m["b_id"]))
        if oa is None or ob is None:
            sameobj["unknown"] += 1
        elif oa == ob:
            sameobj["same-individual"] += 1
        else:
            sameobj["diff-individual"] += 1
    print("refused pair individual-level:", dict(sameobj))

    # --- Q2/Q3: decomposition + age for refused tests ---
    def younger_age(m):
        ba = birth.get(m["a_id"])
        bb = birth.get(m["b_id"])
        if ba is None and bb is None:
            return None
        b = max(x for x in (ba, bb) if x is not None)
        return m["tick"] - b

    def decides(m):
        # transform family is the deciding anti-pooling term
        fam = m.get("lam_families") or {}
        tr = fam.get("transform")
        if tr is None or m["lambda"] is None:
            return None
        thr = m["theta_m"] - m["eta"]
        without_tr = m["lambda"] - tr
        return (m["lambda"] >= thr) and (without_tr < thr)

    print()
    print("refused same-kind detail (tick a b kinds age lam theta-eta "
          "feature transform tr_decides):")
    young_cut = None  # report all; 'young' judged from distribution
    dec_young = Counter()
    ages = []
    for m in sorted(same_kind_refused, key=lambda m: m["tick"]):
        fam = m.get("lam_families") or {}
        age = younger_age(m)
        ages.append(age)
        d = decides(m)
        c, ka, kb = classify(m)
        print("  t{:6d} {:3d} {:3d} {:8s} age {} lam {} thr {} "
              "feat {} tr {} decides {}".format(
                  m["tick"], m["a_id"], m["b_id"], str(ka), age,
                  _f(m["lambda"]), _f(m["theta_m"] - m["eta"]),
                  _f(fam.get("feature")), _f(fam.get("transform")), d))

    print()
    print("same-kind refused: n =", len(same_kind_refused))
    dcount = Counter(decides(m) for m in same_kind_refused)
    print("transform-deciding counts (True/False/None):", dict(dcount))
    tr_anti = sum(1 for m in same_kind_refused
                  if (m.get("lam_families") or {}).get("transform", 0)
                  and m["lam_families"]["transform"] > 0)
    print("same-kind refused with transform family > 0 (anti-pooling):",
          tr_anti)
    if ages:
        av = sorted(a for a in ages if a is not None)
        if av:
            print("younger-member age at refused same-kind tests: "
                  "min {} median {} p90 {} max {}".format(
                      av[0], av[len(av) // 2],
                      av[int(len(av) * 0.9)] if len(av) > 1 else av[-1],
                      av[-1]))

    # same-INDIVIDUAL refused pairs: the true duplicates T-7 is about
    # (mule concepts are per-individual; a refused same-individual
    # pair is a duplicate that consolidation failed to pool).
    print()
    print("refused SAME-INDIVIDUAL detail (true duplicates):")
    n_si = 0
    si_dec = Counter()
    for m in sorted(refused, key=lambda m: m["tick"]):
        oa = majority(obj_votes.get(m["a_id"]))
        ob = majority(obj_votes.get(m["b_id"]))
        if oa is None or ob is None or oa != ob:
            continue
        n_si += 1
        fam = m.get("lam_families") or {}
        d = decides(m)
        si_dec[d] += 1
        print("  t{:6d} {:3d} {:3d} {:16s} route {} age {} lam {} "
              "thr {} feat {} tr {} decides {}".format(
                  m["tick"], m["a_id"], m["b_id"], oa, m["route"],
                  younger_age(m), _f(m["lambda"]),
                  _f(m["theta_m"] - m["eta"]), _f(fam.get("feature")),
                  _f(fam.get("transform")), d))
    print("same-individual refused: n = {} transform-deciding: {}"
          .format(n_si, dict(si_dec)))

    # cross-kind + unknown decomposition summary for contrast
    for label in ("cross-kind", "unknown"):
        rows = [m for m in refused if classify(m)[0] == label]
        dc = Counter(decides(m) for m in rows)
        print("{} refused: n = {} transform-deciding: {}".format(
            label, len(rows), dict(dc)))

    # ages for ALL refused, grouped
    print()
    print("younger-member age distribution, all refused, by class:")
    for label in ("same-kind", "cross-kind", "unknown"):
        av = sorted(younger_age(m) for m in refused
                    if classify(m)[0] == label
                    and younger_age(m) is not None)
        if av:
            print("  {:10s} n {:4d} min {} med {} p90 {} max {}".format(
                label, len(av), av[0], av[len(av) // 2],
                av[int(len(av) * 0.9)] if len(av) > 1 else av[-1],
                av[-1]))

    # merged-pair contrast: were committed merges same-kind?
    mc = Counter(classify(m)[0] for m in merged)
    print("merged-test pair classification:", dict(mc))

    # family-sum sanity: families sum to lam (1e-6)
    bad = 0
    checked = 0
    for m in merge_tests:
        if m.get("lambda") is None:
            continue
        fam = m.get("lam_families") or {}
        if not fam:
            continue
        checked += 1
        s = sum(fam.values())
        if abs(s - m["lambda"]) > 1e-6:
            bad += 1
    print("family-sum check: {} checked, {} mismatches > 1e-6".format(
        checked, bad))


def _f(x):
    return "None" if x is None else "{:+.2f}".format(x)


if __name__ == "__main__":
    main()
