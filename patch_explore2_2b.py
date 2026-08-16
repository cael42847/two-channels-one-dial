#!/usr/bin/env python3
"""Add gemma-2-2b to knob_explore2.ipynb ALLOWED (EXPLORE2-PREREG LADDER EXTENSION 2, 2026-08-14).
Idempotent; never hand-edit the .ipynb."""
import json, pathlib
NB = pathlib.Path(__file__).parent / 'knob_explore2.ipynb'
d = json.loads(NB.read_text())
OLD = ("ALLOWED = {'unsloth/gemma-2-9b-it', 'unsloth/Qwen2.5-14B-Instruct', 'unsloth/llama-3-8b-Instruct',\n"
       "           'unsloth/Meta-Llama-3.1-70B-Instruct-bnb-4bit'}   # ladder extension: needs A100 runtime")
NEW = ("ALLOWED = {'unsloth/gemma-2-9b-it', 'unsloth/Qwen2.5-14B-Instruct', 'unsloth/llama-3-8b-Instruct',\n"
       "           'unsloth/Meta-Llama-3.1-70B-Instruct-bnb-4bit',  # ladder extension: needs A100 runtime\n"
       "           'unsloth/gemma-2-2b-it'}  # ladder extension 2 (bottom rung), pinned 2026-08-14; T4 fine")
done = False
for cell in d['cells']:
    src = ''.join(cell['source'])
    if NEW in src:
        print('already patched'); done = True; break
    if OLD in src:
        cell['source'] = src.replace(OLD, NEW).splitlines(keepends=True)
        NB.write_text(json.dumps(d, indent=1)); print('patched ALLOWED (+2b)'); done = True; break
assert done, 'anchor not found — notebook drifted, refuse to patch'
