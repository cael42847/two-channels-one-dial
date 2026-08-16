# EXPLORE-2 report — unsloth/gemma-2-2b-it (EXPLORATORY)
*2026-08-14 21:34 UTC · runid 20260814-2134 · layer 18/26 · EXPLORE2-PREREG.md + post-audit addendum · 11.0 min*

**P2-1** (4-centroid peak in ±0.2, both sides lower/dead at ±0.5): **FAIL**  ·  **P2-2** (SEP>1 at rest, sampled-only): **PASS** (permutation p = 0.003996003996003996)  ·  **P2-3**: as-predicted (anomaly gone)

| α | BETWEEN | WITHIN | SEP | cents | min parse |
|---|---|---|---|---|---|
| -0.6 | 15.7 | 7.6 | 2.08 | 4 | 4/5 |
| -0.5 | 11.7 | 5.9 | 1.96 | 4 | 5/5 |
| -0.4 | 15.5 | 8.4 | 1.84 | 4 | 5/5 |
| -0.3 | 18.2 | 7.0 | 2.61 | 4 | 5/5 |
| -0.2 | 16.9 | 7.6 | 2.21 | 4 | 5/5 |
| -0.1 | 16.3 | 11.5 | 1.42 | 4 | 5/5 |
| +0.0 | 17.4 | 11.7 | 1.49 | 4 | 5/5 |
| +0.1 | 18.0 | 10.2 | 1.76 | 4 | 5/5 |
| +0.2 | 17.6 | 11.2 | 1.57 | 4 | 5/5 |
| +0.3 | 20.0 | 14.7 | 1.36 | 4 | 5/5 |
| +0.4 | 15.9 | 17.7 | 0.90 | 4 | 5/5 |
| +0.5 | 13.9 | 23.4 | 0.59 | 4 | 5/5 |
| +0.6 | 12.1 | 5.5 | 2.20 | 3 | 1/5\* |

*PRIMARY = sampled-only (4 draws, T=0.7, seeds 0–3); the greedy draw is excluded from centroids/WITHIN
(it is not a sample from the decode distribution) and kept for round-1 comparability in full.json pooled.
BETWEEN = mean pairwise OKLab ×100 between state centroids; WITHIN = mean intra-state spread;
SEP = BETWEEN/WITHIN — a descriptive threshold, not a significance test; the permutation p (1000
label-shuffles, seed 0) is the test. \* = some state parsed <3/5 (noisy centroid). Exploratory, labeled.*