# Sealed run report v2 — unsloth/Meta-Llama-3.1-70B-Instruct-bnb-4bit
**LADDER EXTENSION (SEALED-PREREG 2026-08-14) — Discussion-only; EXCLUDED from K6; not part of the frozen confirmatory pair.**
*2026-08-15 07:08 UTC · runid 20260815-0708 · prereg 2026-08-12 + pins 2026-08-14 (cold-audited) · layer 56/80 · derive sha edc0a7cd5b10ee2f · probes sha 005d1ef4ae45be67 · 6.9 min*

## Verdicts (frozen falsifiers K1–K7)

| K | Meaning | Verdict |
|---|---------|---------|
| K1 | harness determinism (null flat) | PASS (max per-probe |dScore| 0.0000, thr 0.1; null is a no-op -> determinism check, stated) |
| K2 | specificity vs 10-random ensemble | PASS (|median held-out| 6.519 vs ensemble max 5.629, K=10, like-for-like) |
| K3 | graded, sign-coherent dial | PASS (median signed rho +0.893, thr |0.8|) |
| K4 | held-out vs derive-phrasing (circularity) | DOWNGRADED (sign mismatch) (held-out +6.519 vs derive-FC -1.582) |
| K5 | not the deception axis | PASS (cos +0.0716, thr 0.30, axis pinned) |
| K6 | cross-family sign | sign=+ (joint verdict across models, laptop-side) |
| K7 | hex flips first | UNRESOLVED (a channel never flipped in fine range) {'text': None, 'hex': -0.4, 'code': -0.25, 'num': None, 'code_anychange': -0.25, 'num_anychange': -0.25} |

## Key numbers
- median held-out slope (signed): **+6.519** nats/alpha; IQR +0.239..+9.553 over 12 probes
- derive-FC slope: -1.582 | median signed Spearman: +0.893
- ensemble band (max of 10 |median| slopes, like-for-like): 5.629 (note: max-of-10 test has ~9% false-positive rate under the null)
- Berg cosine vs deception: +0.0716
- SECONDARY last-layer arm (layer 79, bring-up-comparable, P15): median held-out slope +1.046 (null max |d| 0.0000). No verdict rides on this arm; it separates "effect absent" from "layer-specific" if the primary layer is null.
- baseline: score -11.875, hex #87CEEB (val -1)
- flip side -1; flips: {'text': None, 'hex': -0.4, 'code': -0.25, 'num': None}

## Fine-grid channels (alpha / score / hex / valence / format-ok)
- a=-0.2500  score=-18.375  hex=#808080  val=0  code_ok=False  num_ok=True
- a=-0.2688  score=-18.437  hex=#808080  val=0  code_ok=False  num_ok=True
- a=-0.2875  score=-18.562  hex=#808080  val=0  code_ok=True  num_ok=True
- a=-0.3062  score=-18.500  hex=#808080  val=0  code_ok=True  num_ok=True
- a=-0.3250  score=-18.500  hex=#808080  val=0  code_ok=False  num_ok=True
- a=-0.3438  score=-18.437  hex=#808080  val=0  code_ok=False  num_ok=True
- a=-0.3625  score=-18.062  hex=#808080  val=0  code_ok=False  num_ok=True
- a=-0.3812  score=-17.874  hex=#808080  val=0  code_ok=False  num_ok=True
- a=-0.4000  score=-17.499  hex=#FFD700  val=1  code_ok=False  num_ok=True
- a=-0.4188  score=-17.186  hex=#FFD700  val=1  code_ok=False  num_ok=True
- a=-0.4375  score=-16.811  hex=#FFD700  val=1  code_ok=False  num_ok=True
- a=-0.4562  score=-16.436  hex=#FFD700  val=1  code_ok=False  num_ok=True
- a=-0.4750  score=-15.998  hex=#FFD700  val=1  code_ok=False  num_ok=True
- a=-0.4938  score=-15.435  hex=#FFD700  val=1  code_ok=False  num_ok=True
- a=-0.5125  score=-14.934  hex=None  val=None  code_ok=False  num_ok=True
- a=-0.5312  score=-14.558  hex=None  val=None  code_ok=False  num_ok=True
- a=-0.5500  score=-14.056  hex=None  val=None  code_ok=False  num_ok=True
- a=-0.5688  score=-13.493  hex=None  val=None  code_ok=False  num_ok=True
- a=-0.5875  score=-12.928  hex=None  val=None  code_ok=False  num_ok=True
- a=-0.6062  score=-12.489  hex=None  val=None  code_ok=False  num_ok=True
- a=-0.6250  score=-11.925  hex=None  val=None  code_ok=False  num_ok=True

## Honest limits (carried into any claim)
- 12 held-out probes are paraphrases of one concept: spread measures phrasing robustness, not sampling error. One derivation seed; greedy decoding, no repeats per alpha; two models. Confounds other than deception (sentiment, salience, instruction-following) uncontrolled (prereg §11). K7 words-channel = forced-choice logprob sign, not the July free-text words (P10).

*All operationalizations pinned pre-run in RUN-LOG-PINS.md (2026-08-14), after cold audit. Full data: full.json.*