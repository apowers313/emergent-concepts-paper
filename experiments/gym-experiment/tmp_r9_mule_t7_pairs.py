# Round 9 T-7 probe part 2 (mule): per-pair first-refusal ages and
# age-bucketed deciding-family breakdown for refused merge tests.
# Artifact reads only. ASCII only.

import json
import sys
from collections import Counter, defaultdict

RUN = sys.argv[1]

truth = {}
for line in open(RUN + "/truth.jsonl"):
    t = json.loads(line)
    for token in t["tokens"]:
        truth[(t["tick"], token["idx"])] = (token["kind"],
                                            token["object_id"])

birth = {}
kind_votes = defaultdict(Counter)
obj_votes = defaultdict(Counter)
tests = []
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
    elif e == "merge_test":
        tests.append(ev)


def maj(v):
    return v.most_common(1)[0][0] if v else None


def cls(m):
    ka, kb = maj(kind_votes.get(m["a_id"])), maj(kind_votes.get(m["b_id"]))
    if ka is None or kb is None:
        return "unknown"
    return "same-kind" if ka == kb else "cross-kind"


def age(m):
    ba, bb = birth.get(m["a_id"]), birth.get(m["b_id"])
    vals = [x for x in (ba, bb) if x is not None]
    return (m["tick"] - max(vals)) if vals else None


def deciding(m):
    fam = m.get("lam_families") or {}
    if m.get("lambda") is None or not fam:
        return "n/a"
    thr = m["theta_m"] - m["eta"]
    lam = m["lambda"]
    if lam < thr:
        return "merged"
    out = []
    for name in ("feature", "transform"):
        v = fam.get(name, 0.0)
        if lam - v < thr:
            out.append(name)
    if len(out) == 1:
        return out[0]
    if len(out) == 2:
        return "either"
    return "neither-single"


refused = [m for m in tests if m["verdict"] == "refused"]

# Per-pair first refusal
first = {}
for m in refused:
    key = tuple(sorted((m["a_id"], m["b_id"])))
    if key not in first:
        first[key] = m
print("distinct refused pairs:", len(first))
sk_first = [(k, m) for k, m in first.items() if cls(m) == "same-kind"]
print("distinct same-kind refused pairs:", len(sk_first))
ages_first = sorted(age(m) for _, m in sk_first if age(m) is not None)
print("younger age at FIRST refusal (same-kind pairs):",
      "min {} med {} max {}".format(
          ages_first[0], ages_first[len(ages_first) // 2],
          ages_first[-1]) if ages_first else "n/a")
dec_first = Counter(deciding(m) for _, m in sk_first)
print("deciding family at FIRST refusal (same-kind pairs):",
      dict(dec_first))
print()
print("same-kind pairs, first refusal detail "
      "(a b obj_a obj_b tick age route deciding feat tr lam thr):")
for k, m in sorted(sk_first, key=lambda km: km[1]["tick"]):
    fam = m.get("lam_families") or {}
    print("  {:3d} {:3d} {:16s} {:16s} t{:6d} age {:6s} {:10s} {:14s} "
          "feat {:+8.2f} tr {:+8.2f} lam {:+8.2f} thr {:+8.2f}".format(
              k[0], k[1],
              str(maj(obj_votes.get(k[0]))), str(maj(obj_votes.get(k[1]))),
              m["tick"], str(age(m)), m["route"], deciding(m),
              fam.get("feature", 0.0), fam.get("transform", 0.0),
              m["lambda"], m["theta_m"] - m["eta"]))

# Age-bucketed deciding counts over ALL same-kind refused tests
print()
print("age-bucketed deciding family, ALL same-kind refused tests:")
buckets = defaultdict(Counter)
for m in refused:
    if cls(m) != "same-kind":
        continue
    a = age(m)
    if a is None:
        continue
    b = 0
    while (1 << b) <= a:
        b += 1
    lab = "[{},{})".format(0 if b == 0 else 1 << (b - 1), 1 << b)
    buckets[(b, lab)][deciding(m)] += 1
for (b, lab) in sorted(buckets):
    print("  age {:16s} {}".format(lab, dict(buckets[(b, lab)])))
