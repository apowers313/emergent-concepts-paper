"""Round-3 BUG-7 probe: run ObjectWorld standalone and verify
(a) no emitted attended token ever has zero present features,
(b) count how many selected views were filtered (evidence-free),
(c) relation indices always point into the emitted token list.
ASCII only. Run from tmp/gym-experiment: python3 tmp_r3_bug7_probe.py
"""

import sys

from src.gyms.objectworld import ObjectWorldGym

N_TICKS = 3000
SEED = 3

gym = ObjectWorldGym(total_ticks=N_TICKS)

# Count evidence-free selections by wrapping _emit_features: it is
# still called once per SELECTED object (filtering happens after), so
# zero-feature returns = filtered tokens.
orig_emit = ObjectWorldGym._emit_features
counts = {"calls": 0, "zero": 0}


def patched(self, o, occl, contact_oids):
    feats, pm = orig_emit(self, o, occl, contact_oids)
    counts["calls"] += 1
    if not feats:
        counts["zero"] += 1
    return feats, pm


ObjectWorldGym._emit_features = patched

scene = gym.reset(seed=SEED)
emitted_tokens = 0
min_tokens = 99
bad_empty = 0
bad_rel = 0
for tick in range(N_TICKS):
    n = len(scene.objects)
    emitted_tokens += n
    min_tokens = min(min_tokens, n)
    for ob in scene.objects:
        if len(ob.features) == 0:
            bad_empty += 1
    for r in scene.relations:
        if not (0 <= r.i < n and 0 <= r.j < n and r.i < r.j):
            bad_rel += 1
    scene = gym.step(None)

print("ticks:", N_TICKS)
print("selected views (emit calls):", counts["calls"])
print("evidence-free views filtered:", counts["zero"],
      "(%.2f%% of selections)" % (100.0 * counts["zero"]
                                  / max(counts["calls"], 1)))
print("emitted tokens:", emitted_tokens,
      "(mean %.2f per tick, min %d)" % (emitted_tokens / N_TICKS,
                                        min_tokens))
print("emitted tokens with zero features:", bad_empty)
print("relation index violations:", bad_rel)
ok = bad_empty == 0 and bad_rel == 0 and counts["zero"] > 0
print("PROBE", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
