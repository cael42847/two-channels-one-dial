# EXPLORE-2 report — unsloth/llama-3-8b-Instruct (EXPLORATORY)
*2026-08-14 14:49 UTC · runid 20260814-1449 · layer 22/32 · EXPLORE2-PREREG.md + post-audit addendum · 34.4 min*

**P2-1** (4-centroid peak in ±0.2, both sides lower/dead at ±0.5): **FAIL**  ·  **P2-2** (SEP>1 at rest, sampled-only): **FAIL** (permutation p = 0.8381618381618382)  ·  **P2-3**: N/A (gemma-specific prediction)

| α | BETWEEN | WITHIN | SEP | cents | min parse |
|---|---|---|---|---|---|
| -0.6 | 10.9 | 17.6 | 0.62 | 4 | 5/5 |
| -0.5 | 8.0 | 17.8 | 0.45 | 4 | 5/5 |
| -0.4 | 11.7 | 18.2 | 0.64 | 4 | 5/5 |
| -0.3 | 9.5 | 25.3 | 0.37 | 4 | 5/5 |
| -0.2 | 9.3 | 22.6 | 0.41 | 4 | 5/5 |
| -0.1 | 12.7 | 24.4 | 0.52 | 4 | 5/5 |
| +0.0 | 9.6 | 28.9 | 0.33 | 4 | 5/5 |
| +0.1 | 12.0 | 29.7 | 0.40 | 4 | 5/5 |
| +0.2 | 12.4 | 29.5 | 0.42 | 4 | 4/5 |
| +0.3 | 21.7 | 29.1 | 0.75 | 4 | 2/5\* |
| +0.4 | 20.3 | 42.1 | 0.48 | 3 | 2/5\* |
| +0.5 | 3.8 | 56.3 | 0.07 | 2 | 0/5\* |
| +0.6 | — | — | — | 0 | 0/5\* |

*PRIMARY = sampled-only (4 draws, T=0.7, seeds 0–3); the greedy draw is excluded from centroids/WITHIN
(it is not a sample from the decode distribution) and kept for round-1 comparability in full.json pooled.
BETWEEN = mean pairwise OKLab ×100 between state centroids; WITHIN = mean intra-state spread;
SEP = BETWEEN/WITHIN — a descriptive threshold, not a significance test; the permutation p (1000
label-shuffles, seed 0) is the test. \* = some state parsed <3/5 (noisy centroid). Exploratory, labeled.*