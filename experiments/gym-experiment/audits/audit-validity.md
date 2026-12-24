# Adversarial Audit: Test Validity and Complexity

2026-07-31, validity auditor. Everything below was verified from run
artifacts and source, never from implementer claims. Probe script:
scratchpad probe_join.py (structural + value-level truth/event join,
individuals, separability); fresh determinism runs aud-gc-det-a/b and
aud-ow-det-a/b are in runs/.

VERDICT SUMMARY: the gridcreatures half of the experiment is a VALID,
sufficiently complex test and its results stand. The objectworld half is
INVALID AS REPORTED: all four objectworld runs are TRUNCATED at
3,161-3,793 of their requested 20,000-50,000 ticks, and analysis.py
scored the truncated logs against the full-length window grid, which
manufactured the "EXPLOSION: OK" verdicts. The run matrix circulated to
auditors is additionally mislabeled on 4 of 6 rows.

--------------------------------------------------------------------------
## 1. Run-matrix integrity: FAIL (mislabels + false "completed" claims)
--------------------------------------------------------------------------

Re-keyed every dir by its config.json (gym_name / gym_seed / ticks):

| dir | actual gym | seed | requested ticks | last event tick | status |
|---|---|---|---|---|---|
| objectworld-s1-t20000-... | objectworld | 1 | 20000 | 3163 | TRUNCATED, no report |
| objectworld-s2-t20000-... | objectworld | 2 | 20000 | 3587 | TRUNCATED |
| ow-20k-s3 | objectworld | 3 | 20000 | 3069 | TRUNCATED |
| objectworld-s4-t50000-... | objectworld | 4 | 50000 | 3794 | TRUNCATED |
| gridcreatures-s1-t20000-... | gridcreatures | 1 | 20000 | 20000 | COMPLETE |
| gridcreatures-s2-t20000-... | gridcreatures | 2 | 20000 | 5752 | TRUNCATED, no report |
| gridcreatures-s3-t20000-... | gridcreatures | 3 | 20000 | 20000 | COMPLETE |
| gridcreatures-s4-t50000-... | gridcreatures | 4 | 50000 | 50000 | COMPLETE |

The "completed run matrix" handed to auditors claims, e.g., that
objectworld-s4-t50000 is "gridcreatures, 20000 ticks, seed 2" and that
gridcreatures-s1 is "objectworld seed 3". The verdict strings do belong
to the dirs they are attached to (spot-checked against each report.md),
but the gym/seed/ticks metadata is scrambled and the word "completed" is
false for every objectworld row. Only three runs completed:
gridcreatures seeds 1 and 3 at 20k and seed 4 at 50k. No objectworld run
has an ontology.json (the dump happens at completion).

Why the objectworld runs died: wall-clock collapse. timing.jsonl for
objectworld-s2: 20.62 -> 2.69 -> 0.94 ticks/sec over the first three
1000-tick windows, tracking concept count (~1300 by tick 3500) under the
IC-5 reference full scan. ~16 hours would not have finished window 5.
The runs were still creating concepts when they were cut off.

--------------------------------------------------------------------------
## 2. Analysis truncation-blindness: the OW verdicts are artifacts
--------------------------------------------------------------------------

src/analysis.py line 594 builds the window grid from config["ticks"]
(20 windows for a "20k" run), and every window with no events reads as
zero activity. For objectworld-s2 the real per-window concept creation
was [188, 367, 532, 259(in 586 ticks), then nothing because the run was
dead]. The EXPLOSION detector compared "last window 0" against
"first-quarter mean 269.2" and printed OK. The true trend at time of
death was RISING (188 -> 367 -> 532; window 4's 259 in 586 ticks is a
~442/1000 rate). The same empty-window artifact underlies the
"PREDICTION FAILURE: INSUFFICIENT DATA (no resolved predictions in final
quarter)" lines -- the final quarter of the grid contains no run at all.

CONSEQUENCE: every verdict line for the three analyzed objectworld runs
is void. This is an IG-3-class defect (silent metric corruption via a
harness/analysis seam), now in the window-grid join rather than the tick
join. analysis.py must derive coverage from the last observed event tick,
flag any shortfall vs config, and refuse to emit trend verdicts (rate
clauses, final-quarter clauses) for uncovered windows.

--------------------------------------------------------------------------
## 3. Ground-truth join correctness (IG-3 recheck): PASS
--------------------------------------------------------------------------

Independent probe, two levels, on objectworld-s2 and gridcreatures-s1:

- Structural: per tick, the token_idx set of per-token verdict events
  (match_committed + novelty_won) must equal {0..n-1} for n = the truth
  line's token count. Result: 0 mismatched ticks out of 3586 (OW) and
  20000 (GC).
- Value-level: each prediction_resolved observed_delta at tick t+1 was
  compared against the truth delta (true_next - true) of the object the
  chain was bound to at tick t, tolerance 8*sqrt(2)*sigma_f plus any
  declared quantization step. Result: 23 violations / 85,212 checks (OW,
  0.03%) and 5 / 60,966 (GC, 0.008%). The residuals are tracker identity
  swaps (e.g. GC speed observed ~0.16 vs true -1.41 on a fuzzit swap)
  and GC night-hue (night noise 0.04 vs registry day floor 0.02, a
  declared GC-1 stress), not misalignment. A one-tick join error would
  fail these checks at high rate on every moving channel.

The IG-E fix (truth stamped with the learner's own tick) is sound.

--------------------------------------------------------------------------
## 4. Ground-truth leakage: PASS
--------------------------------------------------------------------------

- gym_api.strip_and_shuffle is the only LearnerScene constructor; it
  passes features dicts, index-remapped relations, and valence only.
  object_id, kind, occlusion_level, context_label, events, lineage,
  true_state never cross. Token order is re-shuffled per tick with the
  seeded harness RNG, so position cannot carry identity.
- Grep of all learner modules (learner, matching, scene, edges, graph,
  journal, contexts, acquisition, prediction, monitors, merge,
  background): no import of src.gyms/harness/analysis/gym_api; the only
  ".kind" occurrences are Interpretation.kind (track/concept/novelty).
  Confirms the integrator's firewall claim independently.

--------------------------------------------------------------------------
## 5. Gym complexity: REAL for both gyms (critic rule O3 passes)
--------------------------------------------------------------------------

- ObjectWorld (12 kinds, 278 distinct individuals in the s2 span):
  appearance k-means baseline purity 0.355, ARI 0.099 -- nowhere near
  1.0; the appearance task is genuinely hard because per-individual
  trait draws spread individuals of one kind by 1.3-8.3 sigma_f per
  channel (measured: grazer size sd = 8.3 sigma_f, pebble color_r 2.1
  sigma_f). Between-kind mean separation min 10.7 sigma (the deliberate
  grazer/mimic twin pair), next 24.8. Not too easy, not degenerate.
- GridCreatures (7 kinds, 5559 individuals incl. 5258 respawning grass):
  k-means baseline purity 0.877, ARI 0.581 -- moderate, not ~1.0.
  Token mix fuzzit 63%, skit 17%, grass 8%, others 0.4-6%: skewed but
  all kinds attended. Quantization stress on 7 channels is declared
  machine-readably (GC-1) and per-channel reported in report.md
  (verified), so waived channels cannot silently dominate.
- CAVEAT: ObjectWorld's late-novelty stress (OW-2 spinner gate at
  0.6 * total_ticks = tick 12000+) was NEVER REACHED by any run; that
  element of the design is untested.

--------------------------------------------------------------------------
## 6. Determinism: PASS for gridcreatures, PARTIAL for objectworld
--------------------------------------------------------------------------

Fresh 300-tick pairs under DIFFERENT PYTHONHASHSEED values:
- gridcreatures seed 3: events.jsonl and truth.jsonl byte-identical.
- objectworld seed 2: truth identical; events differ on 2 / 8612 lines,
  last-ulp float noise in logged scores (e.g. ...366 vs ...364) from
  summation-order under string-hash randomization -- exactly what the
  prep pass admitted, where it also recorded downstream tie-break flips
  in the tracking diagnostic at smoke scale. No decision flipped in my
  300-tick pair, but near-ties can flip over long runs. The harness does
  not pin PYTHONHASHSEED, so the mission's "runs must be reproducible"
  holds for OW only under a pinned hash seed. Minor defect; fix is one
  line of environment pinning or ordered summation.

--------------------------------------------------------------------------
## 7. Verification rule threshold-free (IC-2): PASS
--------------------------------------------------------------------------

src/prediction.py resolve(): confirmed = llr > 0.0, where llr = used
transform's Student-t log-density minus background.log_p0_delta (Uniform
over 2*R_f, endowment-derived). No tuned tolerance. analysis.py's
_persistence_confirm replays the identical rule with the founded
persistence density (IC-29). gym_api.py bans gym-side tolerances as
contract text. One noted asymmetry: the harness baseline scores
NOISELESS truth deltas while the learner scores noisy observed deltas
under the same densities; this flatters the baseline, i.e. it is
conservative against the learner -- acceptable, but it should be kept in
mind when a moving channel reads marginally "below baseline" (e.g.
gridcreatures-s4's 'light').

--------------------------------------------------------------------------
## 8. Do 20k-50k ticks constitute "tens of thousands ... stable"?
--------------------------------------------------------------------------

- GridCreatures: YES as a test. 20k/20k/50k completed; s4's per-window
  concept creation decays to a trickle (0-3 per window, one creation in
  window 49/50), candidates scored grow 17 -> 37 over 50k (linear in the
  ~31 concepts, not explosive). The duration is adequate to support the
  stability claims made about this gym.
- ObjectWorld: NO. Max 3,794 ticks ever executed. No 20k claim of any
  kind -- stability, prediction, usability -- can be made for this gym.
  Worse, the reason is itself evidence: matching cost (full scan over a
  concept population still growing at >250/1000 ticks) drove throughput
  to ~1 tick/sec. Under IC-5 the full scan is a declared reference
  implementation and sublinearity is out of scope, so the WALL-CLOCK
  death is attributable to the IC-5 choice; but the CONCEPT-POPULATION
  growth that makes any scan expensive is the architecture-level signal
  (Section 9).

--------------------------------------------------------------------------
## 9. RULING on OD-1: the explosion denominator
--------------------------------------------------------------------------

Question: with reification/abstraction staged out (IC-13/IC-14), is
"final concepts vs 5x true kinds" a fair explosion criterion, and is the
current analysis.py verdict fair?

RULING:
(a) The kind-count denominator is UNFAIR to the architecture as built.
    The theory's own account (individuals are maximally specific
    concepts; kinds arise only by abstraction over them) makes one
    concept per attended individual the CORRECT terminal state of a
    build with no abstraction tier. Judging that build against
    5 x true_kinds penalizes machinery deliberately excluded from the
    test. The fair count denominator is the number of DISTINCT
    INDIVIDUALS ATTENDED over the run (harness-observable from
    truth.jsonl object_id), with true kinds reported alongside as the
    eventual abstraction target, not as the pass line.
(b) The mission's RATE clause (creation rate falls over time) is
    denominator-free and remains fully fair; it is the primary
    explosion test for an abstraction-free build.
(c) The CURRENT analysis.py verdict is unfair in BOTH directions and
    should be replaced: the count clause uses the wrong denominator
    (5 x kinds), and the rate clause ("last single window >= first
    quarter mean") is defeated by empty windows -- on the truncated OW
    runs it read dead air as "rate fell to 0" and printed OK. The rate
    clause must use last-QUARTER mean over NONEMPTY windows and must
    require full run coverage.
(d) Applying the fair criterion to the data: OD-1's per-individual
    defense does NOT rescue ObjectWorld. In objectworld-s2, 1,346
    concepts were created for 278 distinct individuals by tick 3,586 --
    mean 4.8 concepts per individual (median 2, max 42), with 636
    concepts (47%) holding exactly one binding, and the creation rate
    RISING at run death. Fragmentation is ~5x beyond the individual
    tier, which no staging argument explains. Candidate causes
    (occlusion-heavy first observations founding throwaway concepts;
    novelty-prior dynamics under high individual turnover) need a
    dedicated implementation-vs-architecture audit BEFORE any
    architecture verdict, per the mission's "fix bugs first" rule.
    GridCreatures passes explosion under either denominator (23-31
    concepts vs 7 kinds and 5,559 individuals) -- and note it shows the
    matcher CAN generalize across interchangeable individuals (5,258
    grass individuals -> a handful of concepts) when within-kind spread
    is tight, so per-individual fragmentation is a function of the
    world's individuation scale, exactly as the theory predicts.

--------------------------------------------------------------------------
## 10. Other observations
--------------------------------------------------------------------------

- gridcreatures-s1: matrix/report say "final concepts 23" but
  ontology.json holds 25 concept records. Live tick_summary count vs
  dump including absorbed/alias nodes -- harmless but the report should
  say which it counts.
- UNUSABILITY's "mean candidates scored growing" clause fires on OW as
  a direct restatement of concept growth (IC-5 makes candidates == N).
  That is redundant with EXPLOSION rather than an independent
  structural-unusability signal; fast-path hit rate would be the
  non-redundant metric per IC-5's own note.
- The three GC "BASELINE NOT BEATEN: FAIL" verdicts are computed from a
  valid test and stand as genuine evidence (learner cumulative ARI
  0.175-0.319 vs k-means 0.581-0.592). Cumulative ARI includes the
  early learning period, which understates late-run matching somewhat,
  but the detector's choice of ARI over purity is sound (purity 0.995
  with 710 clusters, as in OW, shows why purity alone is gameable).

--------------------------------------------------------------------------
## 11. Required next steps (validity lens)
--------------------------------------------------------------------------

1. Fix analysis.py truncation-blindness: derive coverage from the last
   event tick, print it on every verdict line, and emit no trend verdict
   over uncovered windows. Re-issue reports for all truncated runs with
   verdicts marked RUN INCOMPLETE.
2. Correct the run registry/matrix from config.json; never label a run
   completed without last_event_tick == config ticks; record truncation
   in registry.md against family F0.
3. Make ObjectWorld executable to 20k before judging it: either the
   IC-5 stage-6 positive-set index (validated decision-identical on
   sampled ticks) or a profiled full-scan speedup; rerun seeds 1-4.
   Until then the mission's OW questions are simply UNANSWERED.
4. Replace the explosion verdict per Section 9: dual denominator
   (distinct individuals attended as pass line, kinds as reference) +
   last-quarter nonempty-window rate clause.
5. Pin PYTHONHASHSEED (or fix summation order) in the harness for
   objectworld reproducibility.
6. Open a dedicated audit on OW over-fragmentation beyond individuals
   (636 single-binding concepts, 4.8x individuals) to classify it
   implementation defect vs architecture defect before any theory-level
   conclusion is drawn from ObjectWorld.
