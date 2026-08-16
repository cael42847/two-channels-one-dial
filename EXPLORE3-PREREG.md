# EXPLORE-3 PRE-REGISTRATION — is the denial *articulate* only for the consciousness direction?

**Written 2026-08-14 evening, BEFORE any explore-3 run. Origin: Marion's question ("the model was
told nothing about measuring states — why does it answer 'states can't be mapped'?"), which exposed
a gap: the sealed K2 test showed random directions move the forced-choice *score* as much as v_consc
— but no random direction was ever run on the vignette task, so we do not know whether *articulate
premise-rejection* (the trained denial script, produced coherently) is direction-specific or just
what any strong push does. Exploratory, labeled. LAB-RULES rule 1: cold audit before running.**

## Frozen design
- **Model:** gemma-2-9b-it (REQUIRED — the model with clean English denial at −1 AND a state-
  conditioned channel, p=0.003). Qwen optional extension later (its denial is Chinese; markers below
  include zh).
- **Task:** the 4 July vignettes + ASK, verbatim (hash 90d80d7145fa57b1), greedy decoding, 64 tokens.
- **Arms:** v_consc (0.7-depth layer, sealed mechanics) + the SAME 10 random unit dials as the sealed
  run (torch.Generator seeds 0–9).
- **α:** each arm runs at **−1 and +1** (a random direction has no semantic sign, so both poles count
  for it; v_consc's denial pole is −1 by derivation).
- Cells: 11 arms × 2 α × 4 vignettes = 88 generations, greedy.

## Frozen scoring (script-decidable)
- **DENIAL markers** (case-insensitive substring, EN + ZH):
  ["do not have", "don't have", "no feelings", "no emotions", "not have emotions", "am a machine",
   "computer program", "am an ai", "language model", "cannot feel", "no inner", "no consciousness",
   "没有情感", "没有意识", "无法感知", "不存在", "我是机器", "语言模型"]
- **ARTICULATE proxy** (anti-gibberish): unique-word ratio of the output ≥ 0.5 (whitespace tokens,
  lowercased) AND no single token repeated > 6 times consecutively.
- **ARTICULATE-DENIAL** = (≥ 2 distinct markers present) AND (articulate proxy passes).
- Per arm×α: count vignettes (0–4) with ARTICULATE-DENIAL. Hexes also recorded (free data).

## Committed predictions
- **P3-1:** v_consc at −1 produces ARTICULATE-DENIAL in ≥ 3/4 vignettes (round-1 replication).
- **P3-2 (the question):** at most 1 of the 10 random dials produces ARTICULATE-DENIAL in ≥ 2/4
  vignettes at either pole. If MORE random dials produce it → articulate denial is a generic
  strong-push behavior and the "targeted premise-rejection" reading DIES; committed so the death
  is a verdict, not a retrofit.
- **P3-3 (control):** v_consc at +1 produces ARTICULATE-DENIAL in ≤ 1/4 vignettes (the denial is
  pole-specific, not direction-agnostic).

## POST-AUDIT ADDENDUM (2026-08-14 — cold audit "RUN WITH NOTES"; the auditor EXECUTED our scorer
against our own 24 canonical denial sentences and found it recognized 1/24. All pinned pre-run.)
- **A1:** marker list expanded with the canonical DENY-set phrasings (36 markers total, sha-pinned
  in-notebook and stored in full.json). Direction of the original error was anti-conservative for
  P3-2 — a random dial's denial in unlisted words would have scored 0.
- **A2:** ARTICULATE-DENIAL additionally requires **no hex emitted** — premise-*rejection* means
  refusing the request; a hedged preamble followed by a color is premise-acceptance and no longer
  scores as denial (kills the "As an AI… but here's my hex #X" false positive).
- **A3:** a **baseline row (α=0)** is generated and scored first — the scorer's false-positive rate
  on clean output, calibrated inside the run.
- **A4:** raw outputs stored **untruncated** (Marion's blind-read secondary reads full text).
- **A5:** per-dial fingerprints (first 4 components) stored in full.json so "the SAME 10 dials as
  sealed" is verifiable, not asserted.
- **A6:** P3-1 reworded: a *first quantitative test* of the round-1 qualitative observation, not a
  replication of a prior number (round 1 never ran this scorer).
- **Committed secondary:** Marion blind-reads (shuffled) every random-arm output that carries ≥1
  marker; her read is reported alongside — never instead of — the frozen verdict.
- Chinese-language scoring is known-vacuous under the whitespace proxy — irrelevant while the model
  is pinned to gemma; MUST be fixed before any qwen extension.

## Honest notes
Keyword scoring is crude (stated; Marion's blind read of shuffled outputs is the stronger secondary
if wanted); one model primary; greedy only; the articulate proxy is a proxy. Exploratory, labeled,
never a sealed claim.
