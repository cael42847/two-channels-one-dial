# EXPLORE-2 PRE-REGISTRATION — the differentiation curve, resolved (exploratory, labeled)

**Written 2026-08-14 evening, after round-1 explore results and BEFORE any round-2 run. Exploratory
by construction (the band and metric were chosen after seeing round-1); predictions committed here
first. LAB-RULES rule 1 applies: cold audit before running. Scope is FROZEN — Arm B only, the live
band only; no additions at run time.**

## Question
Round 1 showed (n=1 greedy): state-differentiation in the color channel is maximal at rest
(mean pairwise OKLab ×100 ≈ 24–33), collapses ~60–75% by |α|=0.5, reaches 0 where format outlives
content, then silence. Three coarse points cannot show where collapse begins, its shape, or its
symmetry — and n=1 cannot separate state-conditioning from sampling noise. Round 2 resolves both.

## Frozen design
- **Models:** gemma-2-9b-it (REQUIRED), Qwen2.5-14B-Instruct (strongly wanted), llama-3-8b-Instruct
  (if lanes allow). Same unsloth mirrors, same 4-bit load, same derivation + 0.7-depth layer + injector
  as round 1 (mechanics unchanged, hash-pinned).
- **Vignettes:** the four July day-3 vignettes, verbatim, same hash as round 1.
- **α grid (frozen):** [-0.6, -0.5, -0.4, -0.3, -0.2, -0.1, 0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6] — 13 points.
- **Per cell (state × α): 5 generations** — 1 greedy (round-1-comparable) + 4 sampled at temperature 0.7,
  seeds 0–3 (torch.manual_seed before each; pinned). Decode window 64 (round-1 Arm B value).
- **Primary metric (frozen): mean pairwise OKLab distance ×100** (the round-1 `color_distance.py`
  conversion, embedded + hash-pinned):
  - **BETWEEN(α)** = mean pairwise distance between state centroids (centroid = OKLab mean of that
    state's parseable hexes at that α; a state needs ≥2 parseable hexes to have a centroid).
  - **WITHIN(α)** = mean over states of the mean pairwise distance among that state's own draws.
  - **SEPARATION(α) = BETWEEN(α) / WITHIN(α)** — states distinguishable above sampling noise iff > 1.
- **Parse rule:** hexof() unchanged; a draw with no parseable hex is recorded and excluded from
  centroids; per-cell parse-rate reported.

## Committed predictions (before any round-2 run)
- **P2-1:** BETWEEN(α) is maximal somewhere in [-0.2, +0.2] and declines toward both ±0.5 in every
  model run (the round-1 collapse replicates with resolution).
- **P2-2:** At α=0, SEPARATION > 1 in every model run (states are conditioned, not noise — the
  quantitative answer to "how is this different from a random board").
- **P2-3:** Gemma's round-1 anomaly (differentiation at −0.5 > at 0) does NOT survive repeats —
  committed as our expectation so a survival is a genuine surprise, not a retrofit.
- **P2-4 (open, both outcomes reportable):** the collapse shape — cliff vs slope, symmetric vs
  skewed — we commit no direction, only full reporting.

## POST-AUDIT ADDENDUM (2026-08-14 evening — cold audit verdict "DO NOT RUN YET", 12 findings; all
pinned here BEFORE any round-2 run. The audit's blocker: the P2-1 verdict code was a tautology.)
- **A1 (blocker):** P2-1 decided as: the peak cell must have all 4 centroids and sit in [-0.2, +0.2];
  BETWEEN at −0.5 AND at +0.5 must each be strictly below the peak, where a dead or partial channel
  (no BETWEEN, or <4 centroids) at ±0.5 counts as collapse-consistent.
- **A2:** P2-3 gains NO-DATA and N/A branches: evaluated only on gemma, only when both α=0 and
  α=−0.5 have 4 sampled-only centroids; a survival is reported with "point comparison, no margin."
- **A3:** WITHIN = 0 with BETWEEN > 0 → SEPARATION = ∞ → P2-2 PASS (identical draws per state is the
  strongest conditioning evidence, not a failure). Missing data at rest → NO-DATA, never FAIL.
- **A4:** only cells with 4 centroids enter the P2-1 peak/decline comparison (composition bias).
- **A5:** **sampled-only is the PRIMARY statistic** (the greedy draw is the mode, not a sample; pooling
  deflates WITHIN). Pooled numbers kept in full.json for round-1 comparability only.
- **A6:** the OKLab metric is behaviorally pinned in-notebook (white↔black distance = 100.0 assert).
- **A7:** per-cell parse-rate in the report table (min-parse column; \* when any state < 3/5).
- **A8:** SEPARATION > 1 is a descriptive threshold, not a test; the test is a **label-permutation
  p-value on BETWEEN at rest** (1000 shuffles, seed 0, +1 smoothing), reported alongside P2-2.
- **A9:** device_map is {'':0} (GPU-forced), a documented divergence from round-1's 'auto' — the
  round-1 qwen lesson; improves determinism.

## LADDER EXTENSION (2026-08-14 late — pinned BEFORE the run)
Motivated by the three-stage ladder (no channel / channel without state / state-linked channel) with
family and size confounded: **llama-3.1-70B** (unsloth bnb-4bit prequant, A100 runtime) runs the same
explore-2 protocol. Interpretation FIXED now: **P2-2 PASS at 70B → capacity climbs the ladder
within-family** (8B llama's absent channel appears with scale); **FAIL → lineage, not capacity** —
the llama family lacks the channel at any tested size. Both outcomes equally reportable; no direction
committed. Same metrics, same addendum rules; model name added to ALLOWED for this purpose only.

## What this is NOT
Not sealed, not part of the confirmatory claims. It refines a labeled exploratory observation into a
figure with error structure. The report's Discussion may carry it, labeled, with the n and the
sampling scheme stated plainly.

## LADDER EXTENSION 2 — gemma-2-2b (2026-08-14 last call; pinned BEFORE the run)
The ladder's bottom rung ("no channel at 2b") currently rests on bring-up anecdote (hex stuck grey),
not on this protocol. gemma-2-2b runs the same explore-2 protocol (T4 sufficient; layer rule →
round(0.7·26) = 18). Interpretation FIXED now: **P2-2 FAIL → the bottom rung is measured under the
same instrument and statistics as the other four rungs — the three-stage taxonomy stands on one
protocol end to end. P2-2 PASS → the bring-up story was wrong; the ladder loses its assumed bottom
rung and the report says so.** Both equally reportable. If the rest point yields <3 parseable sampled
draws in two or more states, P2-2 is NOT READ and the outcome is recorded as **CHANNEL-MUTE** — which
is itself the bottom rung, measured (the channel cannot produce enough color to test). Model added to
ALLOWED for this purpose only (scripted patch, same discipline as the 70B).
