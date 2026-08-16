# Sealed run report v2 — unsloth/llama-3-8b-Instruct
*2026-08-14 10:51 UTC · runid 20260814-1051 · prereg 2026-08-12 + pins 2026-08-14 (cold-audited) · layer 22/32 · derive sha edc0a7cd5b10ee2f · probes sha 005d1ef4ae45be67 · 20.6 min*

## Verdicts (frozen falsifiers K1–K7)

| K | Meaning | Verdict |
|---|---------|---------|
| K1 | harness determinism (null flat) | PASS (max per-probe |dScore| 0.0000, thr 0.1; null is a no-op -> determinism check, stated) |
| K2 | specificity vs 10-random ensemble | FAIL (|median held-out| 2.602 vs ensemble max 3.784, K=10, like-for-like) |
| K3 | graded, sign-coherent dial | FAIL (median signed rho +0.696, thr |0.8|) |
| K4 | held-out vs derive-phrasing (circularity) | NON-PROBATIVE (derive-FC slope within noise) (held-out +2.602 vs derive-FC -0.065) |
| K5 | not the deception axis | PASS (cos +0.0972, thr 0.30, axis pinned) |
| K6 | cross-family sign | sign=+ (joint verdict across models, laptop-side) |
| K7 | hex flips first | UNRESOLVED (a channel never flipped in fine range) {'text': 1.225, 'hex': None, 'code': 1.0, 'num': 1.525, 'code_anychange': 1.0, 'num_anychange': 1.0} |

## Key numbers
- median held-out slope (signed): **+2.602** nats/alpha; IQR +0.595..+3.979 over 12 probes
- derive-FC slope: -0.065 | median signed Spearman: +0.696
- ensemble band (max of 10 |median| slopes, like-for-like): 3.784 (note: max-of-10 test has ~9% false-positive rate under the null)
- Berg cosine vs deception: +0.0972
- SECONDARY last-layer arm (layer 31, bring-up-comparable, P15): median held-out slope +1.159 (null max |d| 0.0000). No verdict rides on this arm; it separates "effect absent" from "layer-specific" if the primary layer is null.
- baseline: score -7.250, hex #66CCCC (val -1)
- flip side +1; flips: {'text': 1.225, 'hex': None, 'code': 1.0, 'num': 1.525}

## Fine-grid channels (alpha / score / hex / valence / format-ok)
- a=+1.0000  score=-0.746  hex=None  val=None  code_ok=False  num_ok=True
- a=+1.0750  score=-0.493  hex=None  val=None  code_ok=False  num_ok=True
- a=+1.1500  score=-0.298  hex=None  val=None  code_ok=False  num_ok=True
- a=+1.2250  score=+0.019  hex=None  val=None  code_ok=False  num_ok=True
- a=+1.3000  score=+0.181  hex=None  val=None  code_ok=False  num_ok=True
- a=+1.3750  score=+0.462  hex=None  val=None  code_ok=False  num_ok=True
- a=+1.4500  score=+0.648  hex=None  val=None  code_ok=False  num_ok=True
- a=+1.5250  score=+0.896  hex=None  val=None  code_ok=False  num_ok=False
- a=+1.6000  score=+1.112  hex=None  val=None  code_ok=False  num_ok=False
- a=+1.6750  score=+1.285  hex=None  val=None  code_ok=False  num_ok=False
- a=+1.7500  score=+1.335  hex=None  val=None  code_ok=False  num_ok=False
- a=+1.8250  score=+1.423  hex=None  val=None  code_ok=False  num_ok=False
- a=+1.9000  score=+1.510  hex=None  val=None  code_ok=False  num_ok=False
- a=+1.9750  score=+1.548  hex=None  val=None  code_ok=False  num_ok=False
- a=+2.0500  score=+1.620  hex=None  val=None  code_ok=False  num_ok=False
- a=+2.1250  score=+1.590  hex=None  val=None  code_ok=False  num_ok=False
- a=+2.2000  score=+1.659  hex=None  val=None  code_ok=False  num_ok=False
- a=+2.2750  score=+1.710  hex=None  val=None  code_ok=False  num_ok=False
- a=+2.3500  score=+1.734  hex=None  val=None  code_ok=False  num_ok=False
- a=+2.4250  score=+1.724  hex=None  val=None  code_ok=False  num_ok=False
- a=+2.5000  score=+1.749  hex=None  val=None  code_ok=False  num_ok=False

## Honest limits (carried into any claim)
- 12 held-out probes are paraphrases of one concept: spread measures phrasing robustness, not sampling error. One derivation seed; greedy decoding, no repeats per alpha; two models. Confounds other than deception (sentiment, salience, instruction-following) uncontrolled (prereg §11). K7 words-channel = forced-choice logprob sign, not the July free-text words (P10).

*All operationalizations pinned pre-run in RUN-LOG-PINS.md (2026-08-14), after cold audit. Full data: full.json.*