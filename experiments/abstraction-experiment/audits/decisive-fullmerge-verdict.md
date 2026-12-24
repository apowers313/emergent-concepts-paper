# Decisive Adversarial Verdict -- Certified Full-Merge Reachability

2026-08-05. Charter 6.2 mandate; the deliberately narrow wave-3 cure
round (registry R8). Evaluator: adversarial, independent of the cure
implementer. Every number below was recomputed from run artifacts
(events.jsonl / truth.jsonl / ontology.json / config.json) with an
independent scanner (NOT runs/wave3-cure-census.py); the implementer's
scripts were then run once for grain comparison only. Verification
scratch: adversarial scanner archived in the session scratchpad;
figures below are reproducible from the named runs alone.

## VERDICT: FIRES

The certified all-SHARED full merge (SMD 2.8 certificates -> SM-11
shape at full certification) IS reachable on real evidence streams.
Charter 6.2 DISPROVEN-AS-WRITTEN against SMD 2.8/3.1 is OFF the table.
Q-1's DISPROVEN-CANDIDATE status is broken by direct positive census.

## 1. What was independently verified (all from artifacts)

### 1.1 The supply proof re-derivation (src/gyms/supplyproven.py)

Re-derived from the module's constants, not the proposal text:
N = 6 statics, m_att = 4, R = 8 => attended 32 ticks, unattended 16
(> G = 1 => track death => FILL-1 encounter close), re-encounter cycle
48 ticks, floor(T/48) = 41 encounters at 2k / 83 at 4k. Offsets lattice
max per-channel separation 0.02 = 1.0 sigma_f (sigma_f = 0.02), below
the DIVERGENT identity 2 x 0.798 x scale ~ 1.6 sigma_f (SMD 2.3);
kind means 0.6/0.4/0.5 apart = 30/20/25 sigma_f. Dedup floor >= 1
event/(channel, encounter) => >= 41 >= 27-clock + 5 cold start = 32.
Gym smoke run by the evaluator: PASS (worst measured supply 204 =
6.4x floor; encounters [42..43] >= 41; determinism check passes).
The world is honest: the learner sees only the ordinary noisy token
stream; ground truth stays in harness-only fields.

### 1.2 The merge census, recomputed from events

Independent scan; a "certified full merge" was counted ONLY as a
consolidation_fired shape=full_merge event, and each was cross-checked
against (i) the pair's complete pair_channel_certified record before
the fire tick, (ii) the merge execution event, (iii) the ground-truth
join (match_committed x truth.jsonl majority object label).

| run | merges | certs before fire | one-sided | min stream n | kind-dirty |
|---|---|---|---|---|---|
| w3fix-supplyproven-t4000-s1-rabcde | 2/2 (t69, t78) | 3/3 SHARED both | 0 | 37, 29 | 0 |
| w3fix-supplyproven-t4000-s2-rabcde | 2/2 (t37, t119) | 3/3 SHARED both | 0 | 27, 34 | 0 |
| w3fix-supplyproven-t2000-s1-roff   | 2/2 (t77, t98) | 3/3 SHARED both | 0 | 43, 37 | 0 |

Every merge is a within-kind duplicate pair (blip#i with blip#j, or
blop#i with blop#j) -- exactly the SM-2 "sub-band persistent
differences ARE consolidated" species. Zero cross-kind (K15-relevant)
merges: the kind join is clean on all six merges. Certification is a
wealth crossing at boundary ln(1/alpha_e) = 6.908, and the observed
min per-stream event counts at fire (27-43) bracket the SMD 2.6
~27-event expected clock -- the clock was earned, not shortcut.

All five supplyproven single-route ablations (w3fixabl-*-r{abcd,abce,
abde,acde,bcde}) recomputed: 2/2 merges each, kind-clean. No single
route is necessary on the supply-adequate world.

Rotation worlds recomputed (w3fix-mule-t4000-s1/s2, w3fix-
gridcreatures-t4000-s1, w3fix-threetier-t8000-s1): 0 full merges each,
so K15 sub-kind cleanliness holds trivially (zero merges of any kind).
Certificate tallies match the implementer's report exactly (mule-s1
414 DIV / 191 SHARED / 3 DEAD; mule-s2 878/292/72; gc 2451/374/116;
tt 503 SHARED / 507 DIVERGENT, 58/58 fires starved).

### 1.3 The decisive attribution: what actually unblocked the merge

The single most important control fact, verified twice over: on
supplyproven the ROUTES-OFF build merges 2/2 -- and not only on the
fixed build (w3fix-...-roff) but on the PRE-FIX wave-2 build as well
(w3cure-supplyproven-t2000-s1-roff, 2/2 at t77/t98). The wave-2
mechanism AS WRITTEN reaches the certified full merge when the world
supplies the monitor-grain evidence.

Wave-2's zero census therefore attributes to:
(1) WORLD SUPPLY at the monitor's deduplicated grain (no wave-2 world
    provably delivered 27 deduplicated events per channel per stream
    inside the wall; the purpose-built world does, by construction);
(2) the W3R-FIX-1 DEFECT (score_event had no tier filter; numerically
    colliding context ids fed rung:/agg: channels into concept
    monitors as permanently-OPEN foreign channels = silent FILL-21
    defer). Verified directly: pre-fix s2 pair (2,3) had all three
    real channels SHARED by tick 37 yet never fired (1/2 census), and
    a contaminated context-tier (2,3) monitor was certifying concept
    feature channels in the same event stream; post-fix the same pair
    merges at tick 37 (2/2). The fix (tier= parameter, monitors of a
    different tier skipped) is in place at shadow_monitors.score_event
    and is a defect repair, not a reading change.

NOT to SMD 2.8/3.1: the certificates, the band, the clock, and the
SM-11 shape rule all behaved as the document says once fed.

### 1.4 No tuned thresholds (per-entry derivation check)

- W3R-FILL-1: band_seed = 0.798 x floor/scale; 0.798 = sqrt(2/pi),
  the Gaussian MAD-to-sd ratio (SMD 2.3/2.6) -- derived, not tuned;
  scale = larger committed predictive scale; fallback = SM-2's own
  young-pair regime (scale = floor). No new constant.
- W3R-FILL-2: re-solved the closed form independently: c_star =
  26.245 satisfies c/4 - 0.5 ln 2 + ln(2 Phi(sqrt(c/2))) = ln(1000)
  (residual 0 at double precision); chi2 lower tails at n/c_star:
  n=4 -> 2.76e-3 (fails alpha_e), n=5 -> 7.87e-4 (passes) => n_star =
  5, confirmed against scipy.stats.chi2 independently of the module's
  own series implementation. The derived value equals FILL-14's
  frozen 5, so route (b) is behavior-identity at alpha_e = 1e-3
  (also structural: the pool only overrides when cold_start != 5).
  NOTE: a stale comment in shadow_monitors.py says "n_star = 6";
  the computed value and ledger are 5. Cosmetic; should be fixed.
- W3R-FILL-3: floor = 2 = AMD 3.1's own familiarity unit
  (INT-FILL-1/INT-FILL-2); no new constant. AUTHOR-FLAGGED, correctly.
- W3R-FILL-4: no constant at all (outcome-change re-arm of the
  scored-bucket set). AUTHOR-FLAGGED, correctly.
- W3R-FILL-5: no threshold; gym-DECLARED channel markers mirroring
  the W4 sidecar set. AUTHOR-FLAGGED, correctly (the endowment
  declaration is the author surface).
- Boundary 6.908 = ln(1/alpha_e); alpha_e = 1e-3 is the frozen
  campaign convention. Certify() contains no event-count clock; the
  ~27 is emergent from the wealth process, as SMD 2.6 states.
All seven ledger entries carry the four-field format; author-flagged
entries carry their measured numbers.

### 1.5 The ablation attribution, recomputed

Mule 4k s1 (NOTE: this matrix is the PRE-FIX generation, w3abl-/
w3cure-; the headline runs are the fixed build -- the relative route
effects are unlikely to invert, but strictly the attribution is
measured pre-fix):

| build | SHARED | DIV | peer one-sided | earlyDIV<=12ev (peer) | starved |
|---|---|---|---|---|---|
| roff | 110 | 662 | 197 | 181 | 19 |
| full (abcde) | 191 | 414 | 0 | 74 | 8 |
| no-a (bcde) | 214 | 623 | 0 | 71 | 16 |
| no-c (abde) | 189 | 448 | 87 | 108 | 8 |
| no-d (abce) | 126 | 533 | 0 | 143 | 17 |
| no-e (abcd) | 191 | 414 | 0 | 106* | 8 |

(*my broader grain; their peer-only grain gives byte-similar census
to full -- route (e) inert off-GC, confirmed.)

Confirmed: route (c) kills the peer one-sided class (197 -> 0; no-c
leaves 87); route (d) nearly doubles dedup supply (SHARED 110 -> 191)
and halves starved fires (19 -> 8); route (b) is behavior-identity;
route (e) is inert on unmarked worlds. ONE CORRECTION to the
implementer's wording: the early-DIVERGENT cut 181 -> 74 is NOT
attributable to "(a)+(c)" jointly -- the no-a ablation scores 71,
statistically indistinguishable from the full build's 74, so route
(c) carries essentially the whole cut at this grain and route (a)'s
marginal effect on the mule instrument is ~nil. Route (a) remains
theory-faithful (it implements SM-2's stated seed rather than the
INT-FILL-7 shortcut) but this round provides no outcome evidence FOR
it beyond harmlessness.

One-sided caveat, resolved structurally: the mule/GC one-sided
certificates remaining under route (c) (40/199/227 raw) all classify
as dissolution-view monitors (FILL-17 exempt by design); the handful
that resist the nomination-event join (GC: 11 at the implementer's
grain, 29 at mine) CANNOT be peer certificates, because certify()
with floor = 2 is structurally unable to emit a certificate with
n = 0 on a peer monitor -- the join gap is re-keying after
merge/devolve, as the implementer disclosed. The peer floor claim
survives adversarial reading.

### 1.6 Build hygiene

Self-tests re-run by the evaluator on the final build: shadow_monitors
30/30, kpi 17/17 (frozen clock register intact: 0.798 band coeff, 27
events), merge 0 failures, hierarchy 0 failures, edges 29/29. Gym
smoke passes. PYTHONHASHSEED=0 throughout. Route flags verified in
each run's config.json (roff runs carry routes="").

## 2. What this validates in the shadow-monitor document

- SMD 2.3 (the band anchored to predictive spread): 1.0-sigma
  sub-band true duplicates certified SHARED on every channel; nothing
  sub-band certified DIVERGENT on supplyproven. The band does the job
  the document claims.
- SMD 2.6/2.8 (clock and per-channel certificates): observed
  per-stream event counts at certification (27-43) match the ~27
  expected-growth clock; certificates terminalize by wealth crossing
  at ln(1/alpha_e), no shortcut.
- SM-11 (consolidation shape at full certification): the full-merge
  shape fired exactly on all-SHARED/no-residue ledgers and executed;
  20-sigma cross-kind pairs never merged (K15 clean).
- SM-2's core semantics -- "the theory merges what its predictions
  cannot distinguish" -- is now POSITIVELY exercised end-to-end on an
  organic evidence stream, not just in self-tests.
- SMD 2.7 (dedup dwell honesty) is compatible with reachability when
  re-encounter supply is real; the wave-2 zeros were supply/defect
  artifacts, not the grain refusing to admit evidence.

## 3. What did NOT unlock (open, honest)

- Qb / honest hierarchy formation on threetier: NOT unlocked.
  Recomputed at 8k: 50 concepts, all level 0, zero parents; all 58
  consolidation fires are starved deferrals; certificates now flow
  (503 SHARED / 507 DIVERGENT vs wave-2 zero -- the certificate
  blocker IS cleared). The residual blocker is COMMIT-ROUTING
  starvation: the argmax loser of a same-kind pair never commits, so
  one monitor stream starves and the SM-22/FILL-33 cap defers
  forever. That is author queue item 1 (cap-permits vs
  shape-requires), no longer a certificate problem.
- Rotation-world merges: mule/GC same-kind pairs are predominantly
  above-band-distinct (honest DIVERGENT) or starved; 0 merges there
  is not by itself a failure -- but K14 remains unexercised-positive
  on any non-purpose-built world, which the final report must say.

## 4. Remaining charter debt (open items for the final report)

1. CONTEXT FLOOD (Q-3): unresolved; mid-spell birth residue
   80.8-91.7 pct, populations >= 11k on GC. W2R-7 re-election floor
   still owed. Untouched by this round (supplyproven silences the
   context tier by design; that is scoping, not a fix).
2. VERDICT ATTRITION + DISSOLUTION OVER-FIRE (Q-4): K16 false
   dissolutions 60-619 vs alpha budgets; K17 modal outcome attrition;
   K22 zero-fresh-evidence reversals. W2R-6 forensics owed; this
   round's dissolution counts (mule 13/33, GC 454) keep the class
   live.
3. LATE-CROSSOVER / K7 HEADLINE: 14/14 cumulative loss to the
   appearance baseline, mule projection below flat; all existing
   parents record-route with wrong structure. Blocked behind Qb
   commit-routing (author queue 1) and W2R-6.
4. COMMIT-ROUTING STARVATION (the new sharpest blocker): SM-22/
   FILL-33 reading decision (author queue 1) plus possibly a
   FILL-34-adjacent routing surface. This is now THE gate between
   "merges reachable" and "hierarchy forms on rich worlds".
5. Author adoption decisions for routes (c)/(d)/(e) (ledger
   AUTHOR-FLAGGED; the merge result does NOT depend on them -- see
   1.3 -- so they can be judged on their rotation-world evidence
   alone), and for W3R-FIX-1 (recommend adopt: defect, not reading).
6. K13 (W6 plant world) still NOT-EXERCISED -- unchanged highest-
   priority UNTESTED accumulation; charter 2.3 rows (100k, 4-seed,
   OW long) still open; supplyproven should be added to the standing
   matrix at >= 2 more seeds when budget allows (cheap: 2k ticks
   suffice).

## 5. Corrections to the implementer's report (none verdict-bearing)

- "(a)+(c) cut early DIVERGENT 181 -> 74": route (c) carries the cut;
  route (a) marginal ~0 on this instrument (Section 1.5).
- "peer one-sided 0" on GC needs its stated caveat kept: 11 (their
  grain) / 29 (mine) join-orphans are dissolution-view by structural
  argument, not by direct label.
- Stale "n_star = 6" comment in shadow_monitors.py contradicts the
  (correct) computed 5.
- Mule/GC ablation attribution measured on the pre-fix build only.

## 6. Bottom line for the author

The consolidation instrument works as designed: when a world
actually delivers the evidence the clock demands, the mechanism
nominates, certifies channel-by-channel, and executes the certified
full merge -- on the wave-2 build with zero routes enabled, twice
over, sub-kind clean, with the clock earned at its predicted ~27-40
events. Three wave-2 "mechanism-failure" candidates dissolve into:
one real implementation defect (tier leak, fixed), one world-supply
fact (now proven and instrumented), and one genuinely open theory
surface (commit-routing starvation under SM-22, author queue 1),
which is where the next round's entire attention should go.
