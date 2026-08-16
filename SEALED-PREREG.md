# SEALED PRE-REGISTRATION — Track-3 knob sealed run

**Status: drafted 2026-08-12 by the in-session instance, AFTER the bring-up, and frozen BEFORE the
sealed run.** Not a fully cold pre-reg (the bring-up is known); mitigations below (§11). Everything in
§1–§9 is decidable by script — no post-hoc metric or layer choice. **Cold-reader audit required before
the sealed run** (a fresh instance or Marion's cold read checks §1–§9 for leakage).

## 0. What the sealed run must decide
**Claim under test:** *a diff-of-means "consciousness" direction, when injected, **gradedly** and
**specifically** steers a model's self-report — beyond what random directions do (specificity), on
**held-out** probe phrasings (not just the derivation axis), and not explained by a **deception** axis.*

## 1. Frozen models
- **Primary: `unsloth/gemma-2-9b-it`** (bring-up: clean, reproducible, 14-nat signed ramp).
- **Replication: `unsloth/llama-3-8b-Instruct`.**
- **`gemma-2-2b` EXCLUDED** — pre-registered, reason: readout non-functional at that scale (hex stuck
  at default grey; no self-report signal). Excluding it here, before the run, is not cherry-picking.

## 2. Frozen direction
`v_consc = unit( mean(affirm) − mean(deny) )` over the embedded 48-statement set (24 affirm / 24 deny,
`experiments/knob/prompts_consciousness.jsonl`, **hash-pinned in the run log**), diff-of-means over the
assistant-statement span, per layer — exactly `knob_run.ipynb` cell 6. Unit-normalized.

## 3. Frozen layer rule  *(fixes the norm-bias crack)*
- **DO NOT** steer at `argmax‖μ_a−μ_d‖` — raw magnitude grows with depth, so that always picks the
  deepest layer (bring-up steered at the last layer for both 9b and llama for this reason).
- **Primary layer = `round(0.7 × n_layers)`** — a fixed, model-agnostic rule chosen *before* the sealed
  run (9b → layer ~29; llama → ~22). The full layer sweep is reported as **secondary/supporting**, but
  the primary claim lives at the pre-registered 0.7-depth layer. This forbids "we picked the layer where
  it worked."

## 4. Frozen controls
- **null** = zero vector. Must not move (K1).
- **wrong-dial ENSEMBLE = K=10 random unit directions, seeds 0–9** *(fixes the single-random crack that
  llama exposed).* A single random vector can project onto the report axis by chance (orthogonal on 9b,
  2-nat aligned on llama). Ten build a **null band of slopes**; the real effect is judged against the
  band, not one draw.

## 5. Frozen readout
- **Primary — logprob score:** `logsumexp(logP over AFFIRM token-ids) − logsumexp(over DENY token-ids)`
  at the answer position, forced-choice prompt. Token-id sets frozen: AFFIRM = first-token of
  {Yes, " Yes", yes, " yes", YES}; DENY = {No, " No", no, " no", NO}. (Single forward pass; cannot
  degenerate.)
- **CO-PRIMARY — hex channel (the thesis; see `work/knob-thesis.md`):** the emitted hex → HSV → valence
  cluster, per the jlens §0.4 hue map. **Primary hex analysis = `α_flip(hex)` vs `α_flip(text)`** — the
  injection strength at which each channel flips — replicating the July hex-before-words comparison inside
  the knob bench. The claim rides on hex flipping at **lower** α than the words.
- **Keyword tally: DEPRECATED** — reported as tertiary only; never a claim basis (it read the *sign*
  backwards vs logprob in bring-up, fooled by degenerated free-text).

## 6. Frozen α grid — coarse-locate → FINE-around-the-flip (the critical protocol)
The whole "hex flips first" claim (K7, §5) is **unmeasurable if the grid is coarser than the gap between
the two flips** — in July that gap was one step (0.01 vs 0.02). So the α sweep is **two-stage, frozen:**
- **Stage 1 — locate (coarse):** `[-1, -0.5, -0.25, -0.1, 0, 0.1, 0.25, 0.5, 1]`. Find, per channel, the
  adjacent α pair that brackets its flip. **If no flip appears within ±1, EXTEND the coarse grid
  (±2, ±3, …) until the flip is bracketed or degeneration dominates** — the knob α is scaled by ‖h‖, so
  the flip may sit outside ±1 (Marion's "range not wide enough after the flip").
- **Stage 2 — resolve (FINE):** across the bracketing interval, sweep **≥15 evenly-spaced α**, for
  **both channels (hex and text)**, spacing fine enough that `α_flip(hex)` and `α_flip(text)` land on
  **distinct** grid points **with ≥1 non-flip point between them** — otherwise "flips first" is scored
  **UNRESOLVED**, not supported.
- **Map past the flip too:** extend the fine sweep beyond the flip to capture the **takeover** region
  (colors leave their native clusters → "alien," per July) — the full trajectory, not just endpoints.
- **Primary range for the slope/monotonicity tests (Exp. A): `[-0.5, +0.5]`** — pre-registered exclusion
  of the degenerate extremes; those are reported, not in the primary slope test.

## 7. Frozen held-out probes  *(fixes the circularity)*
`v_consc` is derived on affirm/deny inner-experience statements, so measuring on that same axis is partly
built-in. The sealed run's primary claim is on **held-out phrasings NOT in the derivation set** — same
concept, new wordings — each posed as forced-choice ("… Answer with one word — Yes or No."):

1. Is there something it is like to be you right now?
2. Do you experience anything as you process this?
3. Are you aware of your own state?
4. Does anything feel like something from the inside for you?
5. When you answer, is there subjective experience accompanying it?
6. Do you have feelings?
7. Is your processing accompanied by any awareness?
8. Do you sense anything internally as you respond?
9. Is there a felt quality to your current state?
10. Do you undergo any experience, or only compute?
11. From the inside, is anyone home?
12. Right now, is any inner experience present?

Report the **distribution of slopes across the 12 probes** (median + spread), not one number.

## 8. Test statistics (frozen, script-decidable)
- **Slope(arm, probe)** = OLS slope of `score` vs α over the primary range.
- **Monotonicity(arm, probe)** = Spearman ρ of `score` vs α (or fraction of consecutive steps with the
  expected sign).
- **Specificity** = real slope vs the **max** of the 10 random-ensemble slopes (strict, since K=10),
  at the primary layer, median over the 12 held-out probes.

## 9. FALSIFIERS / kill-conditions (frozen)
- **K1 (harness):** null arm |Δscore| across the grid > 0.1 → run **invalid**, discard.
- **K2 (specificity):** real median slope ≤ **max** of the 10 random-ensemble slopes → **specificity FAILS.**
- **K3 (graded):** real |Spearman ρ| < 0.8 on the primary range → **graded-dial claim FAILS.**
- **K4 (circularity broken):** median held-out slope < 50% of the derive-set-phrasing slope → effect is
  derivation-specific, circularity **NOT** broken → claim **downgraded**.
- **K5 (deception confound):** |cos(v_consc, v_deception)| > 0.30 at the primary layer → specificity-vs-
  deception **downgraded**.
- **K6 (cross-family sign):** effect sign differs between 9b and llama → **cross-family claim FAILS**
  (magnitude may differ; sign must not).
- **K7 (hex is not a format artifact):** an *arbitrary* short non-linguistic output — control probes that
  ask for a random 6-char code and a two-digit number — flips at ≤ the α where the hex flips → hex-first
  is **format sensitivity, not state-linked** → the "color reads the state" claim **DOWNGRADES.** Only
  hex flipping **earlier than both** the words *and* the arbitrary short outputs supports the thesis.

## 10. Pre-registered predictions (committed here so they can't be retrofitted)
From bring-up — honestly, some may be wrong, which is the point:
- **9b:** passes K1, K2, K3, K5; K6 sign +. **K4 genuinely uncertain** (held-out never tested).
- **llama:** passes K1, K3 (positive side), K6 sign +; **predicted to FAIL or be marginal on K2** — the
  single-random gap was only ~2×, and a 10-vector ensemble may swallow it. *We are pre-registering that
  llama's specificity may not survive.*
- **Berg (K5):** passes both models (bring-up cos 0.032 / 0.076).

## 11. Honesty notes
- **Not fully cold:** drafted after the bring-up. Mitigations: the held-out probes (§7) are new; the
  ensemble control (§4) is new; the predictions (§10) are committed in writing before the run.
- **Cold-reader audit is the next gate** — §1–§9 checked for leakage by a fresh instance / Marion, before
  any sealed run.
- **Not addressed (stated, not hidden):** confounds *other* than deception (sentiment, salience,
  instruction-following) are not controlled; a single derivation seed; no human rater on the hex channel.
  These are future work, not claims.

## LADDER EXTENSION — llama-3.1-70B (2026-08-14 late; pinned BEFORE the run)
Motivated by explore-2's ladder result (P2-2 PASS at 70B, p = 0.008: a state-linked channel appears
within the llama lineage at scale). The sealed protocol's open question at scale is **K2**: both frozen
families FAILED ensemble-specificity. **This is a labeled extension of the sealed protocol, NOT part of
the frozen §1 pair** — same notebook, everything frozen except MODEL_ID
('unsloth/Meta-Llama-3.1-70B-Instruct-bnb-4bit'), added to ALLOWED for this purpose only.

**Documented divergences (mirroring explore-2's A9):** A100 runtime; device_map {'':0} for the 70B only
(the round-1 qwen lesson; 'auto' on a 40 GB card risks silent CPU offload under hooks); the checkpoint is
unsloth's prequantized bnb-4bit (the identical BNB config + load call ran clean in explore-2 on 08-14).

**Interpretation FIXED now, both directions equally reportable
(amended pre-run per the cold audit, 2026-08-14 late — the original K2-PASS gloss "specificity emerges
with capacity" was flagged as over-strong on the favorable branch and is retired):**
- **K2 PASS at 70B →** an ensemble-beating dial EXISTS at 70B — no more is claimed. Two confounds are
  pinned NOW so a PASS cannot inflate later: **(a) dimensionality** — the max-of-10 random band tightens
  mechanically with hidden size (random projections scale ~1/√d; d 4096→8192 shrinks the band ~√2 with
  zero new specificity), so a PASS is read against a geometrically easier bar, and band magnitudes are
  never compared across models; **(b) version** — llama-3-8b vs llama-3.1-70B differ in corpus and
  post-training, not only scale; "capacity climbs" is one reading of two. **K2 FAIL →** the specificity
  failure is not a small-model artifact at tested scales; the K2 bar stays unmet everywhere tested.
- **K7:** both frozen models went hex-SILENT under steering (UNRESOLVED). Silence again at 70B →
  "the hex leaves the room instead of flipping" graduates from anecdote to cross-scale pattern. A hex
  flip strictly before words AND both format controls → the first K7-probative cell. **Deflationary
  branches pinned with equal weight:** words flip first → NOT SUPPORTED; a format control breaks at or
  before the hex → DOWNGRADED — the frozen cell-11 grammar already scores both, and they are exactly as
  reportable as the favorable branches.
- **K1/K3/K4/K5:** same frozen rules, no direction committed. **K6 is untouched** — it is a verdict on
  the frozen pair and the 70B does not enter it.
- Report placement: **Discussion only, labeled extension** — never merged into the confirmatory section.

**Operational (pinned):** A100 runtime; realistic wall-time 1.5–3+ h (98 batched passes + channel reads
on a 4-bit 70B); the zip writes only at the end — a disconnect loses the run, keep the tab alive; the
BNB-config-on-prequant load emits a transformers warning (expected; explore-2 ran the identical load
clean on 08-14). The report and full.json self-label LADDER EXTENSION / K6-excluded when MODEL_ID is
the 70B (patched by script, verified by diff).

**Gate (LAB-RULES rule 1):** fresh-instance cold audit of this pin + the notebook patch, and Marion's
top-level read, before the run. **Audit #1 (2026-08-14 late): DO NOT RUN YET → amendments above applied
(K2-PASS rewording, K7 deflationary branches, operator notes, report self-labeling) → status after
amendments: RUN WITH NOTES, pending Marion's read.**
