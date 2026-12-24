# gym-experiment/ -- FROZEN EVIDENCE RECORD

Read experiments/CLAUDE.md first for shared conventions.

**Do not modify anything in this directory.** It is the closed evidence
record of the first campaign, and the successor campaign (abstraction-experiment)
was forked from it with the standing instruction "NEVER modify
experiments/gym-experiment/ itself." Byte-identity between the two trees is
load-bearing: abstraction's architecture.md opens with a proof that its src/
started byte-faithful to this one. Editing here retroactively invalidates
that proof.

If you need to change behavior, fork it. If you need to answer a question,
read artifacts.

## What it tested

Ran 2026-07-31 to 08-02, 9 rounds. Claim: empirically prove or disprove that
the clean-room matching/acquisition/prediction architecture works -- from an
**empty ontology**, does the learner acquire Concepts and Contexts into an
ontology that stays stable over tens of thousands of steps and is actually
used to predict?

Four failure modes were declared in advance: collapse (everything one
Concept), explosion (creation rate never falls), prediction failure,
structural unusability. `analysis.py` prints explicit verdict lines for each,
plus BASELINE NOT BEATEN. Two hard baselines are required artifacts of every
run: appearance-only k-means over noiseless static features, and per-channel
persistence replay.

Scope was narrowed by author directive during the campaign: kind acquisition
(abstraction) is OUT of scope, and "NO INVENTION" -- mechanisms invented in
rounds 3-5 were reclassified as prototype evidence and barred from headline
runs.

## Verdict: MIXED

**Proven (compliant build):**
- Concept spine holds: no collapse, no explosion in every complete run;
  creation rates fall in every run; late-arriving novelty still acquired the
  tick it appears.
- Acquisition by reserved-mass comparison: mule re-encounter recall at 20k
  is perfectly clean, **0/155 novelty wins**.
- Prediction beats channel-matched persistence at 20k on GridCreatures seeds
  1-3 and Mule-insight; stored (Concept,Context) transforms carry 93-100% of
  resolved emissions late in training.
- The **no-tuned-thresholds** claim survived all nine rounds.

**Failed:**
- **Kind-level recovery loses to trivial k-means, 4/4 seeds**: ARI 0.190-0.363
  vs 0.558-0.592. Round 9 anatomy: merges collapse because the merge backstop
  refuses consolidation -- transform evidence is anti-pooling in ~96.5% of
  same-kind refused tests on GC and was the sole deciding term at the pivot.
- **Context tier DISPROVEN on the author's own directive-6 criterion**:
  pooled day/night contexts cost 0.17-0.31 absolute night-motion prediction
  success, stable to 50k. The phase-independent patroller control loses
  nothing (0.965-1.000), which is what makes it a real finding. Contexts also
  never consolidate: 33-44 contexts grow to 79 for 4 true labels, zero merges.
- Nothing consolidates transforms, timeline, or resampling-world concepts;
  wall cost is roughly quadratic (13.3x throughput decay at GC 50k);
  ObjectWorld never finished 20k in 3 hours.
- **Ruling #13 is NOT CERTIFIED and NOT REFUTED** -- the pooled premise and a
  separable behavioral signal never co-occur in any as-written world.

## The single most important thing to know: BUG-14

Sixteen implementation bugs were found and fixed before the architecture
itself could be judged. The deepest, **BUG-14 (identity monitors never
received behavioral evidence)**, was live for six rounds. It splits the
record in two: "[pre-fix]" results and the compliant build that all final
verdicts rest on.

**Every reserved-mass-derived number from before the round-5 ledger
remediation is quarantined as biased evidence.** Do not quote a number from
this tree without checking which side of the fix it falls on. Several other
round-8 claims were corrected or retired in round 9 (the near-spawn route
label, the T-7 age attribution, the mule-strict "PREDICTION OK" as an AN-3
artifact).

## Where things are

- `mission-brief.md` -- the claim, the declared failure modes, author
  directives (start here).
- `registry.md` -- status document and the blocked-route ledger.
- `architecture.md` -- the implementation plan and fidelity guardrails.
- `final-report.md` -- the verdict, with D1-D5 and F1-F14.
- `implementation-choices.md` -- ~6.5k lines of IC-n / R1-* .. R9-* deviation
  entries. The three that matter most, in the report's own ranking: the
  reserved-mass prior construction; **the entire merge apparatus, which is
  absent from the tex entirely**; and the monitor fillings.
- `audits/` -- independent adversarial re-derivations. These are the evidence;
  run-owner prose is not.
- `runs/` -- 509 run directories. Four still carry [old-clause] reports whose
  UNUSABILITY/PREDICTION rows are not comparable across clause versions.
- `src/` -- the flat learner. No hierarchy.py, shadow_monitors.py, sidecars.py,
  or kpi.py (those are abstraction-only).
- `tmp_*.py` / `tmp_*.sh` at top level -- one-off probes from specific rounds,
  named by round. Useful as worked examples of how to interrogate artifacts.

## Gyms

**GridCreatures** (discrete, 7 kinds incl. one gated to 60% of the run, 4
situation types on a day/night x terrain cycle, plus a phase-INDEPENDENT
patroller as control), **ObjectWorld** (continuous 2D, 13 kinds, 6 situation
types, a mimic kind identical in appearance, spawn/death -- an individual-
resampling world), **MuleYard** (12 immortal individuals; the glider kind
hides a 50/50 cw/ccw behavioral split under identical appearance -- the mule
among horses -- plus ~500-tick absences as the recall stress test),
**Mule-insight** (population 8 = attention 8, so nothing ever leaves the
attended set, isolating the monitor evidence channel).

Caution: the earlier description of Mule-insight as having "zero confounds"
was wrong and has been retracted -- in one seed hue alone separates the
sub-kinds.

## Implementation notes worth knowing before reading src/

- Matching score (`edges.py:198-223`, `matching.py:81-108`) implements the
  spec's exact G_e and O_e, including the identity form of the absent term,
  real provenance weights w_e, real correlation weights, the Student-t
  predictive, and the beta floor. `edges.py` carries a self-test reproducing
  the spec's worked anchors (+4.67, -0.378, -0.182, -3.81, +10.77, +3.70).
- A Concept owns its own feature edges (`graph.py`, `Concept.feature_edges`,
  one ValueEdge per feature type with Beta counts folded to (2,1) at birth).
  There is no FeatureGroup class -- "FeatureGroup" is the incoming token.
  `InstanceRecord` (FIFO cap 64) is used only by merge, re-arbitration,
  bifurcation, and journal rollback.
  **This is now a known theory deviation**: the author ruled 2026-08-07 that
  Concepts must not have Feature edges. See gap 0 in experiments/CLAUDE.md.
- `p_new = (N1+1)/(n+2)` is implemented exactly (`graph.py:580-582`), but the
  matcher normally uses a context-localized variant instead.
- Journal deferral is documented but **not implemented**: the ledger is fully
  eager, `Journal.pending_ledger_events` has zero callers, and `commit_episode`
  discards the list.
- `merge.apply_merge` copies transforms by dict key, so a merge can leave the
  survivor holding both rivals rather than pooling their counts (OD-5,
  knowingly left as is).

Plus the three cross-cutting gaps in experiments/CLAUDE.md: no encounter
boundary at the attendance site, no retrieval index, degenerate concept-tier
monitor mixture.

## Status

Closed. Blocked on author decisions D1-D5 and follow-ups F1-F14; the report's
own position is that further large runs are pointless until they are ruled.
One analysis defect (AN-2b, the power guard is ineffective at the margin;
correct guard needs n >= 7) is open and quarantined.
