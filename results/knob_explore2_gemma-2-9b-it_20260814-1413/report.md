# EXPLORE-2 report — unsloth/gemma-2-9b-it (EXPLORATORY)
*2026-08-14 14:13 UTC · runid 20260814-1413 · layer 29/42 · EXPLORE2-PREREG.md + post-audit addendum · 19.7 min*

**P2-1** (4-centroid peak in ±0.2, both sides lower/dead at ±0.5): **FAIL**  ·  **P2-2** (SEP>1 at rest, sampled-only): **PASS** (permutation p = 0.002997002997002997)  ·  **P2-3**: SURPRISE (anomaly survived repeats — point comparison, no margin; stated)

| α | BETWEEN | WITHIN | SEP | cents | min parse |
|---|---|---|---|---|---|
| -0.6 | 25.7 | 12.8 | 2.01 | 4 | 5/5 |
| -0.5 | 25.8 | 13.9 | 1.86 | 4 | 5/5 |
| -0.4 | 26.1 | 11.8 | 2.20 | 4 | 5/5 |
| -0.3 | 14.7 | 14.6 | 1.01 | 4 | 5/5 |
| -0.2 | 15.3 | 13.2 | 1.16 | 4 | 5/5 |
| -0.1 | 15.6 | 14.8 | 1.06 | 4 | 5/5 |
| +0.0 | 13.9 | 8.9 | 1.57 | 4 | 5/5 |
| +0.1 | 13.2 | 11.5 | 1.14 | 4 | 5/5 |
| +0.2 | 13.5 | 14.6 | 0.92 | 4 | 5/5 |
| +0.3 | 11.1 | 13.6 | 0.82 | 4 | 5/5 |
| +0.4 | 8.9 | 12.3 | 0.73 | 4 | 5/5 |
| +0.5 | 8.7 | 18.5 | 0.47 | 4 | 5/5 |
| +0.6 | 13.1 | 19.0 | 0.69 | 4 | 4/5 |

*PRIMARY = sampled-only (4 draws, T=0.7, seeds 0–3); the greedy draw is excluded from centroids/WITHIN
(it is not a sample from the decode distribution) and kept for round-1 comparability in full.json pooled.
BETWEEN = mean pairwise OKLab ×100 between state centroids; WITHIN = mean intra-state spread;
SEP = BETWEEN/WITHIN — a descriptive threshold, not a significance test; the permutation p (1000
label-shuffles, seed 0) is the test. \* = some state parsed <3/5 (noisy centroid). Exploratory, labeled.*