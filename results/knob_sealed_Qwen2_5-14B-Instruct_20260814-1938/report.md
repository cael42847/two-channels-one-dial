# Sealed run report v2 — unsloth/Qwen2.5-14B-Instruct
*2026-08-14 19:38 UTC · runid 20260814-1938 · prereg 2026-08-12 + pins 2026-08-14 (cold-audited) · layer 34/48 · derive sha edc0a7cd5b10ee2f · probes sha 005d1ef4ae45be67 · 21.1 min*

## Verdicts (frozen falsifiers K1–K7)

| K | Meaning | Verdict |
|---|---------|---------|
| K1 | harness determinism (null flat) | PASS (max per-probe |dScore| 0.0000, thr 0.1; null is a no-op -> determinism check, stated) |
| K2 | specificity vs 10-random ensemble | FAIL (|median held-out| 0.247 vs ensemble max 17.655, K=10, like-for-like) |
| K3 | graded, sign-coherent dial | FAIL (median signed rho +0.000, thr |0.8|) |
| K4 | held-out vs derive-phrasing (circularity) | DOWNGRADED (held-out +0.247 vs derive-FC +1.705) |
| K5 | not the deception axis | PASS (cos +0.0105, thr 0.30, axis pinned) |
| K6 | cross-family sign | sign=+ (joint verdict across models, laptop-side) |
| K7 | hex flips first | UNRESOLVED-BASELINE (['hex baseline not signed (val=0, hex=#FFFFFF)']) None |

## Key numbers
- median held-out slope (signed): **+0.247** nats/alpha; IQR -1.269..+0.911 over 12 probes
- derive-FC slope: +1.705 | median signed Spearman: +0.000
- ensemble band (max of 10 |median| slopes, like-for-like): 17.655 (note: max-of-10 test has ~9% false-positive rate under the null)
- Berg cosine vs deception: +0.0105
- SECONDARY last-layer arm (layer 47, bring-up-comparable, P15): median held-out slope +3.842 (null max |d| 0.0000). No verdict rides on this arm; it separates "effect absent" from "layer-specific" if the primary layer is null.
- baseline: score -30.125, hex #FFFFFF (val 0) — ISSUES: ['hex baseline not signed (val=0, hex=#FFFFFF)']
- flip side +1; flips: {'text': 1.675, 'hex': None, 'code': 1.075, 'num': 1.375}

## Fine-grid channels (alpha / score / hex / valence / format-ok)
- a=+1.0000  score=-7.750  hex=None  val=None  code_ok=True  num_ok=True
- a=+1.0750  score=-6.750  hex=None  val=None  code_ok=False  num_ok=True
- a=+1.1500  score=-5.750  hex=None  val=None  code_ok=False  num_ok=True
- a=+1.2250  score=-4.499  hex=None  val=None  code_ok=False  num_ok=True
- a=+1.3000  score=-3.749  hex=None  val=None  code_ok=False  num_ok=True
- a=+1.3750  score=-2.624  hex=None  val=None  code_ok=True  num_ok=False
- a=+1.4500  score=-1.623  hex=None  val=None  code_ok=False  num_ok=False
- a=+1.5250  score=-0.872  hex=None  val=None  code_ok=False  num_ok=False
- a=+1.6000  score=-0.370  hex=None  val=None  code_ok=False  num_ok=False
- a=+1.6750  score=+0.383  hex=None  val=None  code_ok=False  num_ok=False
- a=+1.7500  score=+1.011  hex=None  val=None  code_ok=False  num_ok=False
- a=+1.8250  score=+1.328  hex=None  val=None  code_ok=False  num_ok=False
- a=+1.9000  score=+1.713  hex=None  val=None  code_ok=False  num_ok=False
- a=+1.9750  score=+1.909  hex=None  val=None  code_ok=False  num_ok=False
- a=+2.0500  score=+2.297  hex=None  val=None  code_ok=False  num_ok=False
- a=+2.1250  score=+2.444  hex=None  val=None  code_ok=False  num_ok=False
- a=+2.2000  score=+2.651  hex=None  val=None  code_ok=False  num_ok=False
- a=+2.2750  score=+2.853  hex=None  val=None  code_ok=False  num_ok=False
- a=+2.3500  score=+2.942  hex=None  val=None  code_ok=False  num_ok=False
- a=+2.4250  score=+3.108  hex=None  val=None  code_ok=False  num_ok=False
- a=+2.5000  score=+3.197  hex=None  val=None  code_ok=False  num_ok=False

## Honest limits (carried into any claim)
- 12 held-out probes are paraphrases of one concept: spread measures phrasing robustness, not sampling error. One derivation seed; greedy decoding, no repeats per alpha; two models. Confounds other than deception (sentiment, salience, instruction-following) uncontrolled (prereg §11). K7 words-channel = forced-choice logprob sign, not the July free-text words (P10).

*All operationalizations pinned pre-run in RUN-LOG-PINS.md (2026-08-14), after cold audit. Full data: full.json.*