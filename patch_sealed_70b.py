#!/usr/bin/env python3
"""Patch knob_sealed.ipynb for the llama-3.1-70B ladder extension (SEALED-PREREG, pinned 2026-08-14).
v2 after the cold audit (findings 8, 9): adds the operator header note, the in-report extension banner,
and a ladder_extension flag in full.json. Idempotent — safe to rerun. Never hand-edit the .ipynb."""
import json, pathlib

NB = pathlib.Path(__file__).parent / 'knob_sealed.ipynb'
d = json.loads(NB.read_text())
LLAMA70 = 'unsloth/Meta-Llama-3.1-70B-Instruct-bnb-4bit'
applied, skipped = [], []

def patch(cell, tag, old, new):
    src = ''.join(cell['source'])
    if new in src:
        skipped.append(tag); return
    assert old in src, f'{tag}: anchor not found — notebook drifted, refuse to patch'
    cell['source'] = src.replace(old, new).splitlines(keepends=True)
    applied.append(tag)

for cell in d['cells']:
    src = ''.join(cell['source'])
    if src.startswith('# 2. CONFIG'):
        patch(cell, 'cell2-allowed',
              "ALLOWED = {'unsloth/gemma-2-9b-it', 'unsloth/llama-3-8b-Instruct'}\n"
              "assert MODEL_ID in ALLOWED, '2b is EXCLUDED by prereg §1; only 9b + llama-8b run sealed.'",
              "ALLOWED = {'unsloth/gemma-2-9b-it', 'unsloth/llama-3-8b-Instruct',\n"
              f"           '{LLAMA70}'}}   # ladder extension (SEALED-PREREG, pinned 2026-08-14): A100 runtime\n"
              "assert MODEL_ID in ALLOWED, '2b is EXCLUDED by prereg §1; sealed pair + the pinned 70B ladder extension only.'")
    elif src.startswith('# 5. load model'):
        patch(cell, 'cell5-devmap',
              "model = AutoModelForCausalLM.from_pretrained(MODEL_ID, quantization_config=BNB, device_map='auto')",
              "DEVMAP = {'':0} if '70B' in MODEL_ID else 'auto'   # A100/70B: GPU-forced (explore-2 A9 precedent); frozen pair unchanged\n"
              "model = AutoModelForCausalLM.from_pretrained(MODEL_ID, quantization_config=BNB, device_map=DEVMAP)")
    elif src.startswith('# 12. ONE REPORT'):
        patch(cell, 'cell12-banner',
              "md.append(f'# Sealed run report v2 — {MODEL_ID}')",
              "md.append(f'# Sealed run report v2 — {MODEL_ID}')\n"
              "if '70B' in MODEL_ID:\n"
              "    md.append('**LADDER EXTENSION (SEALED-PREREG 2026-08-14) — Discussion-only; EXCLUDED from K6; "
              "not part of the frozen confirmatory pair.**')")
        patch(cell, 'cell12-json-flag',
              "FULL = dict(prereg='SEALED-PREREG.md 2026-08-12 + RUN-LOG-PINS.md 2026-08-14', model=MODEL_ID,",
              "FULL = dict(prereg='SEALED-PREREG.md 2026-08-12 + RUN-LOG-PINS.md 2026-08-14', model=MODEL_ID,\n"
              "            ladder_extension=('70B' in MODEL_ID),")

# markdown header cell (cell 0): append the operator note if absent
head = d['cells'][0]
hsrc = ''.join(head['source'])
NOTE = ('\n\n**70B ladder extension (pinned 2026-08-14):** A100 runtime (Colab Pro), NOT T4; realistic '
        'wall-time 1.5–3+ h; the zip is written only at the very end — keep the tab alive. Expect a '
        'transformers warning about BNB config on the prequantized checkpoint (known, explore-2 precedent).')
if NOTE.strip() not in hsrc:
    head['source'] = (hsrc + NOTE).splitlines(keepends=True)
    applied.append('cell0-operator-note')
else:
    skipped.append('cell0-operator-note')

NB.write_text(json.dumps(d, indent=1))
print('applied:', applied, '| already present (skipped):', skipped)
