# Round-7 Adversarial Audit -- Monitor Channel + Cost Attribution

2026-08-02. Auditor: adversarial, round 7. Scope: the three round-7 runs
(r7-mi-20k-s1, r7-mule-20k-s1, r7-gc-50k-s4-solo), verified from
artifacts, not from the runners' summaries. Probes:
tmp_r7_audit_verify.py (this audit's independent re-derivation; run with
PYTHONHASHSEED=0 exported in the parent env -- artifact reads only, no
learner replay, so BUG-16 does not bite either way), plus a re-run of
tmp_r6_mule_reencounter.py on r7-mule-20k-s1 (identical derivation to
the round-6 numbers). Governing rules: mission-brief AUTHOR DIRECTIVES
1-6 (directive 5 NO INVENTION -- this round only fixed spec-compliance
bugs and instrumentation); fix-first rule; F2 closure; OD-1
denominator. ASCII only.

Twin integrity verified by this audit (sha256): mi probe twin events
661c063254f1a0db == headline; mule probe twin events 3162c95b2d255161
== headline AND ontology b0ce24db1a645c9a == headline. The wealth
streams quoted below are therefore certified pure-logging twins of the
headline decision streams. All three runs carry config_mode
"as-written" at both config.json levels (verified); zero context_merge
/ context_rearbitration / scene / scene_delta events in any run
(verified in events.jsonl; GC solo grep count 0).

VERDICT SUMMARY (mission items 1-5)
- Item 1 (BUG-14 fix real): CONFIRMED in code and artifacts, with the
  dedup keys matching spec 6.1 R4(b) UNDER THE RECORDED R7-G-1 READING
  ONLY -- and this audit QUANTIFIES that conditionality: ~98% of the
  behavioral evidence supply flows through the per-bucket
  outcome-change keys the strict reading would forbid.
- Item 2 (ruling #13 NOW): the instrument is LIVE end-to-end for the
  first time (accumulation, fires, re-arbitrations, bifurcations,
  merges all observed). Certification: STILL NOT CERTIFIED, STILL NOT
  REFUTED. The remaining blocker is NOT only T-3: it is T-3 (primary)
  plus the unratified R7-G-1 reading plus a newly visible
  premise/signal disjunction across gyms and a merge-survival open
  question (T-6). Precise statement in Section 2.
- Item 3 (mule post-BUG-14): re-encounter novelty churn GONE (0/155 vs
  7/155); duplicate residue smaller and low-mass; pooled glider
  concepts now exist; ONE regression (speed below persistence).
- Item 4 (TF-7): ACCEPTED with scoping -- the wall-cost decay is
  architectural (unconsolidated cumulative structure); the
  family-level decomposition (which structure dominates) remains
  correlational and the transform-dominance sub-claim is NOT
  established.
- Item 5 (new defects): no new substantive code bug found. One MAJOR
  evidence-status finding (R7-A-1: every round-6 "PROVEN" verdict was
  measured on a non-spec-compliant build and GC s4 now fails 4
  verdicts on the compliant build), one new theory followup (T-6
  bifurcate-then-reabsorb churn), one bookkeeping defect (the MI rerun
  is recorded nowhere outside its run dir), minor faces itemized in
  Section 5.

----------------------------------------------------------------------
## 1. BUG-14 fix: real, spec-compliant, and heavily
##    conditional on R7-G-1 (mission item 1)
----------------------------------------------------------------------

CODE (learner.py _monitor_behavior_evidence ~672-714, monitors.py
IdentityMonitor ~60-125, read line by line): every resolved channel
with an observed delta whose semantic type has a transform on the
COMMITTED FrozenConceptView feeds tr.monitor.update with null =
monitors._transform_ratio on that committed view (the same function
6.3 re-arbitration scores with), alternatives = {"background": 0.0}.
Dedup keys: first resolution per type -> ("behavior", ttype); later
outcome scored ONLY if its bucket differs from the previous outcome's
bucket AND is unscored this encounter -> ("behavior#<bucket>", ttype);
dwell and returns to scored buckets hit the else branch and return
(rolling-dog anchor holds). Bucket bookkeeping lives on the monitor
and resets at re-arm with the R4 _scored set. Types with no committed
transform are skipped without spending a key (R7-F-3). This matches
R7-F-1..3 exactly and matches spec 6.1 R4(b) under the per-bucket
reading recorded as waiver candidate R7-G-1.

ARTIFACTS (probe-twin wealth streams, re-derived by this audit):
- Behavioral increments PRESENT: key-kind census mi {behavior 22802,
  feature 2125}; mule {behavior 44640, feature 4635, absence 258}
  (round 6: {feature 1754} only, all on birth ticks).
- ACCUMULATION ACROSS TICKS: monitors with events on >1 tick: mi
  249/265, mule 632/666 (round 6: 0).
- SUPPLY GROWS WITH CHAIN LENGTH: mi mean n_events by commit-length
  bucket 10.1 (len 1-9) -> 32.4 -> 77.6 -> 134.6 -> 175.0 (len 1000+,
  max 974); glider-chain corr(length, n_events) = 0.709 (n=117).
  Round 6: frozen 3-7 in every bucket. CONFIRMED against the runner's
  numbers (small differences from bucket-edge choices only).

THE R7-G-1 CONDITIONALITY, QUANTIFIED (new in this audit): splitting
the behavior keys by species shows first-resolution ("behavior", t)
events are mi 402 / mule 873, versus bucket-change ("behavior#k", t)
events mi 22,400 / mule 43,767. I.e. ~98% of the entire post-fix
monitor supply -- and therefore the 56 mi fires, 12 bifurcations, and
every A-4/ruling-#13 statement below -- flows through the per-bucket
reading of R4(b) that the author has not ratified. Under the strict
reading (max 2 increments/type/encounter) the supply reverts to the
same order as round 6's frozen regime and the fires almost certainly
vanish. R7-G-1 is not a footnote; it is the load-bearing hypothesis of
the round. It must go to the author as a decision item.

----------------------------------------------------------------------
## 2. Ruling #13, the verdict NOW (mission item 2)
----------------------------------------------------------------------

### 2a. With supply unfrozen, do monitors on behaviorally-split chains
### accumulate and fire? YES.

r7-mi-20k-s1, re-derived: 56 monitor_fired -> 56 rearbitration
(17 retain / 27 reassign / 12 bifurcate), 11 merges, 39 of 117 glider
chains crossed the unlowered boundary 6.908 at some point (max W
+9.013); fires front-loaded (windows 0-4: 5/14/7/13/1, sparse after)
and the UNUSABILITY clause correctly reads them as falling. The
machinery downstream of firing is live for the first time in any
20k run: bifurcations materialize shadows, reassigns move chains,
merges re-absorb children. BUG-14's first-order consequence is cured.

### 2b. Certification status, precisely

STILL NOT CERTIFIED, STILL NOT REFUTED. What certification requires
(ruling #13): a POOLED concept whose hidden sub-kinds only behavior
separates, split correctly by monitor-driven bifurcation. What the
artifacts show:

(i) THE PREMISE STILL NEVER FORMS IN THE INSTRUMENT GYM. MI novelty
ticks: [1 x8, 17] -- 8 per-individual concepts at tick 1 (the 9th
merged back at t17). Every LIVE concept at dump has top-individual
share 1.000 (this audit's census); final state = 10 live concepts for
8 individuals, every one sub-kind pure. The one genuinely mixed
concept the run ever held (c2: 6,660 ccw + 2,401 cw commits) did NOT
come from pooled acquisition -- it was born as cw#0's home, drained of
its cw chains by two bifurcations (c13 absorbed back, c16 survived
with 17,322 cw commits), then colonized by ccw#2's chains through
seven monitor-driven REASSIGNMENTS (ticks 3276-16885), and finally
absorbed into the ccw concept 8 at t17000. The end state is clean, but
it is per-individual, and T-3 stands.

(ii) THE PREMISE AND THE SIGNAL NEVER CO-OCCUR (new, sharper form of
T-3): post-fix mule now PARTIALLY FORMS the pooled premise -- five
live glider concepts each span cw AND ccw individuals (2, 4, 5, 12,
16; re-derived: e.g. c4 serves 2 cw + 2 ccw individuals, 25,367
commits) -- but mule's curl is per-tick ambiguous BY DESIGN, so no
behavioral signal exists there to split them with. MI has the clean
curl signal but individuates from tick 1, so nothing pooled exists to
split. As written, no available run supplies premise AND signal
simultaneously; the certification scenario remains structurally
out of reach without either abstraction-tier pooling (out of scope,
A-6/F2) or an author-ruled route by which simultaneous same-kind
first encounters pool (the F-A refusal face).

(iii) EVERYTHING IS CONDITIONAL ON R7-G-1 (Section 1). If the author
rules the strict R4(b) reading, round 7's "supply unfrozen" reverts to
starvation and the T-2/A-4 verdict returns to the round-6 state.

(iv) NEW OPEN QUESTION -- WOULD A TRUE SUB-KIND CHILD SURVIVE? 9 of 12
MI bifurcation children were merge-absorbed, most at the NEXT 500-tick
episode boundary, two (c14, c18) with Lambda IDENTICALLY 0.0 -- they
held zero folded instance records at merge time (records fold at chain
end; a child born mid-chain from live chains has nothing to defend
itself with when the 8.3 sweep arrives, and Lambda over an empty
record set cancels to 0 < theta_m). The others were absorbed with
Lambda -2 to -83: the 6.3 re-arbitration said SPLIT while the 8.3
merge test said INDISTINGUISHABLE about the same structures -- the
tier-above analog of round-6 T-5's argmax-vs-merge disagreement.
Booked as T-6. In this run every absorbed child was same-sub-kind as
its parent, so absorption was arguably correct; but the mechanism that
absorbed them is sub-kind-blind (structure-only Lambda on behavioral
evidence the records may not yet carry), so certification cannot
assume a genuine cw/ccw child would fare better. UNTESTED.

So: is the remaining blocker ONLY the pooled-premise gap (T-3)? NO.
It is T-3 (primary, now with the sharper premise/signal-disjunction
form) AND the unratified R7-G-1 reading AND the T-6 merge-survival
question. Remove T-3 alone and certification is still not guaranteed
reachable.

### 2c. Honesty note: the fires are misfit alarms, not identity errors

alpha_s0 = 1e-3 per chain; 265 MI chains -> expected lifetime fires
<< 1 if the committed model were an adequate null. Observed: 56, all
on CORRECTLY bound chains (chain purity 1.000; drifter#0 alone fired
7 times, verdict retain/reassign-to-own-refinement). Spec 6.2 itself
scopes the guarantee to "committed model adequate"; young transforms
and curl multimodality are not adequate, so the e-process correctly
detects MODEL misfit -- but that means fire counts must never be read
as identity-error counts, and the retain/reassign verdicts are doing
real disposal work (17 + 27 of 56). Median terminal wealth is deeply
negative (endW percentiles -190.9 / -136.6 / -72.2 / -14.8 / +8.2),
so the terminal-wealth commit gate (W_end > 0) almost never bites --
consistent with its "rare for correct commitments" design intent.

----------------------------------------------------------------------
## 3. Mule absence run post-BUG-14 (mission item 3)
----------------------------------------------------------------------

Re-derived independently (tmp_r6_mule_reencounter.py, identical
derivation to round 6): 167 encounters / 155 re-encounters / 12
individuals; novelty wins 11, ticks [1 x8, 20, 126, 501]; ZERO wins
after tick 1000; re-encounter novelty rate 0.000 vs round-6 0.045.
The T-5 win burst (r6 ticks 12079-13876) does not occur. CONFIRMS
R7-MU-2. Also confirmed: fires 36 falling by quarter [27, 6, 1, 2]
(verdicts 12 bifurcate / 17 reassign / 7 retain); live concepts 13
for 12 individuals (EXPLOSION OK); duplicate residue 2.92
concepts/individual with commit concentration up (7/13 live concepts
>= 0.9 single-individual; glider top-share 0.883 vs r6 0.380);
transforms 39,156 with acquisition flat (T-1/A-7 unchanged); c21 live
with ZERO commits (stranded bifurcation child, Section 5); merges
carry real Lambda except four legitimate empty-record 0.0 cases
(BUG-15 fix verified working -- the 0.0s are the T-6 face, not
logging residue).

Attribution honesty (the runner's own caveat, endorsed): BUG-14
touched only monitor evidence; the cure runs through licensed
downstream channels (merge._log_ml's event space now sees outcomes,
terminal-wealth gating, early fires reshaping glider concepts before
the r6 burst epoch). The matching argmax is unchanged, so the spec-4.3
count-ladder swing term T-5 identified is STILL PRESENT in the
formula; this run shows the post-fix ontology no longer presents the
configuration that triggered it (pooled attractors reshaped early).
T-5 is defused in this world, not refuted as a mechanism; the decomp
numbers in the round-6 audit remain the record of what the formula
does under that configuration.

REGRESSION, confirmed from report + events: PREDICTION FAILURE FAIL --
speed final-quarter 0.916 vs channel-matched persistence 0.943 (only
channel below; aggregate learner still wins 0.743 vs 0.517, curl
improved to 0.660). Single seed; needs the matrix before any
structural claim -- but note it rhymes with the GC finding below
(monitor-driven churn splitting per-(C,K) transform statistics).

----------------------------------------------------------------------
## 4. TF-7: clean-box cost attribution (mission item 4)
----------------------------------------------------------------------

ACCEPT the headline verdict: the GC s4 wall-cost decay is
ARCHITECTURAL (cost of unconsolidated cumulative structure), with box
contention explaining only round-6 severity. Re-derived from
timing.jsonl by this audit: 50 windows, throughput 189.03 -> 14.22
t/s (min 11.41), a 13.3x decay; total wall 1397.8 s (vs 9979.6 s
contended in round 6); per-window seconds grow ~linearly (slope 1.31
s/window, R2 0.70 -- i.e. ~quadratic cumulative wall) while mean
matching candidates stay FLAT (14.75 -> 22.0, max 22.0 in the
re-read window rows): the linear candidate scan is NOT the cost; the
structure-proportional paths are. The AN-1 instrumentation (harness
structure-mass rows; pure-logging proven by the r7-gc-800-s1-tf7twin
sha twin) is what made this measurable -- AN-1 discharged.

SCOPE LIMITS the runner's entry understates:
(a) The per-family correlations (live transforms r=0.90, relationship
    nodes 0.86, timeline 0.85, contexts 0.85) discriminate almost
    nothing: wall also correlates 0.838 with the bare window index,
    and all cumulative masses are mutually collinear. "Transform
    growth dominant correlate" is NOT established; indeed this solo
    run decays 13.3x while ending at 8,861 transforms where round-6
    s4 had 20,144 -- whatever dominates, it is not transform count
    alone. The honest claim is family-level: unconsolidated structure
    in aggregate (T-1 + T-4 + timeline + relationship ledger).
    Attributing WITHIN the family needs per-phase timing, not
    correlations.
(b) The solo-box condition rests on the runner's recorded launch/
    completion checks (not post-hoc verifiable). The conclusion is
    robust anyway: contention can only ADD cost, so the solo decay is
    a floor, and the architectural reading survives even if the box
    was imperfectly idle.
(c) Build delta: this is the post-BUG-14 build, not a round-6 stream
    replay (the runner recorded this correctly). The TF-7 question --
    contention or architecture -- is answered regardless, because the
    decay reproduces without contention on an as-written GC 50k run.

----------------------------------------------------------------------
## 5. New findings and defects (mission item 5)
----------------------------------------------------------------------

R7-A-1 (MAJOR, evidence-status, not a code bug): THE ROUND-6 "PROVEN"
VERDICTS WERE MEASURED ON A NON-SPEC-COMPLIANT BUILD, AND THE FIRST
COMPLIANT GC RUN FAILS 4 VERDICTS. r7-gc-50k-s4-solo (same gym, seed,
ticks, as-written config as round-6's only formally clean seed):
FRAGMENTATION FAIL (16 concepts / 7 kinds, inverse purity 0.406);
PREDICTION FAILURE FAIL (below persistence on light AND speed; speed
final-quarter 0.545 vs 0.565 persistence -- against r6 s4 speed ~0.90
day / 0.60 night; final quarter 0.907 vs first 0.982); UNUSABILITY
FAIL (monitor 2/window and context-detector 112/window not falling);
BASELINE FAIL (ARI 0.226 vs k-means 0.581 -- r6: 0.684 vs 0.581).
Contexts 33 -> 79; monitor_fired 42, bifurcation 8, novelty_won 36,
merge 28. Nothing in the round-7 delta is unlicensed (gate 1(f)), so
this is the theory-as-written spec-6 machinery, now actually fed,
destabilizing the previously "proven" GC concept spine on this seed:
behavior-fed fires drive bifurcation/reassign churn that fragments
concepts and splits (C,K) transform statistics (speed collapse), in a
world with 13,383 transient individuals. CONSEQUENCE: round-6's
PROVEN (matching stability in persistent-individual worlds; prediction
beats persistence 4/4 GC) and the "concept spine robust in all seeds"
sentence are all UNVERIFIED on the compliant build; the mule
speed-channel FAIL (Section 3) is the same signature. Required: GC
seeds 1-3 (and the OW matrix when affordable) re-run post-fix before
ANY headline claim; the final report must not quote round-6 GC/OW
numbers as as-written evidence without this caveat. Also conditional
on R7-G-1 in the other direction: under the strict reading the fires
(and possibly this regression) shrink -- one more reason the author
ruling is the gating item.

T-6 (NEW THEORY FOLLOWUP): BIFURCATE-THEN-REABSORB CHURN / 6.3-vs-8.3
DISAGREEMENT. MI: 9 of 12 bifurcation children absorbed (7 at the
next 500-tick boundary), Lambda -2 to -83, plus two at Lambda
IDENTICALLY 0.0 (c14, c18) -- newborns whose chains had not yet ended
hold zero folded records, so lambda_split_vs_pooled cancels to 0 and
0 < theta_m absorbs them mechanically. Mule: 4 of 10 merges are the
same face. Re-arbitration certifies a split on record evidence the
merge test then cannot see. This is the tier-above sibling of T-5's
argmax-vs-merge disagreement and interacts with certification (2b iv).
Not a code bug: every step follows the spec as written.

STRANDED ZERO-COMMIT LIVE CONCEPTS (small new face, both gyms): MI c12
(bifurcation-born t1334 off the drifter concept, never matched, LIVE
at dump) and mule c21 (R7-MU-6(c)). Nothing in the spec retires a
live concept that never matches. No-consolidation family (T-1/T-4).

ALARM SPECIFICITY (observation, Section 2c): fires exceed the alpha
budget by ~200x on correctly-bound chains; monitor = model-misfit
detector as spec 6.2 scopes it. Report as a monitor-honesty point
alongside T-2; not a bug.

BOOKKEEPING DEFECT: r7-mi-20k-s1 -- the round's headline instrument
run -- is recorded NOWHERE outside its run dir and certprobe log:
implementation-choices.md Round 7 has seedcheck (R7-MI-1), mule, and
TF-7 entries but no MI-results entry, and registry.md still ends at
Round 6. This audit is currently the only durable record of the MI
results; the registry needs a Round-7 section and the MI entry when
updated.

PRE-EXISTING, NOT NEW (checked so they are not rediscovered): MI hy
channel never emitted by the learner (final-quarter n=0) -- identical
in the round-6 MI report; FRAGMENTATION/BASELINE FAILs in mule/MI are
the F2-closure out-of-scope phenomena; BUG-15 fix verified working
(real lambdas everywhere except the legitimate empty-record 0.0s);
BUG-16 discipline followed (probe refuses without parent-env
PYTHONHASHSEED; twins byte-identical).

----------------------------------------------------------------------
## 6. Classification: bug vs theory followup
----------------------------------------------------------------------

BUGS (code): none new this round. BUG-14/15 fixes verified real and
correctly scoped; no invention detected (file scope, event streams,
and config checks all clean).

PROCESS/BOOKKEEPING: missing MI record + registry Round-7 section
(above). Fix by editing records, not code.

THEORY FOLLOWUPS (captured, not fixed, per directive 5):
- T-6 (new): 6.3-vs-8.3 disagreement -- bifurcation children absorbed
  at the next merge sweep, including Lambda=0 empty-record absorption;
  stranded zero-commit live concepts as a sub-face.
- T-3 (sharpened): ruling-#13 premise/signal disjunction -- post-fix,
  the pooled premise partially forms only in the gym whose behavior
  channel is ambiguous by design (mule), never in the instrument gym
  (MI). Certification unreachable as written in both.
- T-2 (retest result): dedup-freeze face GONE conditional on R7-G-1;
  the strict reading restores it. Author ruling required.
- TF-7 (resolved): structure-mass cost is architectural; family-level
  attribution only; the missing-consolidation family (T-1 + T-4) is
  the named cause; per-phase timing needed for finer attribution.
- R7-A-1 (new, largest): the compliant build destabilizes the GC
  concept spine on the one previously clean seed -- the spec-6
  monitor/re-arbitration machinery, once actually fed per spec, is in
  tension with concept stability in persistent-individual worlds.
  Whether this is regime-dependent (seed matrix) or structural is the
  round-8 question, and it is prior to every headline claim.

----------------------------------------------------------------------
## 7. Required next steps
----------------------------------------------------------------------

1. AUTHOR: rule on R7-G-1 (R4(b) strict vs per-bucket). ~98% of the
   monitor evidence supply and every round-7 monitor conclusion hangs
   on it. This joins D1-D4 as a blocking decision item.
2. Re-run the GC seed matrix (s1-s3, 20k) on the post-BUG-14 build
   BEFORE any headline claim; treat all round-6 GC/OW "PROVEN" rows
   as superseded-pending-rerun (R7-A-1). Mule seed matrix for the
   speed regression.
3. Registry: add the Round-7 section (MI results included) and update
   A-4 (dedup-freeze face gone conditional on R7-G-1), T-5 (defused
   in post-fix mule, formula unchanged), TF-7 (resolved,
   architectural), and book T-6 and R7-A-1.
4. Certification path for ruling #13 needs an author decision on how
   a pooled premise may legitimately co-occur with a separable
   behavioral signal (abstraction-tier scope, or an F-A ruling);
   no gym rerun can produce it as written.
5. No new mechanisms, no tuned counterweights (directive 5): T-6 and
   R7-A-1 go to the author-facing report, not to design work.
