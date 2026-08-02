# Author Decision Sheet -- Gym Experiment, after Round 5 (2026-08-01)

Status: the round-5 fidelity-remediated build PASSED the adversarial
tex-consistency gate (audits/tex-gate-round5-pass2.md) and all small-run
implementation-health checks (zero phantom commits, zero stale keys, byte-
identical determinism in all three gyms, ruling-#11 RelationshipNodes and the
episodic timeline live and verified). The small-run gate then BLOCKED the
large matrix on two behavioral issues whose every principled cure is an
author-level design decision. Nothing below is an implementation bug.

Recommendation: rule on D1-D3 before any further large runs; the rulings
change the build, so running the matrix first would just require re-running.

--------------------------------------------------------------------------
## D1. Context-merge comparison basis (R5-A-13; the A-2 successor)

EVIDENCE: with every bookkeeping fix landed (fresh-evidence rule, dead-zone
requirement, certificate evidence present), the context-merge Lambda computed
over SUMMARY STORES still pools same-participant regime pairs (day vs night)
in 2 of 3 seeds. Intrinsic reasons, measured: (1) summaries at the decay
manifold cannot represent stream length; (2) the store basis has no analog of
the detector's shared-evidence cancellation, so 10-24 correlated nuisance
relation channels outvote the one discriminating scene channel -- the same
quantity that caused the original A-2 lock, now reappearing inside the merge
test; (3) the transform pin holding split pairs apart is real but capped.

CURE CANDIDATES (choose one or direct otherwise):
  (a) Context-tier bounded post-split record retention: run the merge Lambda
      over RECORDS, as the concept tier does (requires amending the spec's
      E5/E6, which currently deny contexts instance records).
  (b) Correlation-weighting / decorrelation of the Lambda basis (applying the
      spec's own 3.2 / 8.4 machinery to the merge test).
  (c) An explicit created-by vs participated-in provenance distinction in E8.

## D2. Opportunity clocks: q_r / localization horizon family

EVIDENCE: a context that loses commits has decaying relation base rates
(q_r denominator runs on the GLOBAL snapshot clock; measurements accrue only
on COMMITTED snapshots), so its relation family fell +7.0 -> -21.8 nats and
it starves -- rich-get-richer for majority-commit contexts (soft re-lock even
where D1's hard merge is avoided). Same family as the round-3
localization-horizon and absorption-complex findings, now measured in the
relation base rate. The obvious cure (per-context committed-snapshot clocks)
is PROVABLY equivalent to q_r == criteriality, i.e. the already-rejected
value-only scoring -- so this needs a real design decision about what
reference clock absence terms are priced against.

## D3. Re-encounter recall (mule blocker; savings-on-re-encounter)

EVIDENCE: on the honest post-fix ledger, an individual re-encountered after a
~500-tick absence WINS NOVELTY instead of re-matching (per-encounter
concepts), because localized/decayed priors starve the absent incumbent; and
the merge path cannot re-pool the duplicates because FIFO-64 records resolve
the mule gym's per-individual appearance lattice (Lambda +21..+1173 against
pooling). This conflicts in spirit with the tex's forgetting story (raw
counts never decay; savings on re-encounter). Ruling needed on how the
reserved-mass comparison treats LONG-ABSENT structure (e.g. a prior floor
anchored in undecayed raw counts vs the current decayed-attendance prior).
Until ruled, the mule gym cannot certify ruling #13 (its premise -- one
pooled kind concept -- never forms), and re-calibrating the gym would only
mask the behavior.

## D4. Gate waiver sheet (ratify or direct)

The gate passed with 12 recorded WAIVER_CANDIDATE extensions -- the build's
fillings of deliberately-open rulings plus tex-absent machinery. Full text in
audits/tex-gate-round5-pass2.md. The majors:
  - Scene-level Context value/delta edges (required empirically for day/night;
    absent from the tex edge inventory) -- tex decision needed.
  - The localized-prior form (ruling #12's reserved mass as built): Good-
    Turing + tempered floored priors + per-context sub-ledgers + decay clock.
  - The ENTIRE merge apparatus (Lambda tests, per-pair hysteresis, near-spawn
    absorption, alias tables, context backstop) has no tex counterpart.
Minors: count ladders as multiplicity-only evidence; monitor/e-process
fillings of ruling #13; successor-smoothing honest reading vs rulings #4/#7;
prediction fallback rungs L5/L6; instance-edge representation; mereology
unexercised by any gym; two accounting nuances (R5-G2P-1/2).

--------------------------------------------------------------------------
## What is already proven on in-scope criteria (per rounds 3-5 evidence)

- Matching/acquisition concept spine: healthy in both gyms at individual
  granularity (creation tracks true novelty; late novelty acquired same-tick;
  no collapse; no explosion vs individuals; kind ARI beats appearance k-means
  in the best GC runs -- kind-level scoring is out of scope by your ruling).
- Prediction: beats channel-matched persistence in all measured runs; bold
  (stored-transform) predictions carry 75-99% of channels at 0.96-0.98.
- Context tier: F1-A detector birth verified (shared-evidence cancellation
  works; the +250-nat wall never enters W); what remains open is D1/D2.
- Monitors: engage at scale post-localization; ruling-#13 certification
  awaits D3.
