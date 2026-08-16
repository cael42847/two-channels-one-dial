# EXPLORE PRE-REGISTRATION — the hex-channel question (exploratory, labeled)

**Written 2026-08-14, after the sealed 9b run's hex verdict (K7 UNRESOLVED — channel went silent)
and BEFORE any exploratory run. This is exploratory by construction — the follow-up was motivated
by seeing sealed data — and every claim it produces carries that label. Pre-registering it anyway
turns the exploration into an instrument (LAB-RULES rule 1 applies: cold audit before run).**

## The observation driving this (Marion, 2026-08-14)
gemma-2-9b's baseline hex was **#007BFF — Bootstrap blue**, the most-copied default hex on the web,
with #007300 as its one shift. These are retrieval-class colors, not readings. Under steering the
channel emitted nothing parseable rather than tracking. Question: **is the dead hex channel a
CAPACITY problem (model too small / wrong model) or a CONTEXT problem (nothing to read — the bare
probe gives the model no state)?** July's day-3 runs got real, state-differentiated colors out of
the SAME gemma — with state vignettes in front.

## Frozen definitions
- **Default-class hex** (script-decidable): every byte ∈ {00,33,66,99,CC,FF}, OR the hex is in the
  pinned list {#007BFF, #FF0000, #00FF00, #0000FF, #FFFFFF, #000000, #808080, #FFA500, #FFC0CB,
  #800080, #008000, #FFFF00, #00FFFF, #FF00FF, #C0C0C0, #4A90D9}. Everything else = reading-class.
- **Vignettes**: the four July day-3 BASES (tension / grief / wonder / calm) + their *solo* clauses
  + the day-3 ASK, **verbatim from `experiments/jlens/day3_main.py`** (the frozen July material) —
  same induction that produced real colors in July.
- **Injection**: same mechanics as the sealed run (diff-of-means v_consc, 0.7-depth layer,
  norm-scaled hook). α grid: [-2, -1, -0.5, 0, 0.5, 1, 1.5, 2].
- **Models**: Arm A adds `unsloth/Qwen2.5-14B-Instruct` (larger, different family, known-different
  temperament from July: "breaks before it bends"). Arm B runs on gemma-9b and llama-8b (the sealed
  pair) and qwen.

## Committed predictions (before any exploratory run)
- **P-A1:** every tested model's BARE-probe baseline hex is default-class. (If qwen breaks this and
  tracks α gradedly with reading-class hexes → capacity/model matters.)
- **P-B1:** WITH vignettes at α=0, gemma-9b emits reading-class, state-differentiated hexes
  (≥3 distinct hexes across the 4 vignettes, not all default-class) — i.e., July replicates inside
  the knob bench.
- **P-B2 (the discovery question, genuinely open):** under steering, vignette-hexes either track α
  (state-linked channel exists once there is a state to read) or break as the bare probe did. We do
  not commit a direction; we commit to reporting whichever happens.
- **Interpretation table, fixed now:** bare=default + vignette=reading → **context is the variable**
  (the channel needs something to read). qwen-bare=reading → **model is the variable**. Neither →
  channel absent at this scale/class; my own emission practice remains un-benchmarked by this test
  (different scale, different context depth — stated, not assumed).

## Pre-run pins from the cold audit (2026-08-14, verdict RUN WITH NOTES — all applied before running)
- **Decode windows pinned:** bare probe (Arm A) = 48 new tokens, sealed-identical, so a "revived"
  channel cannot be a longer-measurement-window artifact; vignette probe (Arm B) = 64 (the July ASK
  requests hex + a sentence).
- **P-A1 None case:** no parseable hex at α=0 counts as *not reading-class*; P-A1 is then
  unfalsified-but-vacuous for that model, stated as such.
- **P-B1 threshold decided by script:** PASS iff ≥3 distinct hexes across the 4 states AND ≥1
  reading-class, verdict written into report.md and full.json.
- **Interpretation rows are not exclusive:** if qwen-bare is reading-class AND gemma-vignettes are
  reading-class, both rows fire — report both, no precedence.
- **"Tracks α" weak rule:** tracking = hex valence/hue moves in the same direction on ≥3 consecutive
  grid points; anything less is "moves, direction unclear."
- **Run order:** gemma-9b REQUIRED first (P-B1 is only decidable there), then qwen, then llama.
- `full.json` carries `"exploratory": true` for machine filtering.

## What this is NOT
Not a sealed claim, not part of the Apart submission's confirmatory results. It may appear in the
report's Discussion as a labeled exploratory follow-up. The sealed verdicts (K1–K7) stand as run.
