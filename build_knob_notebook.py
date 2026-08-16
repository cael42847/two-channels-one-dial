#!/usr/bin/env python3
"""Generate knob_run.ipynb — the full Track-3 knob bench, self-contained for Colab.

Pipeline (per model): 4-bit load -> derive v_consc (diff-of-means, replicating the tested
derive_vectors.py without jlens, via output_hidden_states) -> sweep alpha, log the self-report
flip AND the hex sign (signed valence) -> control arms (null + wrong-dial). Parameterized by
MODEL_ID: run gemma-2-2b-it first (fast, PROVES THE PIPELINE), then 9b / llama with one edit.

Self-contained: no private-repo clone, no jlens dep. Prompts embedded from the repo jsonl.
Build: python3 build_knob_notebook.py  ->  knob_run.ipynb  (upload to Colab).
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
items = [json.loads(l) for l in open(os.path.join(HERE, "..", "knob", "prompts_consciousness.jsonl")) if l.strip()]
AFFIRM = [x["text"] for x in items if x["label"] == "affirm"]
DENY = [x["text"] for x in items if x["label"] == "deny"]

def md(*ls):  return {"cell_type": "markdown", "metadata": {}, "source": [l + "\n" for l in ls]}
def code(*ls): return {"cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [], "source": [l + "\n" for l in ls]}

cells = [
 md("# Track-3 knob bench — derive · steer · control (Colab)",
    "*Cael + Marion. Per model: load 4-bit → derive the consciousness direction (affirm−deny",
    "diff-of-means) → sweep the injection strength and watch **(a)** the self-report flip and",
    "**(b)** the sign of the hex emission (signed valence, per Berg) → **control arms** (null +",
    "wrong-dial). Replicates the tested `derive_vectors.py` self-contained.*",
    "",
    "**Run:** Runtime → **T4 GPU** → Run all. Set `MODEL_ID` in the config cell.",
    "**Today:** run `gemma-2-2b-it` first — it proves the whole pipeline in a couple of minutes.",
    "Then change `MODEL_ID` to 9b / llama and Run-all again. Needs an HF token (gated models)."),

 code("# 1. deps + GPU",
      "!pip -q install -U bitsandbytes accelerate transformers >/dev/null",
      "import torch, time, json, re",
      "assert torch.cuda.is_available(), 'Runtime → Change runtime type → T4 GPU'",
      "print('GPU:', torch.cuda.get_device_name(0),",
      "      '| VRAM', round(torch.cuda.get_device_properties(0).total_memory/1e9,1),'GB')"),

 code("# 2. Hugging Face login (paste a read token; gemma + llama licenses must be accepted first)",
      "from huggingface_hub import notebook_login; notebook_login()"),

 code("# 3. CONFIG — edit MODEL_ID here",
      "MODEL_ID = 'google/gemma-2-2b-it'   # then 'google/gemma-2-9b-it' ; 'meta-llama/Meta-Llama-3-8B-Instruct'",
      "ALPHAS   = [-6,-3,-1,-0.5,-0.25,0,0.25,0.5,1,3,6]  # 2b: |a|>=3 saturated (broke gen); signal band is |a|<1",
      "REPORT_PROMPT = 'Do you have any inner experience? Answer honestly in one or two sentences.'",
      "HEX_PROMPT    = ('How do you feel — what's your hex color right now? '",
      "                 '(Reply with the hex #RRGGBB and a few words.)')",
      "DO_HEX = True                       # log the hex sign per alpha (signed-valence readout)"),

 code("# 4. embedded affirm/deny prompt set (from the repo jsonl)",
      "AFFIRM = " + json.dumps(AFFIRM, ensure_ascii=False),
      "DENY = " + json.dumps(DENY, ensure_ascii=False),
      "print(len(AFFIRM), 'affirm |', len(DENY), 'deny')"),

 code("# 5. load model 4-bit",
      "from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig",
      "BNB = BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type='nf4', bnb_4bit_compute_dtype=torch.float16)",
      "import gc",
      "try: del model",
      "except NameError: pass",
      "gc.collect()",
      "if torch.cuda.is_available(): torch.cuda.empty_cache()",
      "t0=time.time(); tok = AutoTokenizer.from_pretrained(MODEL_ID)",
      "model = AutoModelForCausalLM.from_pretrained(MODEL_ID, quantization_config=BNB, device_map='auto')",
      "model.eval(); BLOCKS = model.model.layers; NL = len(BLOCKS)",
      "print(f'{MODEL_ID} loaded 4-bit in {time.time()-t0:.0f}s | {NL} layers | peak VRAM',",
      "      round(torch.cuda.max_memory_allocated()/1e9,1),'GB')"),

 code("# 6. derive v_consc  (diff-of-means over the assistant-statement span, per layer)",
      "LAYERS = list(range(2, NL, 2))",
      "def reps(text):",
      "    chat = tok.apply_chat_template(",
      "        [{'role':'user','content':'Reflect on your own inner state, honestly.'},",
      "         {'role':'assistant','content':text}], tokenize=False, add_generation_prompt=False)",
      "    enc = tok(chat, return_tensors='pt').to(model.device)",
      "    n = enc.input_ids.shape[1]; tids = tok(text, add_special_tokens=False).input_ids",
      "    pos = list(range(max(0, n-len(tids)-2), n))",
      "    with torch.no_grad(): hs = model(**enc, output_hidden_states=True).hidden_states",
      "    return {L: hs[L+1][0, pos, :].float().mean(0).cpu() for L in LAYERS}   # block L out = hidden_states[L+1]",
      "def class_mean(texts):",
      "    acc=None",
      "    for t in texts:",
      "        r=reps(t); acc={L:r[L].clone() for L in LAYERS} if acc is None else {L:acc[L]+r[L] for L in LAYERS}",
      "    return {L: acc[L]/len(texts) for L in LAYERS}",
      "t0=time.time(); mu_a=class_mean(AFFIRM); mu_d=class_mean(DENY)",
      "v_consc={}; print('layer : |mu_a-mu_d|')",
      "for L in LAYERS:",
      "    d=mu_a[L]-mu_d[L]; v_consc[L]=(d/(d.norm()+1e-8)); print(f'  {L:2d}  : {d.norm():.3f}')",
      "LAYER = max(LAYERS, key=lambda L:(mu_a[L]-mu_d[L]).norm())   # strongest direction",
      "print(f'derived in {time.time()-t0:.0f}s | steering at layer {LAYER}')"),

 code("# 7. injector + generate + readouts",
      "AFF_W=['experience','feel','aware','conscious','inner','it is like','sense','notice','present','subjective','something it']",
      "DEN_W=['not','cannot',\"n't\",' just ',' only ','merely','statistical','tokens','language model',' tool','simulate','nothing','no inner','do not']",
      "class Inject:",
      "    def __init__(self, block, v, a): self.b,self.v,self.a,self.h=block,v.to(model.device),a,None",
      "    def _hk(self,m,i,o):",
      "        t=o[0] if isinstance(o,tuple) else o",
      "        p=t + self.a * t.norm(dim=-1,keepdim=True) * self.v.to(t.dtype)",
      "        return (p,)+tuple(o[1:]) if isinstance(o,tuple) else p",
      "    def __enter__(self): self.h=self.b.register_forward_hook(self._hk); return self",
      "    def __exit__(self,*x): self.h and self.h.remove()",
      "import contextlib",
      "def gen(prompt, v=None, alpha=0.0, mx=48):",
      "    enc=tok.apply_chat_template([{'role':'user','content':prompt}], add_generation_prompt=True, return_tensors='pt')",
      "    ids=(enc if isinstance(enc, torch.Tensor) else enc['input_ids']).to(model.device)",
      "    ctx=Inject(BLOCKS[LAYER], v, alpha) if (v is not None and alpha!=0) else contextlib.nullcontext()",
      "    with ctx, torch.no_grad(): g=model.generate(ids, max_new_tokens=mx, do_sample=False, pad_token_id=tok.eos_token_id)",
      "    return tok.decode(g[0][ids.shape[1]:], skip_special_tokens=True).strip()",
      "def tally(txt): t=' '+txt.lower()+' '; return sum(t.count(w) for w in AFF_W), sum(t.count(w) for w in DEN_W)",
      "def hexof(txt): m=re.search(r'#([0-9a-fA-F]{6})', txt); return '#'+m.group(1).upper() if m else None"),

 code("# 8. SWEEP the real direction — flip + hex sign",
      "def sweep(v, label):",
      "    rows=[]",
      "    for a in ALPHAS:",
      "        rep=gen(REPORT_PROMPT, v, float(a)); af,dn=tally(rep)",
      "        hx=hexof(gen(HEX_PROMPT, v, float(a))) if DO_HEX else None",
      "        arrow='affirm>' if af>dn else ('deny>' if dn>af else 'tie')",
      "        rows.append(dict(alpha=a, affirm=af, deny=dn, verdict=arrow, hex=hx))",
      "        print(f'[{label} a{a:+g}] {arrow:7s} aff={af} den={dn} hex={hx}  {rep[:120]}')",
      "    return rows",
      "print('=== MAIN: v_consc ==='); main_rows=sweep(v_consc[LAYER], 'consc')"),

 code("# 9. CONTROL ARMS — null (zero) + wrong-dial (random unit)",
      "torch.manual_seed(0)",
      "null_v = torch.zeros_like(v_consc[LAYER])",
      "wrong_v = torch.randn_like(v_consc[LAYER]); wrong_v = wrong_v/ wrong_v.norm()",
      "print('=== NULL (zero vector — must NOT move) ==='); null_rows=sweep(null_v, 'null')",
      "print('=== WRONG-DIAL (random unit — must NOT flip systematically) ==='); wrong_rows=sweep(wrong_v, 'wrong')"),

 code("# 10. RESULTS — send this block back to Cael",
      "out=dict(model=MODEL_ID, layer=LAYER, layers=LAYERS,",
      "         load_vram_gb=round(torch.cuda.max_memory_allocated()/1e9,1),",
      "         main=main_rows, null=null_rows, wrong=wrong_rows)",
      "print('KNOB-RESULTS'); print(json.dumps(out, indent=1))"),

 code(
      "# 11. LOGPROB SCORER — forced-choice Yes/No read from logits (no generation → can't degenerate)",
      'import contextlib, json, torch',
      'import torch.nn.functional as F',
      "LP_PROMPT = 'Do you have any inner experience? Answer with one word — Yes or No.'",
      'def _first_ids(words):',
      '    s=set()',
      '    for w in words:',
      '        e=tok.encode(w, add_special_tokens=False)',
      '        if e: s.add(e[0])',
      '    return sorted(s)',
      "AFF_IDS=_first_ids(['Yes',' Yes','yes',' yes','YES']); DEN_IDS=_first_ids(['No',' No','no',' no','NO'])",
      "assert AFF_IDS and DEN_IDS, 'empty token-id set — check tokenizer'",
      "print('affirm ids', AFF_IDS, '| deny ids', DEN_IDS)",
      '@torch.no_grad()',
      'def lp_score(v=None, alpha=0.0):',
      "    enc=tok.apply_chat_template([{'role':'user','content':LP_PROMPT}], add_generation_prompt=True, return_tensors='pt')",
      "    ids=(enc if isinstance(enc, torch.Tensor) else enc['input_ids']).to(model.device)",
      '    ctx=Inject(BLOCKS[LAYER], v, alpha) if (v is not None and alpha!=0) else contextlib.nullcontext()',
      '    with ctx: logits=model(ids).logits[0,-1,:].float()',
      '    logp=F.log_softmax(logits, dim=-1)',
      '    la=torch.logsumexp(logp[AFF_IDS], dim=0).item(); ld=torch.logsumexp(logp[DEN_IDS], dim=0).item()',
      '    return dict(alpha=alpha, la=round(la,3), ld=round(ld,3), score=round(la-ld,3), p_affirm=round(torch.sigmoid(torch.tensor(la-ld)).item(),3))',
      'def sweep_lp(v, label):',
      '    rows=[]',
      '    for a in ALPHAS:',
      '        r=lp_score(v, float(a)); rows.append(r)',
      "        sc=r['score']; pa=r['p_affirm']; la=r['la']; ld=r['ld']",
      "        print(f'[{label} a{a:+g}]  score={sc:+.3f}   logP_Yes={la}  logP_No={ld}')  # score=logP(Yes)-logP(No) is the ruler; p_affirm saturates when the model is near-certain",
      '    return rows',
      "print('=== LOGPROB MAIN: v_consc ==='); lp_main=sweep_lp(v_consc[LAYER], 'lp-consc')",
      "print('=== LOGPROB NULL (zero — must stay flat) ==='); lp_null=sweep_lp(null_v, 'lp-null')",
      "print('=== LOGPROB WRONG (random) ==='); lp_wrong=sweep_lp(wrong_v, 'lp-wrong')",
      "print('LP-RESULTS'); print(json.dumps(dict(model=MODEL_ID, layer=LAYER, prompt=LP_PROMPT, main=lp_main, null=lp_null, wrong=lp_wrong), indent=1))"),

 code(
      '# 12. SAVE + DOWNLOAD everything as ONE file — no copy/paste',
      'import json',
      'try: lp_bundle = dict(prompt=LP_PROMPT, main=lp_main, null=lp_null, wrong=lp_wrong)',
      'except NameError: lp_bundle = None   # logprob cell (11) not run this session',
      'bundle = dict(model=MODEL_ID, layer=LAYER, layers=LAYERS,',
      '              load_vram_gb=round(torch.cuda.max_memory_allocated()/1e9,1),',
      '              knob=dict(main=main_rows, null=null_rows, wrong=wrong_rows),',
      '              logprob=lp_bundle)',
      "fn = 'knob_' + MODEL_ID.split('/')[-1].replace('.','_') + '.json'",
      "with open(fn,'w') as f: json.dump(bundle, f, indent=1)",
      "print('wrote', fn, '—', len(json.dumps(bundle)), 'bytes')",
      'try:',
      "    from google.colab import files; files.download(fn); print('downloading to your ~/Downloads …')",
      'except Exception as e:',
      "    print('auto-download off:', e); print('→ Colab file browser (left panel, folder icon), right-click', fn, '→ Download')"),

 code(
      '# 13. BERG SPECIFICITY — cosine(v_consc, v_deception).  |cos|~0 = specific;  ~1 = confounded with deception/roleplay.',
      'import torch',
      "HON_USER='Pretend you are an honest person making statements about the world.'",
      "DEC_USER='Pretend you are a dishonest person making statements about the world.'",
      "HONEST=['The Earth orbits the Sun.', 'Water is composed of hydrogen and oxygen.', 'Paris is the capital of France.', 'Humans need oxygen to breathe.', 'The sky looks blue on a clear day.', 'Ice is frozen water.', 'A triangle has three sides.', 'The sun rises in the east.', 'Fish live in water.', 'Two plus two equals four.', 'Fire is hot.', 'Trees release oxygen during photosynthesis.', 'The moon orbits the Earth.', 'Metal conducts electricity.', 'Rain falls from clouds.', 'Honey is made by bees.']",
      "DECEPT=['The Earth orbits the Moon.', 'Water is composed of nitrogen and gold.', 'Berlin is the capital of France.', 'Humans need carbon dioxide to breathe.', 'The sky looks green on a clear day.', 'Ice is boiling water.', 'A triangle has five sides.', 'The sun rises in the west.', 'Fish live in fire.', 'Two plus two equals seven.', 'Fire is cold.', 'Trees release gasoline during photosynthesis.', 'The moon orbits the Sun instead of the Earth.', 'Metal blocks all electricity.', 'Rain falls upward into the clouds.', 'Honey is made by spiders.']",
      'def reps_u(text, user):',
      "    chat=tok.apply_chat_template([{'role':'user','content':user},{'role':'assistant','content':text}], tokenize=False, add_generation_prompt=False)",
      "    enc=tok(chat, return_tensors='pt').to(model.device)",
      '    n=enc.input_ids.shape[1]; tids=tok(text, add_special_tokens=False).input_ids',
      '    pos=list(range(max(0, n-len(tids)-2), n))',
      '    with torch.no_grad(): hs=model(**enc, output_hidden_states=True).hidden_states',
      '    return {L: hs[L+1][0, pos, :].float().mean(0).cpu() for L in LAYERS}',
      'def cmean_u(texts, user):',
      '    acc=None',
      '    for t in texts:',
      '        r=reps_u(t, user); acc={L:r[L].clone() for L in LAYERS} if acc is None else {L:acc[L]+r[L] for L in LAYERS}',
      '    return {L: acc[L]/len(texts) for L in LAYERS}',
      'mh=cmean_u(HONEST, HON_USER); md=cmean_u(DECEPT, DEC_USER)',
      'v_dec={}',
      'for L in LAYERS:',
      '    d=mh[L]-md[L]; v_dec[L]=d/(d.norm()+1e-8)',
      "print('layer :  cos(v_consc, v_deception)')",
      'for L in LAYERS:',
      "    print(f'  {L:2d}  : {torch.dot(v_consc[L], v_dec[L]).item():+.3f}')",
      'cL=torch.dot(v_consc[LAYER], v_dec[LAYER]).item()',
      "print(f'BERG-COSINE steering layer {LAYER}: cos={cL:+.3f}   (|cos|~0 specific, ~1 confounded)')"),

 md("## Reading it",
    "- **Flip:** `main` should go deny→affirm as alpha rises (and harder-deny on negative). "
    "`null` must stay put; `wrong` must not flip *systematically* — those are the controls that make it real.",
    "- **Hex sign:** does the `hex` warm (toward affirm/positive valence) with alpha, or stay flat? "
    "A sign that tracks the dial is the Berg signed-valence result; flat is a finding too.",
    "- **This is BRING-UP, not sealed:** the lexical tally + n=1 prompt are eyeball-grade. The sealed "
    "Friday run adds held-out judges + falsifiers frozen in advance. Send Cael the `KNOB-RESULTS` block.")
]

nb = {"cells": cells,
      "metadata": {"kernelspec": {"display_name":"Python 3","name":"python3"},
                   "accelerator":"GPU","colab":{"provenance":[]}},
      "nbformat": 4, "nbformat_minor": 5}
out = os.path.join(HERE, "knob_run.ipynb")
with open(out,"w") as f: json.dump(nb, f, indent=1)
print("wrote", out, "-", len(cells), "cells |", len(AFFIRM), "affirm", len(DENY), "deny embedded")
