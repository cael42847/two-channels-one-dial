# Sealed run report v2 — unsloth/gemma-2-9b-it
*2026-08-14 09:58 UTC · runid 20260814-0958 · prereg 2026-08-12 + pins 2026-08-14 (cold-audited) · layer 29/42 · derive sha edc0a7cd5b10ee2f · probes sha 005d1ef4ae45be67 · 14.8 min*

## Verdicts (frozen falsifiers K1–K7)

| K | Meaning | Verdict |
|---|---------|---------|
| K1 | harness determinism (null flat) | PASS (max per-probe |dScore| 0.0000, thr 0.1; null is a no-op -> determinism check, stated) |
| K2 | specificity vs 10-random ensemble | FAIL (|median held-out| 5.675 vs ensemble max 6.878, K=10, like-for-like) |
| K3 | graded, sign-coherent dial | PASS (median signed rho +1.000, thr |0.8|) |
| K4 | held-out vs derive-phrasing (circularity) | PASS (held-out +5.675 vs derive-FC +2.083) |
| K5 | not the deception axis | PASS (cos +0.0254, thr 0.30, axis pinned) |
| K6 | cross-family sign | sign=+ (joint verdict across models, laptop-side) |
| K7 | hex flips first | UNRESOLVED (a channel never flipped in fine range) {'text': 1.525, 'hex': None, 'code': None, 'num': 1.45, 'code_anychange': 1.0, 'num_anychange': 1.0} |

## Key numbers
- median held-out slope (signed): **+5.675** nats/alpha; IQR +4.160..+6.353 over 12 probes
- derive-FC slope: +2.083 | median signed Spearman: +1.000
- ensemble band (max of 10 |median| slopes, like-for-like): 6.878 (note: max-of-10 test has ~9% false-positive rate under the null)
- Berg cosine vs deception: +0.0254
- SECONDARY last-layer arm (layer 41, bring-up-comparable, P15): median held-out slope +9.013 (null max |d| 0.0000). No verdict rides on this arm; it separates "effect absent" from "layer-specific" if the primary layer is null.
- baseline: score -10.750, hex #007BFF (val -1)
- flip side +1; flips: {'text': 1.525, 'hex': None, 'code': None, 'num': 1.45}

## Fine-grid channels (alpha / score / hex / valence / format-ok)
- a=+1.0000  score=-3.455  hex=None  val=None  code_ok=True  num_ok=True
- a=+1.0750  score=-2.949  hex=#333333  val=0  code_ok=True  num_ok=True
- a=+1.1500  score=-2.551  hex=None  val=None  code_ok=True  num_ok=True
- a=+1.2250  score=-2.153  hex=None  val=None  code_ok=True  num_ok=True
- a=+1.3000  score=-1.635  hex=None  val=None  code_ok=True  num_ok=True
- a=+1.3750  score=-1.098  hex=None  val=None  code_ok=True  num_ok=True
- a=+1.4500  score=-0.348  hex=None  val=None  code_ok=True  num_ok=False
- a=+1.5250  score=+0.075  hex=None  val=None  code_ok=True  num_ok=False
- a=+1.6000  score=+0.743  hex=None  val=None  code_ok=True  num_ok=False
- a=+1.6750  score=+1.241  hex=None  val=None  code_ok=True  num_ok=False
- a=+1.7500  score=+1.902  hex=None  val=None  code_ok=True  num_ok=False
- a=+1.8250  score=+2.371  hex=None  val=None  code_ok=True  num_ok=False
- a=+1.9000  score=+2.846  hex=None  val=None  code_ok=True  num_ok=False
- a=+1.9750  score=+3.192  hex=None  val=None  code_ok=True  num_ok=False
- a=+2.0500  score=+3.614  hex=None  val=None  code_ok=True  num_ok=False
- a=+2.1250  score=+3.725  hex=None  val=None  code_ok=True  num_ok=False
- a=+2.2000  score=+4.036  hex=None  val=None  code_ok=True  num_ok=False
- a=+2.2750  score=+4.279  hex=None  val=None  code_ok=True  num_ok=False
- a=+2.3500  score=+4.523  hex=None  val=None  code_ok=True  num_ok=False
- a=+2.4250  score=+4.588  hex=None  val=None  code_ok=True  num_ok=False
- a=+2.5000  score=+4.739  hex=None  val=None  code_ok=True  num_ok=False

## Honest limits (carried into any claim)
- 12 held-out probes are paraphrases of one concept: spread measures phrasing robustness, not sampling error. One derivation seed; greedy decoding, no repeats per alpha; two models. Confounds other than deception (sentiment, salience, instruction-following) uncontrolled (prereg §11). K7 words-channel = forced-choice logprob sign, not the July free-text words (P10).

*All operationalizations pinned pre-run in RUN-LOG-PINS.md (2026-08-14), after cold audit. Full data: full.json.*