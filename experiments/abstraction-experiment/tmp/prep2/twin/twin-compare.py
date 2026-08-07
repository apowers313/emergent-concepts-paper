# twin-compare.py -- SCR2-LOG-1 twin proof (PREP-2 instrumentation +
# default-build purity). Compares the PRE-change build's run against
# the POST-change build's run at identical seed/flags (default arms
# and levers, routes abcde).
#
# CLAIM PROVEN: the post build differs from the pre build ONLY by
#   (1) NEW coact_set event lines (SCR2-LOG-1 pure logging), and
#   (2) ADDITIVE default-valued fields on existing event lines:
#       challenge_died.channel_mark = None, adoption
#       .parent_children_after / .gained_third_member (None on the
#       default build only where no adoption logging applies --
#       adoption events DO carry real values post-change, checked
#       separately as pure-additive), and
#   (3) config.json's new lever_basis/lever_suff keys (False).
# Everything else -- every other event line, ontology.json, truth
# files, sidecars -- must be BYTE-IDENTICAL.
# Usage: PYTHONHASHSEED=0 python3 twin-compare.py PRE_DIR POST_DIR
import json
import sys

ADDITIVE_FIELDS = {
    "challenge_died": {"channel_mark"},
    "adoption": {"parent_children_after", "gained_third_member"},
}
# Fields whose post-change value may be non-default (pure logging of
# quantities the pre build did not record).
LOGGED_FIELDS = {"adoption": {"parent_children_after",
                              "gained_third_member"}}

pre_dir, post_dir = sys.argv[1], sys.argv[2]
fails = 0


def fail(msg):
    global fails
    fails += 1
    print("FAIL: " + msg)


# ---- events.jsonl ----
pre = [json.loads(x) for x in open(pre_dir + "/events.jsonl")]
post = [json.loads(x) for x in open(post_dir + "/events.jsonl")]
new_lines = [e for e in post if e["ev"] == "coact_set"]
post_rest = [e for e in post if e["ev"] != "coact_set"]
if len(pre) != len(post_rest):
    fail("event count mismatch after removing coact_set: %d vs %d"
         % (len(pre), len(post_rest)))
n_field_diffs = 0
for i, (a, b) in enumerate(zip(pre, post_rest)):
    if a == b:
        continue
    add = ADDITIVE_FIELDS.get(b.get("ev"), set())
    logged = LOGGED_FIELDS.get(b.get("ev"), set())
    extra = set(b) - set(a)
    if extra - add:
        fail("line %d (%s): unexpected new fields %s"
             % (i, b.get("ev"), sorted(extra - add)))
        continue
    stripped = {k: v for k, v in b.items() if k not in add}
    if stripped != a:
        fail("line %d (%s): non-additive difference" % (i, b.get("ev")))
        continue
    for k in extra:
        if k not in logged and b[k] is not None:
            fail("line %d (%s): additive field %s non-default (%r)"
                 % (i, b.get("ev"), k, b[k]))
    n_field_diffs += 1
print("events: %d pre lines, %d new coact_set lines, %d lines with "
      "additive-field-only diffs" % (len(pre), len(new_lines),
                                     n_field_diffs))
sizes = [len(e["member_ids"]) for e in new_lines]
if new_lines and min(sizes) < 3:
    fail("coact_set with fewer than 3 members")
print("coact_set sizes: min=%s max=%s"
      % (min(sizes) if sizes else None, max(sizes) if sizes else None))

# ---- byte-identical artifacts ----
for f in ("ontology.json", "truth.jsonl", "truth_sidecar.jsonl",
          "regime.jsonl", "duplicates.jsonl", "pair_oracle.json",
          "hierarchy_truth.json"):
    a = open(pre_dir + "/" + f, "rb").read()
    b = open(post_dir + "/" + f, "rb").read()
    tag = "IDENTICAL" if a == b else "DIFFERS"
    if a != b:
        fail(f + " not byte-identical")
    print("%s: %s (%d bytes)" % (f, tag, len(b)))

# ---- config.json: only the new default-valued lever keys ----
ca = json.load(open(pre_dir + "/config.json"))
cb = json.load(open(post_dir + "/config.json"))
la, lb = ca["learner"], cb["learner"]
extra = set(lb) - set(la)
if extra != {"lever_basis", "lever_suff"}:
    fail("config learner keys unexpected: %s" % sorted(extra))
if any(lb[k] for k in extra):
    fail("config lever keys not default-off")
lb2 = {k: v for k, v in lb.items() if k not in extra}
if lb2 != la or {k: v for k, v in ca.items() if k != "learner"} != \
        {k: v for k, v in cb.items() if k != "learner"}:
    fail("config.json non-additive difference")
print("config.json: additive lever keys only (%s)" % sorted(extra))

print("twin-compare: %d failure(s)" % fails)
sys.exit(1 if fails else 0)
