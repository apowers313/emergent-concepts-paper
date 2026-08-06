# TRACK-2 default-build twin proof (R-2 devolve-twin pattern): the
# TRK2 changes (contexts.argmax_context extra returns, TRK2-LOG-1
# additive fields on context_acquired, the flag-gated TRK2-FILL-1
# floor) must leave the DEFAULT build behavior-identical. Compare
# events.jsonl of the pre-change artifact (w3fix-supplyproven-t2000-
# s1-roff, R8 fixed build) against a fresh default-flag rerun; the ONLY
# allowed difference is the TRK2-LOG-1 additive fields on
# context_acquired lines. Also compare ontology.json and truth.jsonl
# byte-identically.

import json
import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
PRE = os.path.join(BASE, "w3fix-supplyproven-t2000-s1-roff")
POST = os.path.join(BASE, "track2-twin-sp2000-s1-default")
ADDITIVE = {"score_novelty", "incumbent_id", "incumbent_score",
            "incumbent_evidence", "best_existing_id",
            "best_existing_score"}


def main():
    fails = 0
    with open(os.path.join(PRE, "events.jsonl")) as f:
        pre_lines = f.readlines()
    with open(os.path.join(POST, "events.jsonl")) as f:
        post_lines = f.readlines()
    if len(pre_lines) != len(post_lines):
        print("FAIL line count %d vs %d" % (len(pre_lines),
                                            len(post_lines)))
        return 1
    n_diff = n_ctx = 0
    for i, (a, b) in enumerate(zip(pre_lines, post_lines)):
        if a == b:
            continue
        n_diff += 1
        ra, rb = json.loads(a), json.loads(b)
        if ra.get("ev") != "context_acquired" or \
           rb.get("ev") != "context_acquired":
            print("FAIL line %d: non-context_acquired diff (%s vs %s)"
                  % (i + 1, ra.get("ev"), rb.get("ev")))
            fails += 1
            continue
        n_ctx += 1
        extra = set(rb) - set(ra)
        if extra - ADDITIVE:
            print("FAIL line %d: unexpected new fields %s"
                  % (i + 1, sorted(extra - ADDITIVE)))
            fails += 1
        stripped = {k: v for k, v in rb.items() if k not in ADDITIVE}
        if stripped != ra:
            print("FAIL line %d: shared fields differ" % (i + 1))
            fails += 1
    print("events.jsonl: %d lines, %d differing, %d of them "
          "context_acquired additive-only" % (len(pre_lines), n_diff,
                                              n_ctx))
    for fn in ("ontology.json", "truth.jsonl"):
        wa = open(os.path.join(PRE, fn), "rb").read()
        wb = open(os.path.join(POST, fn), "rb").read()
        if wa == wb:
            print("%s: byte-identical" % fn)
        else:
            print("FAIL %s: differs" % fn)
            fails += 1
    print("TWIN %s: %d failures" % ("PASS" if fails == 0 else "FAIL",
                                    fails))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
