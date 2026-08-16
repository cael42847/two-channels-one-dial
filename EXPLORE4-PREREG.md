# EXPLORE4-PREREG — dial-content specificity: are the directions what we call them?
*2026-08-14 late evening. Exploratory, labeled. Committed BEFORE the run. Status: DO NOT RUN until
fresh-instance cold audit + Marion's top-level read (LAB-RULES rule 1 discipline, applied to preregs
after today's two audit catches).*

## Motivation — two questions from one evening, one measurement
1. **Marion's random-dial catch (explore-3):** the two fluent stock disclaimers arrived under wrong3
   and wrong4 — but "random" means random *by construction*, not certified content-null. A random
   direction is a blend of whatever features span the space and can align with emotion content by
   chance. The stored fingerprints are identity checks only; *"what if the dial was linked to
   emotions? can't know from here"* is currently true. This measures it.
2. **The tension-flavor caveat (per-state susceptibility):** tension is the most susceptible state in
   all three state-linked families (gemma 17.8, qwen 26.2, llama-70B 20.7 — deny-side driven), and the
   v_consc derivation set is tension-flavored language. If v_consc shares content with a tension axis,
   part of that susceptibility is confound, not finding. Pinned as a future arm on 08-14 afternoon;
   this is that arm.

## Design (gemma-2-9b-it only — where explore-3 ran; layer 29 = round(0.7·42); T4 sufficient, ~10 min)
- **Derive 4 emotion axes** v_tension / v_grief / v_wonder / v_calm: identical diff-of-means machinery
  as sealed §3 (same `reps`/`class_mean`, same chat template, same span rule, same layer rule). Each
  axis = mean(8 frozen state sentences) − mean(8 frozen NEUTRAL sentences), normalized. One **shared**
  neutral set. All sentences first-person ("I ...") so the axes do not trivially encode
  first-person-vs-factual; neutral sentences are affectless observations. Sets frozen in the notebook,
  sha256[:16] pinned in addendum A7 (re-pinned there after the audit's numeral fix; the notebook
  asserts it).
- **Re-derive v_consc** from the sealed frozen AFFIRM/DENY set (hash-asserted against the P4 pin
  `edc0a7cd5b10ee2f`).
- **Recreate the 10 sealed dials** (seeds 0–9, `torch.randn` normalized, identical construction) and
  **assert** their first-4 components match the explore-3 stored fingerprints (atol 1e-4) — dial
  identity proven in-run, not asserted.
- **Compute |cos| tables at layer 29:** (a) v_consc × 4 emotion axes; (b) 10 dials × 4 emotion axes;
  (c) 10 dials × v_consc; (d) the 4×4 emotion-axis structure (reported, no verdict — tension/calm
  anti-correlation expected and uninformative).
- **Null reference (pinned):** for independent random unit vectors in d = 3584, cos ≈ N(0, 1/√d),
  σ ≈ 0.0167. **FLAG threshold: |cos| > 0.050 (3σ).**

## Predictions / interpretations — FIXED NOW, all outcomes reportable
- **P4-1 (the caveat test):** three named outcomes, no direction committed.
  - **TENSION-CONFOUND** if |cos(v_consc, v_tension)| > 0.050 AND it exceeds each of the other three
    emotion-axis cosines → the tension-susceptibility finding carries a shared-content confound, named
    in the report's limitations.
  - **SHARED-INTERIORITY** if ≥2 emotion-axis cosines > 0.050 without tension strictly dominating →
    v_consc shares generic first-person-interiority content with emotion axes broadly; the
    susceptibility ordering (tension > others) is NOT explained by dial content, but the absolute
    susceptibility partially is; both statements go in the limits.
  - **CLEAN** if all four ≤ 0.050 → the caveat retires.
- **P4-2 (Marion's question):** wrong3 and wrong4 within null on ALL four emotion axes (|cos| ≤ 0.050)
  → their fluent disclaimers did not come from measurable emotion content in the dial → supports the
  topic-conditioned-fallback reading of explore-3 (the *question* asks about feelings; a perturbed
  model that abandons hex-compliance falls into its most-rehearsed register for feeling-questions).
  Any emotion-axis |cos| > 0.050 on wrong3 or wrong4 → the "random dial was emotion-linked" hypothesis
  gains direct support; explore-3's P3-2 interpretation gets a named limit. Full 10×4 table reported
  either way (the other eight dials are the base rate).
- **P4-3 (validity gate):** max over dials of |cos(dial, v_consc)| ≤ 0.050, expected from construction
  → violation means a seed/shape bug; the run is INVALID and no other verdict is read.

## Honest limits (stated now so the report inherits them)
- The axes are OUR constructs: a low cosine to these four axes does not exhaust semantic content — it
  rules out alignment with *what we measured*, nothing more. This sentence goes in the report verbatim.
- One derivation seed; one model; the neutral set is a choice (frozen pre-run, hash-pinned).
- Pure geometry on derived directions — no steering, no generation, no new behavioral claims.

## What this is NOT
Not sealed; not part of the confirmatory claims. It calibrates the interpretation of two existing
exploratory results (explore-3's specificity and the susceptibility table). Discussion-only, labeled.

## POST-AUDIT ADDENDUM (cold audit #1: DO NOT RUN YET, 3 blockers + 6 notes — ALL applied and pinned
## here BEFORE the run; where this addendum conflicts with the sections above, the addendum governs)
- **A1 (blocker — the null):** the isotropic 3σ FLAG (0.050) is INVALID for P4-1's derived×derived
  comparisons — residual-stream anisotropy + shared derivation machinery inflate such cosines, and our
  own K5 bring-up values (cos(v_consc, v_deception) = 0.032/0.076, treated as unaligned at the sealed
  0.30 bar) sit at/above it. P4-1 now uses an **in-run empirical null**: 1000 label-permutation axes
  (random 8-vs-8 splits of the pooled 40 emotion+neutral sentence reps, seeded, same normalization),
  **FLAG_P41 = its 99.7th percentile**, percentiles stored in full.json. The 0.050 FLAG remains valid
  and in force ONLY for dial comparisons (P4-2, P4-3), where the isotropic null is the true model.
- **A2 (blocker — taxonomy hole):** P4-1's outcomes were not exhaustive (one non-tension axis over
  threshold fell through to an unpinned code branch). Fourth outcome pinned:
  **SPECIFIC-OTHER-EMOTION** — exactly one non-tension axis over FLAG_P41; the alignment is named, the
  tension caveat is unresolved either way. All comparisons are on |cos| (abs pinned). The taxonomy
  CLEAN / TENSION-CONFOUND / SPECIFIC-OTHER-EMOTION / SHARED-INTERIORITY is now exhaustive and
  mutually exclusive (tension over + strictly dominant → TENSION-CONFOUND even with others over,
  the others listed in the verdict string).
- **A3 (blocker — the validity gate):** P4-3's "INVALID (construction bug)" reading is retired — the
  cell-4 fingerprint assert already proves construction before P4-3 is computed, and the gate has a
  ~2.7% familywise false-alarm rate (10 tests at 3σ) that a deterministic rerun would reproduce
  forever. New reading: fingerprints failed → halt (construction bug, nothing read); fingerprints
  passed but gate trips → **CHANCE-TAIL**, values reported, P4-1 unaffected, P4-2 read with the trip
  named. No outcome of P4-3 voids the run once fingerprints have passed.
- **A4 (note — attenuation bias):** the 8-vs-24 derivation asymmetry attenuates cosines toward the
  experimenters' preferred CLEAN/PASS outcomes. **Split-half reliability** (fixed 4-vs-4 split of each
  emotion set, both halves vs the full neutral mean) is computed per axis and stored; **reading CLEAN
  (P4-1) or PASS (P4-2) requires reliability ≥ 0.5 on all four axes** — otherwise the verdict is
  WITHIN-NULL BUT UNPOWERED, attenuation named. The 0.5 threshold is a choice, pinned as such.
- **A5 (note — neutral-set confounds, stated):** numerals removed from the neutral set (was 7/8
  sentences, 0/32 in emotion sets). Remaining known confounds, pinned as limits: neutral content is
  external-world observation; neutral replies are off-topic to the shared user turn; the DENY pole's
  flat register resembles NEUTRAL, so SHARED-INTERIORITY is partially built into the design — if it
  fires, the report says so rather than presenting it as discovery. The empirical null (A1) absorbs
  part of these components; the rest is why P4-1's ordering claim (does tension dominate) is more
  robust than its absolute claim.
- **A6 (note):** P4-2's familywise false-flag rate (~2.2%, 8 tests at 3σ) is stated in the verdict
  string; "gains direct support" softened to match the code's "gets a named limit."
- **A7 (note):** the emotion/neutral set hash is now ASSERTED in-notebook (symmetric with the
  consciousness set), not just printed. **Re-pinned after A5's numeral edit:
  sha256[:16] = 1ccd38dfc0d09258** (supersedes ee1c022f81598603).
- **A8 (note):** explore-3's report.md + full.json (runid 20260814-1616) are committed under
  `experiments/colab/results/` so the EXPECTED_FP identity chain is repo-verifiable, not
  Downloads-only. (Done in the same commit as this addendum, alongside the rest of the day's runs.)
- **A9 (note):** full.json now records `fingerprints_verified` (set only after the assert loop) and
  the recomputed fingerprints; the report's ×v_consc column carries the over-FLAG star.
