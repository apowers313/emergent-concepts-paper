# Round-3 addendum: r3-ow-20k-s2 analyzed (hygiene item, audit Section 7.3)

2026-08-01, round-4 fixer 2. The round-3 metrics audit (Section 0) flagged
runs/r3-ow-20k-s2 as COMPLETE BUT NEVER ANALYZED (no metrics.jsonl /
report.md; excluded from the matrix without a note) and predicted from
event-level totals that its omission changed no conclusion. Analysis has
now been run (metrics.jsonl + report.md written into the run dir).

CAVEAT ON ANALYZER VERSION: this analysis ran under the ROUND-4
analysis.py (R4-F2-5/6): the UNUSABILITY verdict now also tests
context-detector fires, and the report carries the new steady/moving
per-channel split table. Verdict-TEXT differences vs the round-3 s1/s3
reports are analyzer-version differences, not run differences; every
number below is comparable.

## The s2 row (audit-table format; s1 / s3 band in parentheses)

| quantity | ow-s2 | round-3 s1 / s3 |
|---|---|---|
| observed/configured | 20000/20000 COMPLETE | same |
| final concepts | 811 | 778 / 803 |
| distinct individuals attended | 1441 | 1383 / 1431 |
| concepts per individual | 0.563 | 0.563 / 0.561 |
| novelty wins | 849 | 805 / 852 |
| creation per 1k, first-qtr -> last-qtr mean | 54.8 -> 54.6 (flat) | 55.0 -> 52.4 / 58.4 -> 39.8 |
| merges | 206 | 188 / 216 |
| concept-monitor fires / bifurcations | 164 / 164 | 160/159 / 165/164 |
| rollup / split | 4 / 4 | 2/2 / 3/3 |
| contexts acquired / 6 situation types | 362 | 397 / 392 |
| context-detector fires | 1323, flat-to-spiky (385/247/320/371 by qtr) | 1206 / 1445, flat |
| effective contexts (cum matched) | 300 | 326 / 320 |
| context ARI (cum) | 0.065 | 0.043 / 0.055 |
| kind ARI vs k-means | 0.052 vs 0.056 (loss) | 0.059 vs 0.056 win / 0.040 vs 0.054 loss (all ~noise) |
| prediction success (cum / final qtr) | 0.976 / 0.974 | 0.977-0.981 |
| channel-matched aggregate vs persistence | 0.962 vs 0.941 (learner) | 0.966-0.973 vs 0.930-0.942 |
| mean candidates scored, first -> last window | 38.8 -> 797.5 (linear) | 43 -> 770 / 58 -> 795 |
| verdicts | COLLAPSE OK, EXPLOSION OK (0.563), FRAGMENTATION FAIL, PREDICTION FAILURE FAIL (8/10), UNUSABILITY FAIL, BASELINE FAIL | identical pattern |

New round-4 split table detail (final quarter): lum steady 0.997
(learner) vs 1.000 (persistence), lum MOVING 0.845 vs 0.684 -- on the
population where lum actually moves the learner BEATS persistence; the
round-3 all-ticks lum "LOSS" (0.854 vs 0.974 on s1/s3) is a mixed-rate
artifact of the saturated steady population. pos_x moving 0.916 vs
0.863 (win); heading_cos moving 0.388 vs 0.454 (genuine loss).

## Verdict: does s2 change any round-3 conclusion?

NO round-3 conclusion changes; s2 is a third consistent seed for every
OW claim it touches:

1. BUG-6 localization / A-1 closure: concepts-per-individual 0.563,
   creation flat, novelty 849 -- inside the s1/s3 band; EXPLOSION OK.
2. OW context explosion (audit 1.5): 362 contexts / 1323 detector
   fires, flat creation -- confirms the decisive FAIL and the need for
   the context-merge backstop (contexts sit at the LOW edge of the
   band; nothing qualitative moves).
3. A-6 unusability: candidates 38.8 -> 797.5 linear, FRAGMENTATION
   FAIL -- unchanged.
4. Prediction clause (b): 0.976 cum, channel-matched aggregate beats
   persistence -- consistent with "six runs, all favor the learner"
   (now seven).
5. Seed stability (audit Section 5): the OW tight-band claim is
   STRENGTHENED -- it now rests on three analyzed seeds, not two plus
   event-level totals.

The one nuance worth carrying forward (not a conclusion change): the
round-4 steady/moving split shows the OW lum per-channel "loss" -- and
by the same mechanism the GC light criterion (audit item 4b) -- is
decided by population mixing; on moving ticks alone s2's learner beats
persistence on lum. The round-3 per-channel loss lists remain correct
as all-ticks statements but should not be read as "the learner cannot
predict lighting."

Evidence-hygiene item closed: every round-3 matrix run is now analyzed.
