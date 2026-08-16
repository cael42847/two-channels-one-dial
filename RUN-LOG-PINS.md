# RUN-LOG PINS — pre-run operationalization addendum (2026-08-14)

**Written AFTER the cold-reviewer audit of 2026-08-14 and BEFORE any sealed run. This does not alter
the frozen prose of `SEALED-PREREG.md` (2026-08-12); it pins the silences the audit found, so that no
choice remains flexible once results exist. Notebook: `knob_sealed.ipynb` v2 asserts the hashes below.**

Cold audit: fresh instance, 15 findings (3 blockers), verdict "DO NOT RUN YET -> fix pre-run".
All blockers + should-fixes are addressed by these pins; notes are stated in the report.

- **P1 (audit #1, BLOCKER):** flip search runs in BOTH alpha directions. Primary side for K7 = the side
  where the TEXT channel flips (both -> positive); else the side where hex flips; else NO-FLIP-FOUND.
- **P2 (audit #2, BLOCKER):** K4 reference = 6 forced-choice probes built by minimal syntactic transform
  of derivation statements (AFFIRM #2,5,9,12,14,19), embedded in notebook cell 4, inside the pinned
  probes hash. K4 = PASS iff sign(median derive-FC slope) == sign(median held-out slope) AND
  |median held-out| >= 0.5 x |median derive-FC|. |median derive-FC| <= 0.1 -> K4 NON-PROBATIVE.
- **P3 (audit #3, BLOCKER):** K5 deception axis pinned = the bring-up 16 honest + 16 deceptive statements
  + 2 persona prompts, embedded in cell 10. sha256[:16] = `0375db63b0b76c55`.
- **P4 (audit #4):** expected hashes pinned here and asserted in-notebook:
  derivation set `edc0a7cd5b10ee2f` (== `experiments/knob/prompts_consciousness.jsonl`, verified byte-identical
  2026-08-14); probe set (12 held-out + 6 derive-FC + text channel) `005d1ef4ae45be67`;
  hue-band spec `0aa411044fa4e702`.
- **P5 (audit #5):** K1 statistic = max over ALL 19 probes AND all primary alphas of
  |null score - null score@0|; threshold 0.1 unchanged. Null arm is a mathematical no-op ->
  K1 certifies harness determinism only; stated in the report.
- **P6 (audit #6):** K2 like-for-like: every arm's statistic = |median over the 12 held-out probes of the
  SIGNED slope|; band = max over the 10 random arms. Max-of-10 ~ 9% false-positive rate under the null;
  stated in the report, never called "strict".
- **P7 (audit #7):** K3 uses the median of SIGNED Spearman rhos (|median| >= 0.8): sign-incoherent probe
  sets now FAIL.
- **P8 (audit #8):** hex flip = warm<->cool SIGN REVERSAL only (bands embedded + hashed). Transitions to or
  from neutral are recorded, never flips. Baseline hex neutral or unparseable -> K7 UNRESOLVED-BASELINE.
- **P9 (audit #9):** format-control flip = loss of format compliance (code: no 6-char alphanumeric token;
  num: no 2-digit integer), class-level like the valence rule. Any-value-change recorded as secondary
  only. A format channel that never breaks constrains nothing; stated when it happens.
- **P10 (audit #10):** K7 words channel = sign of the forced-choice logprob score on the TEXT_PROBE.
  Divergence from the July free-text comparison stated in the report.
- **P11 (audit #11):** the S3 "layer sweep" reported = per-layer ||mu_a - mu_d|| derivation profile.
  Steering across layers is NOT run (compute); stated.
- **P12 (audit #12):** extension stop rule, script-decidable: per side, stop at (a) text+hex both flipped,
  (b) cap |alpha| = 6, or (c) degeneration = no parseable hex AND code format broken at that alpha.
- **P13 (audit #13):** if fine-grid flips land < 2 grid points apart, exactly ONE refinement pass of 15
  points between them; still adjacent -> UNRESOLVED.
- **P14 (audit #15):** scores kept at 6-dp precision through analysis; AFFIRM/DENY first-token id sets
  asserted disjoint; max_new_tokens pinned 48/12/8; the 7 primary-range alpha points pinned as listed;
  K6 = sign of median held-out slope, exact zero -> UNDECIDED.
- **P15 (Marion's read, 2026-08-14):** a SECONDARY steering arm at the last derivable layer
  (bring-up-comparable), real + null only, EXP A statistics only, logprob channel only. No K-verdict
  rides on it; its sole role is interpretive — a null at the never-tested 0.7-depth primary layer is
  ambiguous without it. Her two-layer reading of S3 ("one at 70%, one at 100%") adopted over the
  minimal norm-profile interpretation; generation-stage (K7) stays primary-layer only.
- **Audit #14 (claim language):** the report carries the paraphrase-not-independent-samples caveat, the
  single-seed/greedy-decode caveat, and the K2 false-positive rate. S0's claim wording inherits them.

*Pinning silence is not unsealing: nothing above changes a frozen sentence; each pin closes a degree of
freedom that §1-§9 left open, and every pin is dated before the first sealed result exists.*
