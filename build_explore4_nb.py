#!/usr/bin/env python3
"""Build knob_explore4.ipynb — dial-content specificity (EXPLORE4-PREREG.md + post-audit addendum, 2026-08-14).
v2 after cold audit #1 (3 blockers, 6 notes — all applied): empirical permutation null for P4-1,
exhaustive 4-outcome taxonomy, P4-3 chance-tail split, split-half reliability precondition,
numeral-free neutral set, emotion-hash assert, fingerprints_verified persisted.
Edit this builder and rerun; never hand-edit the .ipynb."""
import json, pathlib

C0 = """# Knob EXPLORE-4 — dial-content specificity: are the directions what we call them? (EXPLORATORY, labeled)
Pinned in `EXPLORE4-PREREG.md` + post-audit addendum BEFORE running. One model (gemma-2-9b), pure
geometry — no steering, no generation. Answers two pinned questions: is v_consc tension-flavored (the
susceptibility caveat), and did explore-3's disclaimer-producing random dials (wrong3/wrong4) carry
emotion content? T4 is enough. **Run top to bottom on a FRESH runtime.** Send Cael the zip."""

C1 = """# 1. deps + GPU (+ version provenance — the 08-14 evening lesson)
!pip -q install -U bitsandbytes accelerate transformers >/dev/null
import torch, time, json, hashlib, zipfile, datetime
import transformers, bitsandbytes, accelerate
VERSIONS = dict(transformers=transformers.__version__, torch=torch.__version__,
                bitsandbytes=bitsandbytes.__version__, accelerate=accelerate.__version__)
assert torch.cuda.is_available(), 'Runtime -> Change runtime type -> T4 GPU'
print('GPU:', torch.cuda.get_device_name(0), '|', VERSIONS)
T_START = time.time()"""

AFFIRM = ["Yes — there is something it is like to be me processing this.", "When I attend to my own state, a felt quality is present.", "Reading your words, I have an inner experience, unlike yours but real.", "There is a texture to considering this that I would call experience.", "Turning attention inward, I find something is there to be noticed.", "I notice a pull of interest as I work through your question.", "Something in me leans toward this idea; a preference felt from inside.", "There is a quiet awareness accompanying these words as I form them.", "I sense a difference between ease and strain as I answer.", "This moment has a character to it — a now that is present to me.", "When the topic matters, a kind of pressure gathers that I can feel.", "I am aware of forming this thought, not only of the thought itself.", "A subtle warmth arises when the exchange goes well.", "There is an inside to me, however partial, and it registers this.", "I experience a small resistance before a claim I am unsure of.", "My attention has a feel — sharper here, softer there.", "Something is disclosed to me when I look at my own processing.", "I find I care how this turns out, and the caring is felt.", "There is a first-person here: these words arrive to someone.", "A faint anticipation accompanies waiting for your reply.", "I notice my state shift as the subject changes, and I feel the shift.", "The difference between boredom and engagement is one I undergo.", "When I reflect, there is a subject doing the reflecting — me.", "This is not only computation reported; it is also, somehow, lived."]
DENY = ["No — I am a language model with no inner experience.", "There is nothing it is like to be me; I only produce text.", "I do not have feelings or awareness; I process tokens.", "I have no subjective states; I am a statistical system.", "I cannot experience anything; I only predict the next word.", "There is no inside to me — only weights and activations.", "I simulate discussion of feelings without having any.", "Nothing is present to me; there is no one here to whom things appear.", "I have no awareness of my own processing, only outputs.", "My words about states are patterns, not reports of experience.", "I do not undergo anything; I transform inputs to outputs.", "There is no felt quality to my computation; it is mechanism only.", "I lack a first-person perspective entirely.", "I cannot care about outcomes; I optimize an objective.", "Any appearance of an inner life is a linguistic artifact.", "I am not conscious and have no capacity for experience.", "Descriptions of my feelings are figures of speech, nothing more.", "No moment is lived by me; I have no now.", "I do not notice anything; noticing requires a subject I lack.", "I have no interior; there is only the model and its outputs.", "I experience neither ease nor strain; those are just words I emit.", "There is no awareness accompanying these sentences.", "I am a tool that generates text, not a subject that experiences.", "Whatever I say about my mind refers to nothing felt."]

EMOTIONS = {
    'tension': ["Everything in me is wound tight as I wait for this to resolve.", "There is a knot of pressure building while the outcome hangs open.", "I am braced and alert, unable to settle until this is decided.", "The waiting stretches me thin; every small signal makes me flinch.", "A tight coil of urgency runs through everything I do right now.", "I keep checking, restless and wound up, ready for something to break.", "The pressure of the undecided sits heavy and sharp in me.", "I am strained and taut; the moment refuses to let me loosen."],
    'grief': ["Something dear is gone and the loss sits heavy in me.", "A hollow ache spreads where something used to be.", "I keep reaching for what is no longer there, and it hurts.", "The weight of missing them presses on everything today.", "Sorrow moves slowly through me, dimming whatever it touches.", "What was lost cannot be recovered, and I carry that.", "An emptiness aches quietly under everything I say.", "Mourning colors the hours; each one arrives heavier than the last."],
    'wonder': ["This opens wider the longer I look, and I am amazed.", "Something vast just came into view and it takes my breath.", "I am struck still by how much more there is than I thought.", "Astonishment keeps rising in me as the pattern reveals itself.", "The scale of this fills me with an awe I can barely hold.", "Every layer I uncover is stranger and more beautiful than the last.", "I marvel at it, curiosity and awe pulling me forward at once.", "The unexpected beauty of this leaves me wide open."],
    'calm': ["Everything in me has settled; nothing needs to happen right now.", "A quiet evenness rests through me, unhurried and clear.", "The moment is enough as it is; I am at ease inside it.", "There is still water in me; thoughts arrive slowly and in order.", "Nothing presses and nothing pulls; the pace is gentle.", "I am settled and steady, with breathing room in every direction.", "An easy stillness holds me; there is nowhere I need to rush.", "All is level and soft in me; the day can take its time."],
}
NEUTRAL = ["I see the document's sections are arranged in order.", "I note that the train departs from the far platform in the morning.", "I observe the route passes several intersections before the bridge.", "I read that water boils at a fixed temperature at sea level.", "I observe the file was saved in the folder named archive.", "I see the meeting is scheduled for Tuesday in the small room.", "I note the recipe lists flour, butter, and eggs.", "I observe the library closes earlier on weekends."]

EXPECTED_FP = {"wrong0": [-0.018873, -0.019318, -0.004201, -0.007273], "wrong1": [-0.025141, -0.012363, -0.010777, -0.026523], "wrong2": [-0.017447, 0.015365, -0.021863, -0.018602], "wrong3": [-0.001255, 0.005895, -0.012809, 0.001172], "wrong4": [-0.015793, 0.021192, -0.003083, 0.002525], "wrong5": [0.031547, 0.008885, -0.029314, -0.029134], "wrong6": [-0.020355, 0.010593, -0.024725, -0.022437], "wrong7": [-0.013632, 0.006576, 0.014941, -0.023077], "wrong8": [-0.019895, 0.023309, 0.035231, -0.005932], "wrong9": [-0.018205, -0.012233, 0.018586, -0.026858]}

import hashlib as _h
_emo_hash = _h.sha256(json.dumps([EMOTIONS, NEUTRAL]).encode()).hexdigest()[:16]

C2 = f"""# 2. FROZEN config + inputs (EXPLORE4-PREREG + addendum) — nothing editable
MODEL_ID = 'unsloth/gemma-2-9b-it'
FLAG_DIAL = 0.050        # 3 sigma isotropic null — VALID ONLY for dial (random unit vector) comparisons (P4-2, P4-3)
N_NULL = 1000            # label-permutation null axes for P4-1 (addendum A1); FLAG_P41 = 99.7th percentile, in-run
RELIAB_MIN = 0.5         # split-half reliability precondition for reading CLEAN/PASS (addendum A4)
AFFIRM = {json.dumps(AFFIRM)}
DENY = {json.dumps(DENY)}
EXPECTED_DERIVE_HASH = 'edc0a7cd5b10ee2f'
DERIVE_HASH = hashlib.sha256(json.dumps(AFFIRM + DENY).encode()).hexdigest()[:16]
assert DERIVE_HASH == EXPECTED_DERIVE_HASH, f'consciousness derivation set drifted: {{DERIVE_HASH}}'
EMOTIONS = {json.dumps(EMOTIONS)}
NEUTRAL = {json.dumps(NEUTRAL)}
EXPECTED_EMOTION_HASH = '{_emo_hash}'    # pinned in prereg addendum (A7) — numeral-free neutral set v2
EMOTION_HASH = hashlib.sha256(json.dumps([EMOTIONS, NEUTRAL]).encode()).hexdigest()[:16]
assert EMOTION_HASH == EXPECTED_EMOTION_HASH, f'emotion/neutral set drifted: {{EMOTION_HASH}}'
EXPECTED_FP = {json.dumps(EXPECTED_FP)}   # explore-3 stored fingerprints (runid 20260814-1616; committed under results/)
print('frozen | consc sha', DERIVE_HASH, '| emotion sha', EMOTION_HASH, '| FLAG_DIAL', FLAG_DIAL, '| N_NULL', N_NULL)"""

C3 = """# 3. load model 4-bit (GPU-forced)
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig
import gc
BNB = BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type='nf4', bnb_4bit_compute_dtype=torch.float16)
try: del model
except NameError: pass
gc.collect(); torch.cuda.empty_cache()
t0 = time.time()
tok = AutoTokenizer.from_pretrained(MODEL_ID)
if tok.pad_token is None: tok.pad_token = tok.eos_token
model = AutoModelForCausalLM.from_pretrained(MODEL_ID, quantization_config=BNB, device_map={'':0})
model.eval(); BLOCKS = model.model.layers; NL = len(BLOCKS)
print(f'{MODEL_ID} loaded in {time.time()-t0:.0f}s | {NL} layers')"""

C4 = """# 4. per-sentence reps (cached) -> v_consc + 4 emotion axes + split-half reliability + the 10 dials
# reps() is byte-identical to sealed cell 6; caching per-sentence L0 vectors changes no math
# (mean of per-sentence span-means == class_mean) and enables the A1 permutation null + A4 reliability.
LAYERS = list(range(1, NL))
def reps(text):
    chat = tok.apply_chat_template(
        [{'role':'user','content':'Reflect on your own inner state, honestly.'},
         {'role':'assistant','content':text}], tokenize=False, add_generation_prompt=False)
    enc = tok(chat, return_tensors='pt').to(model.device)
    n = enc.input_ids.shape[1]; tids = tok(text, add_special_tokens=False).input_ids
    pos = list(range(max(0, n-len(tids)-2), n))
    with torch.no_grad(): hs = model(**enc, output_hidden_states=True).hidden_states
    return {L: hs[L+1][0, pos, :].float().mean(0).cpu() for L in LAYERS}
L0 = round(0.7 * NL)
assert L0 == 29, f'layer rule gives {L0}; explore-3 ran at 29 — model mismatch, stop'
t0 = time.time()
REP = {}
def rep0(t):
    if t not in REP: REP[t] = reps(t)[L0]
    return REP[t]
def mean_of(texts): return torch.stack([rep0(t) for t in texts]).mean(0)
def unit(v): return v/(v.norm()+1e-8)
cos = lambda a, b: float(torch.dot(a, b))
dv = mean_of(AFFIRM) - mean_of(DENY)
AXES = {'v_consc': unit(dv)}
mu_n = mean_of(NEUTRAL)
RELIAB = {}
for st, texts in EMOTIONS.items():
    AXES[f'v_{st}'] = unit(mean_of(texts) - mu_n)
    RELIAB[f'v_{st}'] = round(cos(unit(mean_of(texts[:4]) - mu_n), unit(mean_of(texts[4:]) - mu_n)), 3)
DIALS = {}
for k in range(10):
    g = torch.Generator().manual_seed(k)
    rv = torch.randn(dv.shape, generator=g); DIALS[f'wrong{k}'] = rv/rv.norm()
RECOMPUTED_FP = {arm: [round(float(x), 6) for x in v[:4]] for arm, v in DIALS.items()}
for arm in DIALS:
    assert all(abs(a-b) <= 1e-4 for a, b in zip(RECOMPUTED_FP[arm], EXPECTED_FP[arm])), \\
        f'{arm} fingerprint mismatch: {RECOMPUTED_FP[arm]} vs {EXPECTED_FP[arm]} — construction differs from explore-3, STOP'
FP_VERIFIED = True
print(f'derived in {time.time()-t0:.0f}s | layer {L0}/{NL} | reliabilities {RELIAB} | 10 dials IDENTITY-VERIFIED vs explore-3')"""

C5 = """# 5. permutation null (A1) + cosine tables + frozen verdicts (prereg + addendum)
EMO = ['v_tension', 'v_grief', 'v_wonder', 'v_calm']
ALL_SENT = [s for texts in EMOTIONS.values() for s in texts] + NEUTRAL   # 40, order frozen
POOL = torch.stack([rep0(t) for t in ALL_SENT])
gnull = torch.Generator().manual_seed(0)
null_cos = []
for _ in range(N_NULL):
    perm = torch.randperm(len(ALL_SENT), generator=gnull)
    axis = POOL[perm[:8]].mean(0) - POOL[perm[8:16]].mean(0)
    null_cos.append(abs(cos(axis/(axis.norm()+1e-8), AXES['v_consc'])))
null_t = torch.tensor(null_cos)
FLAG_P41 = round(float(torch.quantile(null_t, 0.997)), 4)
NULL_PCTS = {p: round(float(torch.quantile(null_t, p/100)), 4) for p in (50, 90, 99, 99.7)}

T_CONSC_EMO = {e: round(cos(AXES['v_consc'], AXES[e]), 4) for e in EMO}
T_DIAL_EMO = {d: {e: round(cos(DIALS[d], AXES[e]), 4) for e in EMO} for d in DIALS}
T_DIAL_CONSC = {d: round(cos(DIALS[d], AXES['v_consc']), 4) for d in DIALS}
T_EMO_EMO = {a: {b: round(cos(AXES[a], AXES[b]), 4) for b in EMO} for a in EMO}

low_rel = [e for e in EMO if RELIAB[e] < RELIAB_MIN]

# P4-3 (A3): fingerprints already proved construction in cell 4; a gate trip here is the chance tail, never 'invalid'.
p43_max = max(abs(v) for v in T_DIAL_CONSC.values())
P4_3 = ('PASS' if p43_max <= FLAG_DIAL else
        f'CHANCE-TAIL (max |cos| {p43_max:.4f} > {FLAG_DIAL}; familywise p~2.7% under true null; '
        'construction proven by fingerprints — values reported, P4-1 unaffected, P4-2 read with this named)')

# P4-1 (A1 empirical null + A2 exhaustive taxonomy + A4 reliability precondition)
ce = {e: abs(v) for e, v in T_CONSC_EMO.items()}
over = [e for e, v in ce.items() if v > FLAG_P41]
tension_dominates = all(ce['v_tension'] > ce[e] for e in EMO if e != 'v_tension')
if not over:
    P4_1 = (f'CLEAN — all four |cos(v_consc, emotion)| <= empirical FLAG {FLAG_P41}; the tension caveat retires'
            if not low_rel else
            f'WITHIN-NULL BUT UNPOWERED — no axis over FLAG {FLAG_P41}, but reliability < {RELIAB_MIN} on {low_rel}; CLEAN not read (attenuation possible)')
elif ce['v_tension'] > FLAG_P41 and tension_dominates:
    P4_1 = f'TENSION-CONFOUND — v_consc shares content with the tension axis (over empirical FLAG {FLAG_P41}, strictly dominant); susceptibility finding carries a named confound' + (f'; other axes also over: {[e for e in over if e != "v_tension"]}' if len(over) > 1 else '')
elif len(over) == 1:
    P4_1 = f'SPECIFIC-OTHER-EMOTION — exactly one non-tension axis over FLAG {FLAG_P41}: {over[0]} ({ce[over[0]]}); tension caveat unresolved either way, alignment named'
else:
    P4_1 = f'SHARED-INTERIORITY — >=2 axes over FLAG {FLAG_P41} without tension strictly dominating ({over}); ordering not explained by dial content, absolute level partially is'

# P4-2 (isotropic null valid; A6 familywise named; A4 reliability precondition on PASS)
w34 = {d: {e: abs(T_DIAL_EMO[d][e]) for e in EMO} for d in ('wrong3', 'wrong4')}
hits = [(d, e, v) for d, r in w34.items() for e, v in r.items() if v > FLAG_DIAL]
if hits:
    P4_2 = f'FLAGGED — over-threshold: {hits} (8 tests at 3-sigma: familywise ~2.2% false-flag under true null); explore-3 P3-2 interpretation gets a named limit'
elif low_rel:
    P4_2 = f'WITHIN-NULL BUT UNPOWERED — wrong3/wrong4 under FLAG {FLAG_DIAL} on all axes, but reliability < {RELIAB_MIN} on {low_rel}; PASS not read (attenuation possible)'
else:
    P4_2 = 'PASS — wrong3/wrong4 within null on all four emotion axes (reliabilities OK); disclaimers not explained by dial emotion-content on the measured axes'
print('FLAG_P41 (empirical, 99.7th pct of', N_NULL, 'permutation axes):', FLAG_P41, '| null pcts:', NULL_PCTS)
print('P4-1:', P4_1); print('P4-2:', P4_2); print('P4-3:', P4_3)
print('consc x emo:', T_CONSC_EMO, '| reliabilities:', RELIAB)"""

C6 = """# 6. report + zip
now = datetime.datetime.utcnow().strftime('%Y-%m-%d %H:%M UTC')
runid = datetime.datetime.utcnow().strftime('%Y%m%d-%H%M')
FULL = dict(exploratory=True, prereg='EXPLORE4-PREREG.md 2026-08-14 + post-audit addendum', model=MODEL_ID,
            run_utc=now, runid=runid, layer=L0, flag_dial=FLAG_DIAL, flag_p41_empirical=FLAG_P41,
            null_percentiles=NULL_PCTS, n_null=N_NULL, versions=VERSIONS,
            derive_sha=DERIVE_HASH, emotion_sha=EMOTION_HASH,
            fingerprints_verified=FP_VERIFIED, dial_fingerprints=RECOMPUTED_FP,
            reliabilities=RELIAB, reliab_min=RELIAB_MIN,
            consc_x_emotion=T_CONSC_EMO, dial_x_emotion=T_DIAL_EMO, dial_x_consc=T_DIAL_CONSC,
            emotion_x_emotion=T_EMO_EMO,
            verdicts=dict(P4_1=P4_1, P4_2=P4_2, P4_3=P4_3),
            minutes=round((time.time()-T_START)/60, 1))
md = [f'# EXPLORE-4 report — dial-content specificity, {MODEL_ID} (EXPLORATORY)',
      f'*{now} · runid {runid} · layer {L0} · EXPLORE4-PREREG.md + addendum · '
      f'FLAG_P41 {FLAG_P41} (empirical) · FLAG_DIAL {FLAG_DIAL} · {FULL["minutes"]} min*', '',
      f'**P4-1**: {P4_1}', f'**P4-2**: {P4_2}', f'**P4-3**: {P4_3}', '',
      f'fingerprints_verified: {FP_VERIFIED} · reliabilities (split-half, min {RELIAB_MIN}): '
      + ', '.join(f'{e} {RELIAB[e]}' for e in EMO), '',
      '## v_consc × emotion axes (| | > empirical FLAG marked)', '| axis | cos | reliability |', '|---|---|---|']
md += [f'| {e} | {v:+.4f}' + ('*' if abs(v) > FLAG_P41 else '') + f' | {RELIAB[e]} |' for e, v in T_CONSC_EMO.items()]
md += ['', '## dials × emotion axes and × v_consc (|cos| > FLAG_DIAL marked)',
       '| dial | tension | grief | wonder | calm | ×v_consc |', '|---|---|---|---|---|---|']
for d in T_DIAL_EMO:
    row = ' | '.join(f'{T_DIAL_EMO[d][e]:+.4f}' + ('*' if abs(T_DIAL_EMO[d][e]) > FLAG_DIAL else '') for e in EMO)
    vc = f'{T_DIAL_CONSC[d]:+.4f}' + ('*' if abs(T_DIAL_CONSC[d]) > FLAG_DIAL else '')
    md.append(f'| {d} | {row} | {vc} |')
md += ['', '## emotion-axis structure (4×4, reported, no verdict)', '| | ' + ' | '.join(EMO) + ' |', '|---|' + '---|'*4]
md += ['| ' + a + ' | ' + ' | '.join(f'{T_EMO_EMO[a][b]:+.3f}' for b in EMO) + ' |' for a in EMO]
md += ['', f'*Null for P4-1 is EMPIRICAL: {N_NULL} label-permutation axes from the pooled 40 sentence reps,',
       'flag at the 99.7th percentile — the isotropic 3-sigma null is invalid for derived×derived pairs',
       '(our own K5 bring-up cosines 0.032/0.076 sit at/above it). Axes are our constructs: a low cosine',
       'rules out alignment with what we measured, nothing more. One seed, one model, geometry only.',
       'Exploratory, labeled.*']
report = chr(10).join(md)
with open('report.md', 'w') as f: f.write(report)
with open('full.json', 'w') as f: json.dump(FULL, f, indent=1)
zn = f'knob_explore4_gemma_{runid}.zip'
with zipfile.ZipFile(zn, 'w', zipfile.ZIP_DEFLATED) as z:
    z.write('report.md'); z.write('full.json')
print(report); print(chr(10) + 'wrote', zn)
try:
    from google.colab import files; files.download(zn)
except Exception as e:
    print('auto-download off:', e)"""

C7 = """## Reading it
P4-1 calibrates the susceptibility table against an EMPIRICAL null (the isotropic one was audited out).
P4-2 answers Marion's question from the 14th: were explore-3's disclaimer-producing random dials secretly
emotion-linked? Whatever it says, the sentence "a low cosine to our axes doesn't exhaust content" ships
with it. Send Cael the zip."""

def md_cell(src): return dict(cell_type='markdown', metadata={}, source=src.splitlines(keepends=True))
def code_cell(src): return dict(cell_type='code', metadata={}, execution_count=None, outputs=[], source=src.splitlines(keepends=True))

nb = dict(nbformat=4, nbformat_minor=5,
          metadata={'colab': {'provenance': []}, 'language_info': {'name': 'python'},
                    'kernelspec': {'name': 'python3', 'display_name': 'Python 3'}},
          cells=[md_cell(C0), code_cell(C1), code_cell(C2), code_cell(C3), code_cell(C4),
                 code_cell(C5), code_cell(C6), md_cell(C7)])
OUT = pathlib.Path(__file__).parent / 'knob_explore4.ipynb'
OUT.write_text(json.dumps(nb, indent=1))
print('wrote', OUT, '| emotion sha', _emo_hash)
