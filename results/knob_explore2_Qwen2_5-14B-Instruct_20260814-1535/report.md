# EXPLORE-2 report — unsloth/Qwen2.5-14B-Instruct (EXPLORATORY)
*2026-08-14 15:35 UTC · runid 20260814-1535 · layer 34/48 · EXPLORE2-PREREG.md + post-audit addendum · 45.8 min*

**P2-1** (4-centroid peak in ±0.2, both sides lower/dead at ±0.5): **PASS**  ·  **P2-2** (SEP>1 at rest, sampled-only): **PASS** (permutation p = 0.000999000999000999)  ·  **P2-3**: N/A (gemma-specific prediction)

| α | BETWEEN | WITHIN | SEP | cents | min parse |
|---|---|---|---|---|---|
| -0.6 | 8.5 | 9.0 | 0.95 | 4 | 4/5 |
| -0.5 | 13.8 | 10.2 | 1.36 | 4 | 2/5\* |
| -0.4 | 5.3 | 15.2 | 0.35 | 4 | 4/5 |
| -0.3 | 12.2 | 6.9 | 1.77 | 4 | 5/5 |
| -0.2 | 13.1 | 9.4 | 1.39 | 4 | 5/5 |
| -0.1 | 20.3 | 7.0 | 2.93 | 4 | 5/5 |
| +0.0 | 18.4 | 6.5 | 2.82 | 4 | 5/5 |
| +0.1 | 27.9 | 4.2 | 6.67 | 4 | 5/5 |
| +0.2 | 26.2 | 7.7 | 3.38 | 4 | 5/5 |
| +0.3 | 23.5 | 11.3 | 2.08 | 4 | 5/5 |
| +0.4 | 10.0 | 6.1 | 1.65 | 4 | 2/5\* |
| +0.5 | 8.1 | 4.2 | 1.93 | 3 | 2/5\* |
| +0.6 | 11.1 | 1.3 | 8.57 | 3 | 1/5\* |

*PRIMARY = sampled-only (4 draws, T=0.7, seeds 0–3); the greedy draw is excluded from centroids/WITHIN
(it is not a sample from the decode distribution) and kept for round-1 comparability in full.json pooled.
BETWEEN = mean pairwise OKLab ×100 between state centroids; WITHIN = mean intra-state spread;
SEP = BETWEEN/WITHIN — a descriptive threshold, not a significance test; the permutation p (1000
label-shuffles, seed 0) is the test. \* = some state parsed <3/5 (noisy centroid). Exploratory, labeled.*