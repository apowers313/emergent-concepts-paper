# Round-3 BUG-6 sanity checks (fixer A): per-context prior localization.
# 1. Ledger invariants: sum_C a~_{C,X} == n~_X; exact global fallback at
#    n~_X = 0; normalization of the localized assignment prior;
#    merge re-accounting preserves the per-context sum.
# 2. Smoke: 300-tick in-process objectworld run completes and decisions
#    flow (novelty, matches, contexts).
# ASCII only.

import math
import sys

sys.path.insert(0, "/home/apowers/Projects/emergent-concepts-paper/tmp/gym-experiment")

from src.graph import AttendanceLedger

ok = True


def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name)
    ok = ok and cond


# ---- 1a. fallback exactness: context with no mass == global -----------
led = AttendanceLedger(rho_ret=0.99)
for sid in (1, 2, 3):
    led.on_created(sid)
for sid, ctx in ((1, 10), (2, 10), (3, 11), (1, 10), (1, 10)):
    led.on_first_binding(sid, ctx)

p_new, z = led.scan_state()
p_x, n_x, p_g, z_g = led.local_scan_state(999)  # unknown context
check("fallback: unknown context p_new|X == global p_new", p_x == p_new)
check("fallback: unknown context n_x == 0", n_x == 0.0)
for sid in (1, 2, 3):
    g = led.prior_weight_at(sid, p_new, z)
    l = led.local_prior_weight_at(sid, 999, p_x, n_x, p_new, z)
    check("fallback: local(%d) == global(%d) (%.12f vs %.12f)"
          % (sid, sid, l, g), abs(l - g) < 1e-12)

# ---- 1b. invariant: sum_C a~_{C,X} == n~_X ----------------------------
for cx in (10, 11):
    tot = sum(led._a_local(sid, cx) for sid in (1, 2, 3))
    ctx = led._contexts[cx]
    n_cx = led._decayed(ctx["n_raw"], ctx["n_stamp"])
    check("invariant: sum a_local == n_x in ctx %d (%.12f vs %.12f)"
          % (cx, tot, n_cx), abs(tot - n_cx) < 1e-9)

# ---- 1c. normalization of the localized prior -------------------------
p_x, n_x, p_g, z2 = led.local_scan_state(10)
mass = math.exp(math.log(p_x))  # novelty share
for sid in (1, 2, 3):
    mass += math.exp(led.local_prior_weight_at(sid, 10, p_x, n_x, p_g, z2))
check("normalization: novelty + sum local priors == 1 (%.12f)" % mass,
      abs(mass - 1.0) < 1e-9)

# ---- 1d. in-context recall beats out-of-context and global ------------
in_ctx = led.local_prior_weight_at(1, 10, p_x, n_x, p_g, z2)   # 3 events in 10
out_ctx = led.local_prior_weight_at(3, 10, p_x, n_x, p_g, z2)  # never in 10
check("in-context prior > out-of-context prior (%.3f > %.3f)"
      % (in_ctx, out_ctx), in_ctx > out_ctx)

# ---- 1e. merge re-accounting preserves the per-context sum ------------
led.merge_reaccount(1, 2)
for cx in (10, 11):
    tot = sum(led._a_local(sid, cx) for sid in (1, 2, 3))
    ctx = led._contexts[cx]
    n_cx = led._decayed(ctx["n_raw"], ctx["n_stamp"])
    check("merge: sum a_local == n_x in ctx %d (%.12f vs %.12f)"
          % (cx, tot, n_cx), abs(tot - n_cx) < 1e-9)
check("merge: absorbed's local mass gone", led._a_local(2, 10) == 0.0)

# ---- 2. smoke: 300-tick objectworld through the real harness ----------
import json  # noqa: E402
import shutil  # noqa: E402

from src.harness import main as harness_main  # noqa: E402

smoke_dir = ("/home/apowers/Projects/emergent-concepts-paper/tmp/"
             "gym-experiment/runs/r3-bug6-smoke300")
shutil.rmtree(smoke_dir, ignore_errors=True)
harness_main(["--gym", "objectworld", "--ticks", "300", "--seed", "9",
              "--run-id", "r3-bug6-smoke300"])

n_nov = n_match = n_ctx = 0
last_summary = None
for line in open(smoke_dir + "/events.jsonl"):
    e = json.loads(line)
    ev = e.get("ev")
    if ev == "novelty_won":
        n_nov += 1
    elif ev == "match_committed":
        n_match += 1
    elif ev == "context_acquired":
        n_ctx += 1
    elif ev == "tick_summary":
        last_summary = e
print("smoke: 300 ticks OK: novelty=%d matches=%d ctx_acq=%d "
      "final concepts=%s p_new=%.3f"
      % (n_nov, n_match, n_ctx,
         last_summary.get("n_concepts") if last_summary else "?",
         last_summary.get("p_new", -1.0) if last_summary else -1.0))
check("smoke: run completed 300 ticks",
      last_summary is not None and last_summary.get("tick") == 300)
check("smoke: matches committed", n_match > 0)
check("smoke: concepts acquired", n_nov > 0)

print("ALL PASS" if ok else "SOME FAILED")
sys.exit(0 if ok else 1)
