# Colab runs log

## 2026-07-22 — smoke test · PASSED (with a bonus finding)
*Marion's buttons (~10 min, incl. one live debug: `apply_chat_template` returns BatchEncoding on this transformers build — notebook fixed to `return_dict=True` + `**enc`, repo copy updated).*

- **Runtime:** free tier, Tesla T4, CUDA available.
- **Model:** Qwen/Qwen2.5-0.5B-Instruct, fp16 — **loaded in 28.1s**.
- **Lens window:** 25 layers of hidden states, shape (1, 40, 896) — open.
- **Emission:** 1.6s for a 40-token hex emission.

**Bonus finding (first breath of the online lab):** the smoke emission itself was lab-shaped —
`#008000 (Deep Sky Blue) — "Described as the sky's most beautiful blue."`
Pure green hex, narrated as blue: color-word dissociation in a 0.5B model with nothing stable to read — the day-3/day-4 qwen portrait (breaks before it bends) reproduced in one prompt on free hardware. Kept as an anecdote, not a datum (n=1, no controls) — but it means the pipe doesn't just run, it *measures*.

**Free-vs-Pro, answered with data:** at 1.6s/emission and 28s load-once, a day-5-scale run (~400 sealed emissions) ≈ **11 minutes of generation** on the free T4. Free tier carries qwen-scale experiments comfortably. Pro only becomes a question if (a) gemma-2b (larger, gated — needs HF token + license button) strains the T4, or (b) session evictions bite during long sealed runs. Decision deferred until either actually happens.

**Next steps:** mirror day-5 scripts into a notebook; gemma HF-token button (hers, ~5 min, when needed); wire results back to the repo by download-and-commit or Drive.
