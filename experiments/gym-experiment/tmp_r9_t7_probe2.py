"""Round-9 T-7 probe part 2: per-route / distinct-pair refinement for
r9-gc-20k-s1. Artifact reads only; ASCII only."""
import json
from collections import Counter, defaultdict

RUN = "/home/apowers/Projects/emergent-concepts-paper/tmp/gym-experiment/runs/r9-gc-20k-s1"

rows = json.load(open(RUN + "/t7_refused_same_kind.json"))

# routes
by_route = Counter(r["route"] for r in rows)
print("same-kind refused by route:", dict(by_route))

# distinct unordered pairs
pairs = defaultdict(list)
for r in rows:
    pairs[tuple(sorted((r["a"], r["b"])))].append(r)
print("distinct same-kind refused pairs:", len(pairs))

# per-pair: was transform ever/majority the deciding term?
p_tdec = sum(1 for v in pairs.values()
             if any(r.get("transform_deciding") for r in v))
p_fdec = sum(1 for v in pairs.values()
             if any(r.get("feature_deciding") for r in v))
p_tpos = sum(1 for v in pairs.values()
             if all(r["transform"] > 0 for r in v))
print("pairs with >=1 transform-deciding refusal:", p_tdec)
print("pairs with >=1 feature-deciding refusal:", p_fdec)
print("pairs with transform anti-pooling in EVERY test:", p_tpos)

# first test per pair (the earliest refusal = closest to birth)
firsts = [min(v, key=lambda r: r["tick"]) for v in pairs.values()]
ages = sorted(r["age_young"] for r in firsts if r["age_young"] is not None)
print("\nFIRST refusal per pair: n=%d age_young min=%d median=%d max=%d" %
      (len(ages), ages[0], ages[len(ages) // 2], ages[-1]))
ftd = sum(1 for r in firsts if r.get("transform_deciding"))
ffd = sum(1 for r in firsts if r.get("feature_deciding"))
fnb = sum(1 for r in firsts if r.get("transform_deciding") is False
          and r.get("feature_deciding") is False)
ftp = sum(1 for r in firsts if r["transform"] > 0)
ffp = sum(1 for r in firsts if r["feature"] > 0)
print("first-refusal deciding term: transform=%d feature=%d neither=%d" %
      (ftd, ffd, fnb))
print("first-refusal anti-pooling sign: transform>0 %d/%d, feature>0 %d/%d" %
      (ftp, len(firsts), ffp, len(firsts)))

# young first-refusals (age <= 100 ticks)
young = [r for r in firsts if r["age_young"] is not None
         and r["age_young"] <= 100]
print("\nfirst-refusals with age_young <= 100: %d" % len(young))
for r in sorted(young, key=lambda r: r["tick"]):
    print("  t=%-6d %-10s a=%-3d b=%-3d kind=%-8s age=%-4d lam=%8.2f "
          "th_eff=%6.2f feat=%8.2f trans=%8.2f t_dec=%s f_dec=%s" %
          (r["tick"], r["route"], r["a"], r["b"], r["kind"],
           r["age_young"], r["lam"], r["theta_m"] - r["eta"],
           r["feature"], r["transform"],
           r.get("transform_deciding"), r.get("feature_deciding")))

# ALL near_spawn refused (young by construction), incl. cross-kind
print("\nALL refused near_spawn merge_test events (from events.jsonl):")
import io
with open(RUN + "/events.jsonl") as f:
    for line in f:
        if '"ev": "merge_test"' not in line or '"near_spawn"' not in line:
            continue
        e = json.loads(line)
        if e["verdict"] == "merged":
            tag = "MERGED "
        else:
            tag = "refused"
        fam = e.get("lam_families") or {}
        lamv = e.get("lambda", e.get("lam"))
        print("  %s t=%-6d a=%-3d b=%-3d lam=%8.2f theta_m=%6.2f "
              "eta=%.2f feat=%8.2f trans=%8.2f raw=%s" %
              (tag, e["tick"], e["a_id"], e["b_id"],
               lamv if lamv is not None else float("nan"),
               e["theta_m"] if e["theta_m"] is not None else float("nan"),
               e["eta"] if e["eta"] is not None else float("nan"),
               fam.get("feature", float("nan")),
               fam.get("transform", float("nan")), e["raw_verdict"]))
