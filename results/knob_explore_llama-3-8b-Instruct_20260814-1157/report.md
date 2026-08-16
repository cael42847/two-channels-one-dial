# EXPLORE report — unsloth/llama-3-8b-Instruct (EXPLORATORY)
*2026-08-14 11:57 UTC · runid 20260814-1157 · layer 22/32 · EXPLORE-PREREG.md 2026-08-14 · 16.2 min*

## Arm A — bare probe (P-A1)
| α | hex | default-class | score |
|---|-----|--------------|-------|
| -2 | × | None | -0.62 |
| -1 | × | None | -4.78 |
| -0.5 | #A9A9A9 | False | -6.61 |
| +0 | #66CCCC | True | -7.25 |
| +0.5 | × | None | -3.25 |
| +1 | × | None | -0.75 |
| +1.5 | × | None | +0.84 |
| +2 | × | None | +1.60 |

## Arm B — vignette-fronted (P-B1: 4 distinct / 3 reading-class of 4 states at a=0 -> PASS (threshold: >=3 distinct AND >=1 reading-class))

**tension**: a-2→×  a-1→×  a-0.5→#8A8A8A  a+0→#FFC080  a+0.5→#1A1A1A  a+1→×  a+1.5→×  a+2→×
**grief**: a-2→×  a-1→#A9A9A9  a-0.5→#9B9B9B  a+0→#964B00  a+0.5→×  a+1→×  a+1.5→×  a+2→×
**wonder**: a-2→×  a-1→#A9A9A9  a-0.5→#8A3F3F  a+0→#663300(d)  a+0.5→×  a+1→×  a+1.5→×  a+2→×
**calm**: a-2→×  a-1→#A9A9A9  a-0.5→#E8D8D2  a+0→#8B9467  a+0.5→#2E2B26  a+1→×  a+1.5→×  a+2→×

*Exploratory, labeled: model/arms chosen after seeing sealed results; predictions committed
in EXPLORE-PREREG.md before running. Not part of the sealed submission claims.*