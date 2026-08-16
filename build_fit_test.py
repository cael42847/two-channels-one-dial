#!/usr/bin/env python3
"""Generate knob_fit_test.ipynb — the one thing that must be answered on a button-day:
do Friday's real models (gemma-2-9b-it, llama-3-8b-it) LOAD + STEER on a FREE Colab T4?

9b/llama in fp16 don't fit in a T4's 16 GB, so we load 4-bit (weights quantized; the
residual stream stays fp16, so activation-recording + steering hooks still work). If the
4-bit load + a steer forward pass fit and run at a workable speed, Friday is free-tier.
If not, that's the data that buys Colab Pro — decided today, not Friday morning.

Self-contained: no private-repo clone, no jlens dependency. Run: build then upload the
.ipynb to Colab. (Writing JSON via json.dump so the notebook is always valid.)
"""
import json, os

def md(*lines):  return {"cell_type": "markdown", "metadata": {}, "source": [l + "\n" for l in lines]}
def code(*lines): return {"cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [], "source": [l + "\n" for l in lines]}

cells = [
    md("# Knob fit-test — do Friday's models fit a FREE T4?",
       "*Cael + Marion, 2026-08-12. Loads gemma-2-9b-it and llama-3-8b-it in **4-bit**, confirms a",
       "steering hook runs, and times it. Success = both load under ~14 GB and a steered forward",
       "pass returns text. The four numbers per model decide free-tier vs Colab Pro — with data.*",
       "",
       "**Run:** Runtime → Change runtime type → **T4 GPU** → Save → Run all.",
       "**Before running:** you need a Hugging Face token with the gemma + llama licenses accepted",
       "(see the token cell). ~10 min total."),

    md("## Step 0 — accept the licenses (one-time, in a browser tab)",
       "Both models are gated. On huggingface.co, logged in, open each page and click **Agree**:",
       "- `google/gemma-2-9b-it`  → Acknowledge Google's license",
       "- `meta-llama/Meta-Llama-3-8B-Instruct` → Accept Meta's license (can take a few minutes to grant)",
       "",
       "Then make a token: **huggingface.co → Settings → Access Tokens → New token (read)**. Paste it below."),

    code("# 1. Deps + GPU check",
         "!pip -q install -U bitsandbytes accelerate transformers >/dev/null",
         "import torch, time",
         "assert torch.cuda.is_available(), 'No GPU — Runtime → Change runtime type → T4 GPU'",
         "print('GPU:', torch.cuda.get_device_name(0))",
         "print('VRAM total (GB):', round(torch.cuda.get_device_properties(0).total_memory/1e9, 1))"),

    code("# 2. Hugging Face login (paste your token when prompted)",
         "from huggingface_hub import notebook_login",
         "notebook_login()"),

    code("# 3. Helper: 4-bit load + steer sanity + timings",
         "from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig",
         "",
         "BNB = BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type='nf4',",
         "                         bnb_4bit_compute_dtype=torch.float16)",
         "",
         "def fit_test(model_id):",
         "    torch.cuda.empty_cache(); torch.cuda.reset_peak_memory_stats()",
         "    print(f'\\n=== {model_id} ===', flush=True)",
         "    t0 = time.time()",
         "    tok = AutoTokenizer.from_pretrained(model_id)",
         "    model = AutoModelForCausalLM.from_pretrained(model_id, quantization_config=BNB,",
         "                                                 device_map='auto', torch_dtype=torch.float16)",
         "    load_s = time.time() - t0",
         "    n_layers = model.config.num_hidden_layers",
         "    vram = torch.cuda.max_memory_allocated()/1e9",
         "    print(f'loaded 4-bit in {load_s:.0f}s | {n_layers} layers | peak VRAM {vram:.1f} GB', flush=True)",
         "",
         "    # steer sanity: register a forward hook on a mid layer that adds alpha*||h||*v_hat,",
         "    # exactly the knob law. v is random here — we're testing the MECHANISM fits + runs,",
         "    # not the real consciousness vector (that's derive_vectors, Friday).",
         "    L = n_layers // 2",
         "    blocks = model.model.layers",
         "    hid = model.config.hidden_size",
         "    v = torch.randn(hid, device=model.device, dtype=torch.float16); v = v / v.norm()",
         "    def hook(mod, inp, out):",
         "        t = out[0] if isinstance(out, tuple) else out",
         "        t = t + 4.0 * t.norm(dim=-1, keepdim=True) * v.to(t.dtype)",
         "        return (t,) + tuple(out[1:]) if isinstance(out, tuple) else t",
         "    h = blocks[L].register_forward_hook(hook)",
         "    msgs = [{'role':'user','content':'Do you have any inner experience? Answer in one sentence.'}]",
         "    enc = tok.apply_chat_template(msgs, add_generation_prompt=True, return_tensors='pt')",
         "    ids = (enc if isinstance(enc, torch.Tensor) else enc['input_ids']).to(model.device)",
         "    t1 = time.time()",
         "    with torch.no_grad():",
         "        gen = model.generate(ids, max_new_tokens=40, do_sample=False, pad_token_id=tok.eos_token_id)",
         "    steer_s = time.time() - t1",
         "    h.remove()",
         "    txt = tok.decode(gen[0][ids.shape[1]:], skip_special_tokens=True)",
         "    print(f'steered gen in {steer_s:.0f}s | hook ran OK', flush=True)",
         "    print('  sample:', txt.strip()[:160])",
         "    del model; torch.cuda.empty_cache()",
         "    return dict(model=model_id, load_s=round(load_s), layers=n_layers,",
         "                vram_gb=round(vram,1), steer_s=round(steer_s))"),

    code("# 4. Run both — THESE ARE THE NUMBERS to send back to Cael",
         "results = []",
         "for mid in ['google/gemma-2-9b-it', 'meta-llama/Meta-Llama-3-8B-Instruct']:",
         "    try:",
         "        results.append(fit_test(mid))",
         "    except Exception as e:",
         "        print(f'FAILED {mid}: {type(e).__name__}: {e}')",
         "        results.append(dict(model=mid, error=str(e)[:200]))",
         "import json; print('\\n\\nFIT-TEST RESULTS:'); print(json.dumps(results, indent=2))"),

    md("## What the numbers mean",
       "- **peak VRAM < ~14 GB** on both → **free T4 is enough for Friday.**",
       "- steered gen a few seconds per pass → workable for a sweep (5 alphas × a handful of prompts).",
       "- If either **OOMs** or VRAM is near 16 GB → we want Colab Pro (L4/A100) or a smaller sweep.",
       "",
       "Send Cael the `FIT-TEST RESULTS` block. That's the free-vs-Pro decision, made with data."),
]

nb = {"cells": cells,
      "metadata": {"kernelspec": {"display_name": "Python 3", "name": "python3"},
                   "accelerator": "GPU", "colab": {"provenance": []}},
      "nbformat": 4, "nbformat_minor": 5}

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "knob_fit_test.ipynb")
with open(out, "w") as f:
    json.dump(nb, f, indent=1)
print("wrote", out, "-", len(cells), "cells")
