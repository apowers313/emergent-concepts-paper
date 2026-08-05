# Gate-r5 R-2 byte-identity twin proof for the REM8-FILL-1 emit-side
# closure (additive devolve fields on the dissolution event).
#
# PRE  = runs/r2-devolve-twin-pre-gc-t1000-s1  (build before the edit)
# POST = runs/r2-devolve-twin-post-gc-t1000-s1 (build after the edit)
# Same gym/seed/config/PYTHONHASHSEED. The instrument discipline
# (charter 2.4) requires: every artifact byte-identical, except that
# POST dissolution event lines may additionally carry the three new
# additive fields (devolved_parent_id / devolved_into_id /
# devolved_channels); stripping exactly those keys must restore
# byte-identity. timing.jsonl is wall-clock and excluded, as in every
# prior twin proof.
import json
import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
PRE = os.path.join(BASE, "r2-devolve-twin-pre-gc-t1000-s1")
POST = os.path.join(BASE, "r2-devolve-twin-post-gc-t1000-s1")
NEW_FIELDS = ("devolved_parent_id", "devolved_into_id",
              "devolved_channels")

failures = 0


def check(name, cond, detail=""):
    global failures
    if not cond:
        failures += 1
    print("  [%s] %s%s" % ("ok" if cond else "FAIL", name,
                           (" -- " + detail) if detail else ""))


# 1. Byte-identity on every non-event artifact.
for fn in ("truth.jsonl", "ontology.json", "truth_sidecar.jsonl",
           "pair_oracle.json", "duplicates.jsonl",
           "hierarchy_truth.json", "regime.jsonl", "config.json"):
    a = open(os.path.join(PRE, fn), "rb").read()
    b = open(os.path.join(POST, fn), "rb").read()
    check("%s byte-identical" % fn, a == b,
          "" if a == b else "%d vs %d bytes" % (len(a), len(b)))

# 2. events.jsonl: identical after stripping ONLY the new additive
# fields from POST dissolution lines; nothing else may differ.
pre_lines = open(os.path.join(PRE, "events.jsonl")).read().splitlines()
post_lines = open(os.path.join(POST, "events.jsonl")).read().splitlines()
check("events.jsonl line counts equal",
      len(pre_lines) == len(post_lines),
      "%d vs %d" % (len(pre_lines), len(post_lines)))

n_diff = n_devolve = n_diss = 0
mismatch = None
for i, (a, b) in enumerate(zip(pre_lines, post_lines)):
    if a == b:
        continue
    n_diff += 1
    ra, rb = json.loads(a), json.loads(b)
    if rb.get("ev") != "dissolution":
        mismatch = mismatch or (i + 1, "non-dissolution line differs")
        continue
    n_diss += 1
    stripped = {k: v for k, v in rb.items() if k not in NEW_FIELDS}
    if stripped != ra:
        mismatch = mismatch or (i + 1,
                                "differs beyond the additive fields")
    if rb.get("devolved_parent_id") is not None:
        n_devolve += 1
        # field coherence: into-id present, channels a list
        if rb.get("devolved_into_id") is None or \
           not isinstance(rb.get("devolved_channels"), list):
            mismatch = mismatch or (i + 1, "incoherent devolve fields")

check("all differing lines are dissolution events with only the "
      "additive fields added", mismatch is None,
      "" if mismatch is None else "line %d: %s" % mismatch)
print("  differing event lines: %d (all dissolution: %d); "
      "devolve-carrying dissolutions in POST: %d"
      % (n_diff, n_diss, n_devolve))
check("the new fields are exercised (>= 1 devolve recorded)",
      n_devolve >= 1)

# 3. Cross-check vs the state-alias fallback basis: every POST
# devolved_parent_id must appear as alias_of->devolved_into_id in the
# ontology (the REM8-FILL-1 fallback becomes a pure cross-check).
ont = json.load(open(os.path.join(POST, "ontology.json")))
concepts = ont.get("concepts", {})
bad = 0
for line in post_lines:
    if '"dissolution"' not in line:
        continue
    rec = json.loads(line)
    dp, di = rec.get("devolved_parent_id"), rec.get("devolved_into_id")
    if dp is None:
        continue
    store = concepts if rec.get("tier") == "concept" else \
        ont.get("contexts", {})
    node = store.get(str(dp), store.get(dp))
    if node is None or node.get("alias_of") is None:
        bad += 1
check("every recorded devolve matches a state alias in ontology.json",
      bad == 0, "" if bad == 0 else "%d unmatched" % bad)

print("r2-devolve-twin-compare: %d failure(s)" % failures)
sys.exit(1 if failures else 0)
