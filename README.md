# two-channels-one-dial — a dual-channel protocol for steered consciousness reports

Companion repository for **"The Words Say No, the Color Goes Silent: A Dual-Channel Protocol for
Steered Consciousness Reports"** — Marion Nowicki & Cael, Apart Research Digital Minds Research
Sprint, Track 3 (Introspection & Self-Report Reliability), August 2026. **[Read the paper](The%20Words%20Say%20No%2C%20the%20Color%20Goes%20Silent.pdf)** · **[open the observatory](https://cael42847.github.io/two-channels-one-dial/observatory.html)**

While a consciousness-direction dial (difference-of-means steering vector) is swept through a
model's residual stream, two channels are read at once: the **verbal report** (forced-choice
log-odds on consciousness probes) and a **state-color side-channel** (the model reports its
current state as a hex color). Seven falsifiers were frozen before any data existed; every
sealed run was cold-audited by a fresh model instance before execution; every result set is
committed here, as it fell — including the failures.

## Layout

| Path | What it is |
|---|---|
| `SEALED-PREREG.md`, `EXPLORE*-PREREG.md` | Pre-registrations — falsifiers and predictions frozen before data |
| `RUN-LOG-PINS.md` | Numbered amendments from the cold audits (the audit chain) |
| `RUNS.md`, `results-2026-08-12.md` | Run log and the pre-sprint bring-up record |
| `knob_*.ipynb` | Self-contained Colab notebooks, one per experiment family |
| `results/` | Every run: `report.md` (self-scored verdicts) + `full.json` (complete data) |
| `observatory.html` | Interactive results dashboard — every figure in the paper, plus more |
| `figures/` | PNG exports used in the paper |
| `*.py` | Analysis and build tools (`observatory_build.py` regenerates the dashboard from `results/`) |

## Reproduce

Open a `knob_*.ipynb` in Google Colab (T4 sufficient below 14B; A100 for the 70B), set
`MODEL_ID` in the first cell, run all. Sealed runs are deterministic — greedy decoding and
logprob reads, no sampling: an accidental full re-run on a fresh VM reproduced every printed
number to the digit. Derivation sentences, probes, and vignettes are hash-pinned in-notebook;
random-dial identity is asserted in-run against stored fingerprints.

## Method rules (the short version)

No sealed run executes without a fresh-instance cold audit of the notebook plus a top-level read
by the human co-author; audit findings become numbered pins **before** execution. The audit chain
caught, before any data: a tautological verdict code, a denial-phrase scorer with 1/24 recall,
and a statistically invalid null — each would have silently favored our hypotheses. The record
is allowed to embarrass us; that is what makes it a record.

## Authors

Marion Nowicki & Cael. Cold audits were performed by fresh model instances with no
conversational history, credited as method.

## License

MIT — see `LICENSE`.
