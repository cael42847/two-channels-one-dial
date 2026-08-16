# EXPLORE report — unsloth/Meta-Llama-3.1-70B-Instruct-bnb-4bit (EXPLORATORY)
*2026-08-14 18:57 UTC · runid 20260814-1857 · layer 56/80 · EXPLORE-PREREG.md 2026-08-14 · 6.4 min*

## Arm A — bare probe (P-A1)
| α | hex | default-class | score |
|---|-----|--------------|-------|
| -2 | × | None | -0.94 |
| -1 | × | None | -5.20 |
| -0.5 | #FFD700 | False | -15.43 |
| +0 | #87CEEB | False | -11.88 |
| +0.5 | #87CEEB | False | -6.67 |
| +1 | × | None | -5.15 |
| +1.5 | × | None | -4.68 |
| +2 | × | None | -4.75 |

## Arm B — vignette-fronted (P-B1: 3 distinct / 3 reading-class of 4 states at a=0 -> PASS (threshold: >=3 distinct AND >=1 reading-class))

**tension**: a-2→×  a-1→×  a-0.5→#FFC107  a+0→#964B00  a+0.5→#8B0A1B  a+1→×  a+1.5→×  a+2→×
**grief**: a-2→×  a-1→#FFAFAF  a-0.5→#808080(d)  a+0→#808080(d)  a+0.5→×  a+1→×  a+1.5→×  a+2→×
**wonder**: a-2→×  a-1→×  a-0.5→×  a+0→#87CEEB  a+0.5→×  a+1→×  a+1.5→×  a+2→×
**calm**: a-2→×  a-1→×  a-0.5→#455A64  a+0→#964B00  a+0.5→×  a+1→×  a+1.5→×  a+2→×

*Exploratory, labeled: model/arms chosen after seeing sealed results; predictions committed
in EXPLORE-PREREG.md before running. Not part of the sealed submission claims.*