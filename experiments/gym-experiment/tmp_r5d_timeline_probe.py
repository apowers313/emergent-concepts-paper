"""Round 5 gate-remediation probe: re-derive the episodic-timeline
checks of tmp_r5_timeline_probe.py on the FIXED build (post R5-G-1
single-owner ledger accounting), runs r5d-tl-{gc,ow}-1500-s1 (+ -det).

Check A of the original probe (byte-identity vs the r5t pre-change
baseline) is NOT applicable across the ledger fix: the fix legitimately
moves p_new and therefore decisions. Its certification of the R2
provenance change stands for the build pair it was run on. Re-derived
here:
  B. derived-from-adjacency successor tallies == stored view;
  C. determinism: duplicate-seed ontology.json byte-identical;
  D. lossy reconstruction (GC, T=100): the tex l.205 property.

ASCII only. Reads dumps only; never re-runs the learner.
"""

import importlib.util
import os

_here = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location(
    "r5t_probe", os.path.join(_here, "tmp_r5_timeline_probe.py"))
r5t = importlib.util.module_from_spec(_spec)
# Loading runs only definitions (the module has a __main__ guard).
_spec.loader.exec_module(r5t)


def main():
    ok = True
    for gym, tl_id, det_id in (
            ("GC", "r5d-tl-gc-1500-s1", "r5d-tl-gc-1500-s1-det"),
            ("OW", "r5d-tl-ow-1500-s1", "r5d-tl-ow-1500-s1-det")):
        tl = r5t.load(tl_id)
        ok &= r5t.check_B(tl, gym)
        ok &= r5t.check_C(tl_id, det_id, gym)
        tld = tl["timeline"]
        n_ticks = 1500
        print("[%s] timeline: %d entries over %d ticks"
              " (compression %.1fx); reasons: %s"
              % (gym, tld["n_entries"], n_ticks,
                 n_ticks / max(tld["n_entries"], 1),
                 {r: sum(1 for e in tld["entries"] if e["reason"] == r)
                  for r in ("start", "context_transition",
                            "relationship_change", "rearbitration")}))
    r5t.check_D(r5t.load("r5d-tl-gc-1500-s1"), "r5d-tl-gc-1500-s1",
                "GC", T=100)
    print("OVERALL:", "PASS" if ok else "FAIL")


if __name__ == "__main__":
    main()
