"""R5-R1 probe: per-candidate, per-family decomposition of the context
argmax on chosen ticks of a GC replay (seed 2), to attribute the
night-context soft re-lock. Monkey-patch recorder; deterministic replay.

Usage: python3 tmp_r5r1_argmax_probe.py <tick1> <tick2> ...
"""

import json
import sys

sys.path.insert(0, ".")

PROBE_TICKS = set(int(a) for a in sys.argv[1:]) or {1310, 1320, 1330}

import src.contexts as C

orig_prior = C.ContextMatcher._prior
orig_wc = C.ContextMatcher._w_count
orig_rel = C.ContextMatcher._relation_terms
orig_scene = C.ContextMatcher._scene_terms

CUR_TICK = [0]
ROWS = []          # (tick, kid, family, value)
CUR_KID = [None]


def rec(family, val):
    if CUR_TICK[0] in PROBE_TICKS and CUR_KID[0] is not None:
        ROWS.append((CUR_TICK[0], CUR_KID[0], family, val))
    return val


def p_prior(self, context_id, p_new_prev):
    CUR_KID[0] = context_id
    return rec("prior", orig_prior(self, context_id, p_new_prev))


def p_wc(self, context, cid, k):
    return rec("mult", orig_wc(self, context, cid, k))


def p_rel(self, context, obs_rel, counts):
    CUR_KID[0] = context.context_id
    return rec("relations", orig_rel(self, context, obs_rel, counts))


def p_scene(self, context, sv, sd):
    CUR_KID[0] = context.context_id
    return rec("scene", orig_scene(self, context, sv, sd))


C.ContextMatcher._prior = p_prior
C.ContextMatcher._w_count = p_wc
C.ContextMatcher._relation_terms = p_rel
C.ContextMatcher._scene_terms = p_scene

import src.learner as L

orig_tick = L.Learner.tick


def p_tick(self, scene):
    CUR_TICK[0] = self._tick_no + 1
    return orig_tick(self, scene)


L.Learner.tick = p_tick

from src.harness import main

main(["--gym", "gridcreatures", "--ticks", str(max(PROBE_TICKS) + 1),
      "--seed", "2", "--run-id", "probe-argmax-tmp",
      "--runs-dir", "/tmp/claude-1000/-home-apowers-Projects-emergent-"
                    "concepts-paper/beac6bf9-0a9d-46c5-a5f1-274e6c2e0b8e/"
                    "scratchpad/probe-runs"])

from collections import defaultdict

by = defaultdict(lambda: defaultdict(float))
for tick, kid, fam, val in ROWS:
    by[(tick, kid)][fam] += val
for (tick, kid) in sorted(by):
    fams = by[(tick, kid)]
    total = sum(fams.values())
    print("tick %4d ctx %2d total %+9.2f | %s"
          % (tick, kid, total,
             "  ".join("%s %+8.2f" % (f, fams[f])
                       for f in ("prior", "mult", "relations", "scene"))))
