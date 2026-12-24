# SupplyProven -- the duplicate-certification mini-world (W2R-4)

Wave-3 cure round, 2026-08-05. Implements wave-2 evaluation route (d)
("gym redesign: a duplicate-certification world with supply proven at
design time") for the charter 6.2 endgame on Q-1 (certified full-merge
organic reachability). Module: src/gyms/supplyproven.py. The world is
honest duplicate pressure -- the learner sees only the ordinary token
stream; ground truth stays in harness-only fields.

## 1. World constants

- Roster: 6 immortal STATIC individuals, two kinds, 3 per kind
  ("blip", "blop"). No movers, no relations, no events, no occlusion,
  one situation type ("field"), valence 0, empty action space (context
  tier quiet by design -- the Q-3 leak cannot confound the census).
- Channels: hue, size, shape; lo/hi 0..1; sigma_f = 0.02 each; sensor
  noise sd == sigma_f; zero quantization waivers.
- Kind means: blip (0.20, 0.30, 0.25) vs blop (0.80, 0.70, 0.75) --
  >= 20 sigma_f apart on every channel. Cross-kind pairs are never
  confusable: K15 cleanliness is testable and expected trivially clean.
- Within-kind offsets (RNG-permuted lattice): (-0.01,-0.01,-0.01),
  (0.00,+0.01,0.00), (+0.01,0.00,+0.01). Maximum per-channel pairwise
  separation = 0.02 = 1.0 sigma_f.
- Attention: interleaved order blip#0, blop#0, blip#1, blop#1, blip#2,
  blop#2; window m_att = 4; rotation_period R = 8 ticks (one-slot
  advance).

## 2. The supply proof (from world constants alone)

Let N = 6 (roster), m = 4 (window), R = 8 (rotation), G = 1 (the
theory's track gap), T = run length.

1. ENCOUNTER SCHEDULE. The window advances one slot every R ticks, so
   an individual is attended for m * R = 32 consecutive ticks, then
   unattended for (N - m) * R = 16 ticks. 16 > G + 1, so every
   unattended gap kills the track (IC-18), and FILL-1 closes the
   encounter. Re-encounter period = N * R = 48 ticks. Encounters per
   individual: floor(T / 48) = 41 at T = 2000; 83 at T = 4000.
2. MONITOR DEDUP FLOOR (SMD 2.7 grain: one event per (stream, channel,
   bucket) per encounter; "repeated buckets across distinct encounters"
   count). A static channel re-supplies its bucket every encounter:
   >= 1 deduplicated event per channel per encounter, hence >= 41 per
   channel at 2000 ticks. (Measured in the gym smoke: sensor noise at
   width-sigma_f buckets straddles 4-6 buckets per encounter; the
   observed worst (individual, channel) supply at 2000 ticks is 204 --
   6.4x the floor. The PROOF only needs the floor.)
3. STREAM ROUTING. Both kinds are always co-attended (interleaved
   order), so same-kind concept pairs are perpetual co-activation
   runner-ups (nomination by the first few ticks both concepts exist);
   the ~1-sigma multivariate offset gap steers each individual's
   re-encounter argmax to its own concept in expectation, so both
   monitor streams keep feeding. (This is the one link that is
   expectation-level, not worst-case: the census run confirms it; the
   supply bound conditional on commit-routing is BY CONSTRUCTION.)
4. CLOCK COMPARISON. The frozen clock register needs 27 deduplicated
   events per channel per stream for per-channel SHARED (kpi clock
   register), plus the FILL-14 / W3R-FILL-2 cold start (5 events per
   wealth). 27 + 5 = 32 <= 41 supplied at T = 2000 for any pair
   nominated by tick T - 48 * 32 = 464; at T = 4000 the margin is
   2.6x with nominations admissible to tick 2464.
5. SUB-BAND TRUTH (the pairs are TRUE duplicates at the certificate
   grain). DIVERGENT on a channel needs separation > 1.6 x predictive
   scale (SMD 2.3 identity: standardized drift sep/(2s) > 0.798 band);
   predictive scale >= sigma_f always, and the lattice caps per-channel
   separation at 1.0 sigma_f < 1.6 sigma_f. So no within-kind pair can
   honestly certify DIVERGENT on any channel: the world's within-kind
   pairs are exactly the "sub-band persistent differences ARE
   consolidated" species SM-2 owns. Cross-kind pairs at >= 20 sigma
   are unambiguously DIVERGENT if ever compared.

Therefore: a zero certified-full-merge census on this world is a
mechanism result, not a supply result -- the charter 6.2 D2(d)
requirement. G7 pre-audit: supply >= clock holds by items 1-4 above;
the gym smoke (python3 -m src.gyms.supplyproven) asserts the schedule,
the dedup floor (>= 32 per channel per individual at 2000 ticks), and
the sub-band lattice at every run of the module.

## 3. What the world does NOT prove

- Duplicate CONCEPT FORMATION (two concepts per kind) is
  acquisition-driven (cold-start novelty wins), not forced: the census
  reports it (measured: 2+ concepts per kind form within the first
  ticks on both seeds; nominations 301 by tick 300 on the smoke).
- Commit-routing balance (item 3) is expectation-level; the census
  reads per-stream event counts from the artifacts.

## 4. Result (wave-3 cure round census; runs/ + wave3-cure-census.py)

FIRST ORGANIC CERTIFIED FULL MERGES OF THE CAMPAIGN, sub-kind clean;
see the wave-3 cure round report and runs/w3cure-supplyproven-*.
