# Tex-Consistency Gate -- Round 8 (focused: D5 dedup arms)

2026-08-02. Adversarial gate, round 8. Scope (per the round-8 mission):
(1) are BOTH dedup arms faithful readings of spec 6.1 R4(b)'s sentence;
(2) does the switch change anything else (diff-level review + independent
byte-identity re-verification of the per-bucket smokes vs the round-7
build); (3) no invention (author directive 5). This is a FOCUSED gate:
the full-primitive re-verification of the round-7 gate
(audits/tex-gate-round7.md) is inherited for everything the round-8
delta does not touch. All checksums and event counts below were
re-derived by this gate from the artifacts, not taken from the switch
engineer's records. ASCII only.

BUILD UNDER GATE: src/ with round-8 delta = exactly three files,
interfaces.py (mtime 18:29:11), learner.py (18:29:37), harness.py
(18:29:52); every other src file predates the round-7 gate (16:21).
The arm runs (r8-pb-*, r8-strict-*, launched 18:30-18:33) and probes
(18:33-18:34) all ran on this build; no src edit after 18:29:52. Any
later src/ change re-opens this gate.

VERDICT: PASS. Both arms are faithful readings of the same spec
sentence; the switch is empirically inert outside the R4(b) behavioral
dedup bookkeeping; nothing new is invented. Two minor bookkeeping notes
(R8-G8-1/2, non-blocking) below. The round-8 seed-matrix launches are
cleared on this build.

----------------------------------------------------------------------
## 1. Both arms vs the spec sentence (mission item 1)
----------------------------------------------------------------------

THE SENTENCE (architecture-spec.md, Section 6.1 "EVIDENCE EVENTS,
PER-ENCOUNTER DEDUPLICATED", lines 1101-1106):

  "(a) the first binding of each feature/relationship type per
  encounter; (b) for behavior, the first resolution of each transform
  type per encounter, plus at most one further increment per type when
  the outcome CHANGES to a delta bucket not already scored this
  encounter."

The ambiguity is the scope of "at most one further increment per
type": does it bind per ENCOUNTER (strict) or per qualifying CHANGE
EVENT (per-bucket)? Both parses are grammatically available:

- STRICT: "[per encounter,] at most one further increment per type,
  [spent] when the outcome changes to a not-already-scored bucket."
  Cap = 2 increments per type per encounter (first resolution + one
  change increment).
- PER-BUCKET: "at most one further increment per type [each time]
  the outcome changes to a delta bucket not already scored this
  encounter." One increment per distinct (type, bucket), bounded by
  the number of buckets.

Neither parse is excluded by the surrounding text: the dwell guarantee
("a known dog rolling in the grass for five salience ticks moves the
monitor once") holds under both (dwell never scores in either arm),
and "distinct surprises (flee, hiss, claw) are distinct types and
still accumulate" is about types, not buckets. One mild lean noted
for the author: the phrase "not already scored" (plural bucket
bookkeeping) is more natural under the per-bucket parse -- under
strict, only the first-resolution bucket can ever be "already
scored" before the cap is spent. This is a lean, not a
disambiguation; the sentence remains genuinely two-readable, which is
exactly why D5 exists.

MAPPING TO CODE (learner.py _monitor_behavior_evidence, lines
679-732; read line by line):

- Shared machinery (both arms, unchanged from the round-7 gate-cleared
  build): first resolution of a type scores under key ("behavior",
  ttype) (line 712-713); a later resolution reaches the change branch
  only if bucket != behavior_last[ttype] AND bucket not in the scored
  set (lines 714-715); everything else is dwell (updates behavior_last
  only, returns, line 725-727). Bucket width = max(Delta_f, sigma_f)
  (IC-F1-4, the recorded fill for the spec's undefined bucket width --
  reused, not new). Bookkeeping (behavior_buckets, behavior_last)
  lives on the monitor and resets at re-arm with the R4 _scored set
  (monitors.py lines 79-90: "fresh commitment = fresh encounter
  dedup") -- the encounter boundary is identical in both arms.
- PER-BUCKET arm (dedup_per_bucket True, default): the change branch
  has no further gate; each change to an unscored bucket scores once
  under key ("behavior#<bucket>", ttype) and marks the bucket scored.
  This is bit-for-bit the round-7 R7-F-2 logic (confirmed empirically
  in Section 2). Faithful to the per-bucket parse: at most one
  increment per (type, bucket) per encounter.
- STRICT arm (dedup_per_bucket False): the change branch additionally
  requires len(scored) < 2 (line 716). Invariant verified in code:
  len(behavior_buckets[ttype]) equals increments spent this encounter,
  because exactly the two scoring paths (first resolution, change
  increment) add a bucket (line 731) and the dwell path never does.
  So after the first resolution (len 1) exactly ONE change increment
  can be spent (len 2), and every later resolution -- including
  changes to new buckets -- is dwell. Cap = 2 per type per encounter;
  the one extra increment is spent on the FIRST change to an unscored
  bucket. Faithful to the strict parse, and matches D5's own
  statement ("cap ~2 per type").

Edge cases checked: a return to the first-resolution bucket before
the cap is spent is dwell in both arms (bucket in scored); negative
buckets carry through the "#%d" key format unambiguously; within one
encounter no key collision is possible (the unscored-bucket condition
guarantees each change key is distinct, and ("behavior", ttype) is
only reachable when scored is None), so IdentityMonitor.update's
_scored dedup never silently drops a licensed increment.

FINDING: BOTH ARMS FAITHFUL. Neither arm adds semantics beyond its
parse of the sentence.

----------------------------------------------------------------------
## 2. The switch changes nothing else (mission item 2)
----------------------------------------------------------------------

(a) FLAG CENSUS (grep over src/, all files): config.dedup is read in
exactly three places -- interfaces.py:1221 (dataclass field, default
"per-bucket"), harness.py (CLI --dedup, choices restricted to the two
readings; config.json recording), learner.py:126 (sets
self.dedup_per_bucket once in __init__). self.dedup_per_bucket is
read at exactly ONE site: learner.py:716, inside
_monitor_behavior_evidence's change branch. No other module imports
or reads either flag; monitors.py is untouched (mtime 15:48, pre
round-7 gate).

(b) BYTE-IDENTITY, RE-VERIFIED BY THIS GATE (sha256, all three gyms
x all three artifacts): r7-{mule,mi,gc}-800-s1 (produced by the
round-7 gate-cleared build) == r8-base-* == r8-pb-* on events.jsonl,
ontology.json, AND truth.jsonl -- nine three-way matches, zero
mismatches. The load-bearing comparison is r7 vs r8-pb: the round-7
build's smokes are reproduced byte-for-byte by the edited build under
the default arm. The edit is decision-inert, dump-inert, and
gym-stream-inert when dedup="per-bucket".

(c) CONFIG DELTA: flattened diff of r7-mule-800-s1/config.json vs
r8-pb-mule-800-s1/config.json = exactly two added fields (top-level
dedup_mode, learner.dedup), nothing else changed. Both levels
recorded in every r8 run (r8-strict-* carry "strict" at both levels;
verified).

(d) STRICT-ARM FOOTPRINT IS CONFINED TO THE MONITOR CHANNEL:
- Determinism: r8-strict-* == its -det twin on all three artifacts,
  all three gyms (nine matches, re-verified).
- GC: strict events.jsonl and truth.jsonl are byte-identical to r7's
  (zero fires either arm); the ONLY ontology delta is three
  per-concept W_C values at magnitude 1e-6..1e-4 -- W_C is the spec
  6.5 rollup wealth, fed by monitor chain-end wealth, i.e. exactly
  the quantity the dedup reading is licensed to move. No edge, count,
  ledger, context, or transform field differs.
- Decision events (re-counted from events.jsonl): novelty_won and
  merge counts IDENTICAL between arms in every gym (mule 11/1, mi
  9/1, gc 11/4); the only deltas are monitor-channel and downstream
  of it (fires mule 4->1, mi 3->0, gc 0->0; re-arbitrations likewise;
  bifurcations mule 3->1, mi 1->0). Matches R8-C-2(c) exactly.
- Supply census (probe twins verified byte-identical to the strict
  headline smokes on events/ontology/truth, both gyms; probe script
  refuses to run without parent-env PYTHONHASHSEED=0 per BUG-16, and
  the launch script exports it): behavior events mule 30 vs 785, mi
  34 vs 850; max n_events 11 vs 99 (mule), 13 vs 144 (mi); strict
  supply flat across chain-length buckets (mule 5.5/4.7/5.4/5.6; mi
  5.5/3.9/7.9) vs growing under per-bucket -- the round-6
  frozen-supply signature restored, as D5 predicts for the strict
  reading. All numbers re-derived from the probe logs and R8-C-2
  confirmed accurate.

FINDING: the switch affects ONLY R4(b) behavioral dedup bookkeeping
and its licensed downstream consequences. No other behavior change
detected at diff level, artifact level, or event level.

----------------------------------------------------------------------
## 3. No invention (mission item 3, directive 5)
----------------------------------------------------------------------

- Both arms are candidate readings of ONE existing spec sentence; the
  strict cap of 2 comes from the sentence's own "first ... plus at
  most one further"; no new mechanism, no new structure, no tuned
  threshold. The bucket width reuses the already-recorded IC-F1-4
  fill (round-7 gate-cleared), not a new choice.
- The switch itself is config plumbing (CLI arg + dataclass field +
  one boolean condition), mirroring the gate-approved R6-C-1
  as-written/prototype pattern; choices restricted to the two
  readings; the mode is recorded in every dump at both levels so
  auditors never infer it from behavior.
- Recorded: implementation-choices.md Round 8 (R8-C-1 the arms,
  R8-C-2 the validation); author decision D5 (author-decision-sheet)
  states both readings and the round-8 both-arms plan; registry
  Round-7 closing note announces it. Consistent with the waiver
  process: R7-G-1 remains an OPEN author decision, and round 8
  supplies data for it rather than resolving it unilaterally --
  exactly what directive 5 requires.
- Prototype mechanisms: zero context_merge / detector-birth / scene
  events in any r8 run (config_mode "as-written" everywhere,
  verified in (c) above via config dumps; the arm smokes' event
  streams contain no prototype event kinds).

FINDING: NO INVENTION.

----------------------------------------------------------------------
## 4. Minor notes (non-blocking)
----------------------------------------------------------------------

R8-G8-1 (bookkeeping accuracy): R8-C-2(a) calls r8-base-* "pre-edit
reruns". Strictly true only for r8-base-mule: r8-base-mi and
r8-base-gc config.json already contain the learner.dedup field, which
proves their processes imported the POST-edit interfaces.py (edited
18:29:11 while the base sequence was running); their harness was
still pre-edit (no top-level dedup_mode). Harmless -- their outputs
are byte-identical to both the true pre-edit baseline (the r7 smokes)
and the post-edit default arm, so the inertness conclusion is
unaffected and is carried by r7 vs r8-pb regardless. The R8-C-2
wording should be corrected when convenient ("pre/mid-edit reruns" or
drop the base leg from the claim).

R8-G8-2 (process): the 800-tick arm smokes ran before this gate as
switch-validation evidence, matching prior-round practice
(remediation smokes as gate inputs). Acceptable for smokes; the
round-8 SEED MATRICES are what this gate clears, and they must launch
on this exact build (src mtimes 18:29:11-18:29:52).

----------------------------------------------------------------------
## 5. Verdict
----------------------------------------------------------------------

PASS. (1) Both dedup arms are faithful readings of spec 6.1 R4(b)'s
two-readable sentence, verified line-by-line against the quoted text;
(2) the switch is inert outside the R4(b) behavioral dedup channel,
verified by flag census, config diff, nine three-way byte-identity
checks against the round-7 build, strict determinism twins, probe
twins, and event-level deltas confined to the monitor channel; (3)
nothing invented -- both arms fill the same open sentence, recorded
in R8-C-1/2, with the ruling reserved to the author via D5. Round-8
both-arm seed-matrix launches CLEARED on this build; any src/ change
after 18:29:52 re-opens the gate.
