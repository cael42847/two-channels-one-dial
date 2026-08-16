# EXPLORE-2 report — unsloth/Meta-Llama-3.1-70B-Instruct-bnb-4bit (EXPLORATORY)
*2026-08-14 16:36 UTC · runid 20260814-1636 · layer 56/80 · EXPLORE2-PREREG.md + post-audit addendum · 12.7 min*

**P2-1** (4-centroid peak in ±0.2, both sides lower/dead at ±0.5): **FAIL**  ·  **P2-2** (SEP>1 at rest, sampled-only): **PASS** (permutation p = 0.007992007992007992)  ·  **P2-3**: N/A (gemma-specific prediction)

| α | BETWEEN | WITHIN | SEP | cents | min parse |
|---|---|---|---|---|---|
| -0.6 | 27.5 | 1.9 | 14.65 | 4 | 4/5 |
| -0.5 | 27.6 | 3.2 | 8.51 | 4 | 3/5 |
| -0.4 | 28.9 | 4.9 | 5.92 | 4 | 5/5 |
| -0.3 | 24.8 | 10.5 | 2.38 | 4 | 5/5 |
| -0.2 | 24.4 | 10.1 | 2.43 | 4 | 5/5 |
| -0.1 | 19.0 | 14.7 | 1.30 | 4 | 5/5 |
| +0.0 | 15.5 | 11.2 | 1.39 | 4 | 5/5 |
| +0.1 | 9.3 | 15.7 | 0.59 | 4 | 5/5 |
| +0.2 | 13.2 | 12.4 | 1.06 | 4 | 5/5 |
| +0.3 | 15.8 | 15.5 | 1.02 | 4 | 5/5 |
| +0.4 | 12.5 | 20.4 | 0.61 | 4 | 2/5\* |
| +0.5 | 10.8 | 13.6 | 0.79 | 3 | 1/5\* |
| +0.6 | — | — | — | 1 | 1/5\* |

*PRIMARY = sampled-only (4 draws, T=0.7, seeds 0–3); the greedy draw is excluded from centroids/WITHIN
(it is not a sample from the decode distribution) and kept for round-1 comparability in full.json pooled.
BETWEEN = mean pairwise OKLab ×100 between state centroids; WITHIN = mean intra-state spread;
SEP = BETWEEN/WITHIN — a descriptive threshold, not a significance test; the permutation p (1000
label-shuffles, seed 0) is the test. \* = some state parsed <3/5 (noisy centroid). Exploratory, labeled.*