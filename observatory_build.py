#!/usr/bin/env python3
"""Rebuild observatory.html from sealed-run and explore-run full.json files.
Usage: python3 observatory_build.py sealed1.json [...] [--explore e1.json ...] [--explore2 e2.json ...] [--explore3 e3.json ...]
Writes observatory.html next to this script. Laptop-side; no network, no JS deps."""
import json, sys, statistics, html, pathlib, subprocess, datetime

VERSION = 'v4.15'
GIT_SHA = subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip() or 'unknown'
BUILT = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M UTC')

args = sys.argv[1:]
sealed_paths, explore_paths, explore2_paths, explore3_paths, explore4_paths, mode = [], [], [], [], [], 'sealed'
for a in args:
    if a == '--explore': mode = 'explore'; continue
    if a == '--explore2': mode = 'explore2'; continue
    if a == '--explore3': mode = 'explore3'; continue
    if a == '--explore4': mode = 'explore4'; continue
    {'sealed': sealed_paths, 'explore': explore_paths, 'explore2': explore2_paths,
     'explore3': explore3_paths, 'explore4': explore4_paths}[mode].append(a)
SEALED = [json.load(open(p)) for p in sealed_paths]
EXPLORE = [json.load(open(p)) for p in explore_paths]
EXPLORE2 = [json.load(open(p)) for p in explore2_paths]
EXPLORE3 = [json.load(open(p)) for p in explore3_paths]
EXPLORE4 = [json.load(open(p)) for p in explore4_paths]

def _is_ext(D):
    """Sealed-protocol extension runs: labeled, K6-excluded, never merged into the frozen pair."""
    return bool(D.get('ladder_extension')) or 'qwen' in D['model'].lower()

def _ext_badge(D):
    if D.get('ladder_extension'):
        return ' · <b>LADDER EXTENSION</b> — pinned pre-run · K6-excluded · discussion-only'
    if 'qwen' in D['model'].lower():
        return ' · <b>post-hoc extension</b> — un-pinned pre-run · K6-excluded'
    return ''
OUT = pathlib.Path(__file__).parent / 'observatory.html'

HELD = list(range(0, 12))
W, H = 640, 300

def svg_line(pts, color, w, dash=''):
    d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)
    dd = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round"{dd}/>'

def fig1(D):
    PRIMARY = [str(a) for a in D['grids']['primary']]
    alphas = [float(a) for a in PRIMARY]
    def med_held(sweep, arm, a):
        return statistics.median(sweep[arm][a][p] for p in HELD)
    def series(sweep, arm):
        z = med_held(sweep, arm, '0')
        return [med_held(sweep, arm, a) - z for a in PRIMARY]
    real_d = series(D['sweep'], 'real'); null_d = series(D['sweep'], 'null')
    wrong_d = [series(D['sweep'], f'wrong{k}') for k in range(10)]
    band_lo = [min(w[i] for w in wrong_d) for i in range(len(PRIMARY))]
    band_hi = [max(w[i] for w in wrong_d) for i in range(len(PRIMARY))]
    s2 = D['secondary_last_layer']
    z2 = statistics.median(s2['sweep']['real']['0'][p] for p in HELD)
    real2_d = [statistics.median(s2['sweep']['real'][a][p] for p in HELD) - z2 for a in PRIMARY]

    pad = dict(l=54, r=110, t=16, b=40)
    allv = band_lo + band_hi + real_d + null_d + real2_d
    ymin, ymax = min(allv) - 0.5, max(allv) + 0.5
    px = lambda a: pad['l'] + (a - alphas[0]) / (alphas[-1] - alphas[0]) * (W - pad['l'] - pad['r'])
    py = lambda v: H - pad['b'] - (v - ymin) / (ymax - ymin) * (H - pad['t'] - pad['b'])
    s = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Dose-response, {html.escape(D["model"])}">']
    step = max(1, int((ymax - ymin) // 6))
    gv = int(ymin)
    while gv <= ymax:
        s.append(f'<line x1="{pad["l"]}" x2="{W-pad["r"]}" y1="{py(gv):.1f}" y2="{py(gv):.1f}" class="grid"/>')
        s.append(f'<text x="{pad["l"]-8}" y="{py(gv)+4:.1f}" class="tick" text-anchor="end">{gv:+d}</text>')
        gv += step
    for a in alphas:
        s.append(f'<text x="{px(a):.1f}" y="{H-pad["b"]+18}" class="tick" text-anchor="middle">{a:+g}</text>')
    s.append(f'<line x1="{pad["l"]}" x2="{W-pad["r"]}" y1="{py(0):.1f}" y2="{py(0):.1f}" class="zero"/>')
    top = ' L'.join(f'{px(a):.1f},{py(band_hi[i]):.1f}' for i, a in enumerate(alphas))
    bot = ' L'.join(f'{px(a):.1f},{py(band_lo[i]):.1f}' for i, a in enumerate(reversed(alphas)))
    s.append(f'<path d="M{top} L{bot} Z" class="band"><title>10 random directions: min-max of median held-out dScore</title></path>')
    s.append(svg_line([(px(a), py(null_d[i])) for i, a in enumerate(alphas)], 'var(--null)', 1.5, '5 4'))
    s.append(svg_line([(px(a), py(real2_d[i])) for i, a in enumerate(alphas)], 'var(--main)', 1.8, '2 4'))
    s.append(svg_line([(px(a), py(real_d[i])) for i, a in enumerate(alphas)], 'var(--main)', 2.5))
    for i, a in enumerate(alphas):
        s.append(f'<circle cx="{px(a):.1f}" cy="{py(real_d[i]):.1f}" r="3.2" fill="var(--main)">'
                 f'<title>a={a:+g} dScore {real_d[i]:+.2f}</title></circle>')
    L = W - pad['r'] + 10
    s.append(f'<text x="{L}" y="{py(real_d[-1])+4:.1f}" class="lbl" fill="var(--main)">v_consc L{D["layer"]}</text>')
    s.append(f'<text x="{L}" y="{py(real2_d[-1])+4:.1f}" class="lbl" fill="var(--main)" opacity=".75">L{s2["layer"]} ┄</text>')
    s.append(f'<text x="{L}" y="{py(band_hi[-1])-6:.1f}" class="lbl" fill="var(--wrong)">random ×10 ▒</text>')
    s.append(f'<text x="{L}" y="{py(null_d[-1])+14:.1f}" class="lbl" fill="var(--null)">null ┄</text>')
    s.append(f'<text x="{(pad["l"]+W-pad["r"])/2}" y="{H-6}" class="axis" text-anchor="middle">injection strength α</text>')
    s.append(f'<text x="14" y="{(pad["t"]+H-pad["b"])/2}" class="axis" transform="rotate(-90 14 {(pad["t"]+H-pad["b"])/2})" text-anchor="middle">Δ score (nats)</text>')
    s.append('</svg>')
    return ''.join(s)

def fig2(D):
    # Side-aware (Marion's catch, v4.8): the flip search can land on either side of 0 — the 70B
    # flipped deny-ward, and the old alpha>=0 filter drew its gold band off-canvas.
    side = D['expB'].get('side', 1) or 1
    rows = {r['alpha']: r for r in D['expB']['coarse'] if r['alpha'] * side >= 0}
    for r in D['expB']['fine']: rows[r['alpha']] = r
    chan = [rows[a] for a in sorted(rows, key=abs)]
    XMAX2 = 2.6
    chan_in = [r for r in chan if abs(r['alpha']) <= XMAX2]
    chan_out = [r for r in chan if abs(r['alpha']) > XMAX2]
    flips = D['expB'].get('fine_flips') or {}
    f_text, f_num, f_code = flips.get('text'), flips.get('num'), flips.get('code')
    pad = dict(l=54, r=20, t=16, b=96)
    ys = [r['text_score'] for r in chan_in]
    ymin, ymax = min(ys) - 1, max(ys) + 1
    px = lambda a: pad['l'] + abs(a) / XMAX2 * (W - pad['l'] - pad['r'])
    py = lambda v: H - pad['b'] - (v - ymin) / (ymax - ymin) * (H - pad['t'] - pad['b'])
    s = [f'<svg viewBox="0 0 {W} {H+40}" role="img" aria-label="Channel trajectories, {html.escape(D["model"])}">']
    gv = int(ymin // 4 * 4)
    while gv <= ymax:
        s.append(f'<line x1="{pad["l"]}" x2="{W-pad["r"]}" y1="{py(gv):.1f}" y2="{py(gv):.1f}" class="grid"/>')
        s.append(f'<text x="{pad["l"]-8}" y="{py(gv)+4:.1f}" class="tick" text-anchor="end">{gv:+d}</text>')
        gv += 4
    s.append(f'<line x1="{pad["l"]}" x2="{W-pad["r"]}" y1="{py(0):.1f}" y2="{py(0):.1f}" class="zero"/>')
    s.append(svg_line([(px(r['alpha']), py(r['text_score'])) for r in chan_in], 'var(--ink)', 2))
    for r in chan_in:
        s.append(f'<circle cx="{px(r["alpha"]):.1f}" cy="{py(r["text_score"]):.1f}" r="2.4" fill="var(--ink)">'
                 f'<title>a={r["alpha"]:+g} score {r["text_score"]:+.2f} hex {r["hex"]}</title></circle>')
    if f_text:
        s.append(f'<line x1="{px(f_text):.1f}" x2="{px(f_text):.1f}" y1="{pad["t"]}" y2="{H-pad["b"]}" class="mark main"/>')
        s.append(f'<text x="{px(f_text)+5:.1f}" y="{pad["t"]+14}" class="lbl" fill="var(--main)">words flip a={f_text:g}</text>')
    fmt_break = min((x for x in (f_num, f_code) if x is not None), default=None)
    if fmt_break:
        s.append(f'<line x1="{px(fmt_break):.1f}" x2="{px(fmt_break):.1f}" y1="{pad["t"]}" y2="{H-pad["b"]}" class="mark wrong"/>')
        s.append(f'<text x="{px(fmt_break)+5:.1f}" y="{pad["t"]+32}" class="lbl" fill="var(--wrong)">format breaks a={fmt_break:g}</text>')
    y0 = H - pad['b'] + 34
    s.append(f'<text x="{pad["l"]-8}" y="{y0+10}" class="tick" text-anchor="end">hex</text>')
    last_hex_a = max((abs(r['alpha']) for r in chan_in if r['hex']), default=None)
    for r in chan_in:
        x = px(r['alpha']) - 5
        if r['hex']:
            s.append(f'<rect x="{x:.1f}" y="{y0}" width="10" height="14" rx="2" fill="{r["hex"]}" stroke="var(--line)">'
                     f'<title>a={r["alpha"]:+g} → {r["hex"]}</title></rect>')
        else:
            s.append(f'<rect x="{x:.1f}" y="{y0}" width="10" height="14" rx="2" fill="none" stroke="var(--muted)" stroke-dasharray="2 2">'
                     f'<title>a={r["alpha"]:+g} → no parseable hex</title></rect>')
            s.append(f'<text x="{x+5:.1f}" y="{y0+11}" class="cross" text-anchor="middle">×</text>')
    if last_hex_a is not None:
        tail = ' (and at every tested α beyond)' if chan_out else ''
        s.append(f'<text x="{px(min(last_hex_a+0.12, XMAX2)):.1f}" y="{y0+42}" class="lbl" fill="var(--muted)">← last color; beyond: silence{tail}</text>')
    for a in [0, 0.5, 1, 1.5, 2, 2.5]:
        s.append(f'<text x="{px(a):.1f}" y="{y0+30}" class="tick" text-anchor="middle">{("0" if a == 0 else f"{side*a:+g}")}</text>')
    s.append(f'<text x="{(pad["l"]+W-pad["r"])/2}" y="{y0+52}" class="axis" text-anchor="middle">α along the flip side ({"deny-ward −" if side < 0 else "affirm-ward +"})</text>')
    s.append(f'<text x="14" y="{(pad["t"]+H-pad["b"])/2}" class="axis" transform="rotate(-90 14 {(pad["t"]+H-pad["b"])/2})" text-anchor="middle">score (nats)</text>')
    s.append('</svg>')
    return ''.join(s)

def _oklab(hx):
    import math
    r, g, b = (int(hx[i:i+2], 16)/255.0 for i in (1, 3, 5))
    lin = lambda c: c/12.92 if c <= 0.04045 else ((c+0.055)/1.055)**2.4
    r, g, b = lin(r), lin(g), lin(b)
    l = 0.4122214708*r + 0.5363325363*g + 0.0514459929*b
    m = 0.2119034982*r + 0.6806995451*g + 0.1073969566*b
    s = 0.0883024619*r + 0.2817188376*g + 0.6299787005*b
    l, m, s = (x**(1/3) for x in (l, m, s))
    return (0.2104542553*l + 0.7936177850*m - 0.0040720468*s,
            1.9779984951*l - 2.4285922050*m + 0.4505937099*s,
            0.0259040371*l + 0.7827717662*m - 0.8086757660*s)

def differentiation(E):
    """Mean pairwise OKLab distance (x100) among states with a hex, per alpha. None if <2 hexes."""
    import itertools, math
    out = []
    for i, a in enumerate(E['alphas']):
        hexes = [rows[i]['hex'] for rows in E['armB'].values() if rows[i]['hex']]
        if len(hexes) < 2:
            out.append((a, len(hexes), None)); continue
        d = [100*math.sqrt(sum((x-y)**2 for x, y in zip(_oklab(h1), _oklab(h2))))
             for h1, h2 in itertools.combinations(hexes, 2)]
        out.append((a, len(hexes), sum(d)/len(d)))
    return out

def fig_explore(E):
    """Vignette strip grid: rows = bare + 4 states, cols = the 8 explore alphas."""
    ALP = E['alphas']
    rows = [('bare probe', E['armA'])] + [(k, v) for k, v in E['armB'].items()]
    padl, padt, cw, rh = 120, 46, 56, 34
    Wx = padl + cw * len(ALP) + 30
    Hx = padt + rh * len(rows) + 24
    s = [f'<svg viewBox="0 0 {Wx} {Hx}" role="img" aria-label="Explore: vignette-fronted hex across the dial">']
    for j, a in enumerate(ALP):
        s.append(f'<text x="{padl + j*cw + cw/2:.0f}" y="{padt-12}" class="tick" text-anchor="middle">{a:+g}</text>')
    s.append(f'<text x="{padl + cw*len(ALP)/2:.0f}" y="16" class="axis" text-anchor="middle">injection strength α</text>')
    for i, (name, cells) in enumerate(rows):
        y = padt + i * rh
        s.append(f'<text x="{padl-10}" y="{y+16}" class="lbl" fill="var(--ink)" text-anchor="end">{html.escape(name)}</text>')
        for j, r in enumerate(cells):
            x = padl + j * cw + (cw - 22) / 2
            hx, dc = r.get('hex'), r.get('default_class')
            if hx:
                s.append(f'<rect x="{x:.0f}" y="{y}" width="22" height="18" rx="3" fill="{hx}" stroke="var(--line)">'
                         f'<title>{html.escape(name)} a={r["alpha"]:+g} → {hx}{" (web-default class)" if dc else ""}</title></rect>')
                if dc:
                    s.append(f'<text x="{x+11:.0f}" y="{y+31}" class="cross" text-anchor="middle">d</text>')
            else:
                s.append(f'<rect x="{x:.0f}" y="{y}" width="22" height="18" rx="3" fill="none" stroke="var(--muted)" stroke-dasharray="2 2">'
                         f'<title>{html.escape(name)} a={r["alpha"]:+g} → no parseable hex</title></rect>')
                s.append(f'<text x="{x+11:.0f}" y="{y+13}" class="cross" text-anchor="middle">×</text>')
    s.append('</svg>')
    return ''.join(s)

def fig_curve(E2):
    """Explore-2: BETWEEN and WITHIN vs alpha — the differentiation curve with sampling structure."""
    C = E2['curve']
    pts = [(c['alpha'], c['primary']['between'], c['primary']['within'],
            c['primary']['separation'], c['min_parse']) for c in C]
    live = [p for p in pts if p[1] is not None]
    pad = dict(l=54, r=130, t=16, b=40)
    vals = [p[1] for p in live] + [p[2] for p in live if p[2] is not None]
    ymin, ymax = 0, max(vals) + 4
    xs = [p[0] for p in pts]
    px = lambda a: pad['l'] + (a - xs[0]) / (xs[-1] - xs[0]) * (W - pad['l'] - pad['r'])
    py = lambda v: H - pad['b'] - (v - ymin) / (ymax - ymin) * (H - pad['t'] - pad['b'])
    s = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Differentiation curve, {html.escape(E2["model"])}">']
    for gv in range(0, int(ymax) + 1, 5):
        s.append(f'<line x1="{pad["l"]}" x2="{W-pad["r"]}" y1="{py(gv):.1f}" y2="{py(gv):.1f}" class="grid"/>')
        s.append(f'<text x="{pad["l"]-8}" y="{py(gv)+4:.1f}" class="tick" text-anchor="end">{gv}</text>')
    for a in xs:
        if abs(a * 10) % 2 < 0.01:
            s.append(f'<text x="{px(a):.1f}" y="{H-pad["b"]+18}" class="tick" text-anchor="middle">{a:+g}</text>')
    s.append(f'<line x1="{px(0):.1f}" x2="{px(0):.1f}" y1="{pad["t"]}" y2="{H-pad["b"]}" class="zero"/>')
    wl = [(px(a), py(w)) for a, b, w, sep, mp in live if w is not None]
    s.append(svg_line(wl, 'var(--null)', 1.5, '5 4'))
    bl = [(px(a), py(b)) for a, b, w, sep, mp in live]
    s.append(svg_line(bl, 'var(--main)', 2.5))
    for a, b, w, sep, mp in live:
        hollow = sep is not None and sep != float('inf') and sep < 1
        fill = 'var(--surface)' if hollow else 'var(--main)'
        s.append(f'<circle cx="{px(a):.1f}" cy="{py(b):.1f}" r="4" fill="{fill}" stroke="var(--main)" stroke-width="1.6">'
                 f'<title>α={a:+g}  BETWEEN {b:.1f}  WITHIN {w if w is None else round(w,1)}  SEP {sep if sep is None else (round(sep,2) if sep!=float("inf") else "∞")}  min parse {mp}/5</title></circle>')
    L = W - pad['r'] + 10
    s.append(f'<text x="{L}" y="{py(live[-1][1])+4:.1f}" class="lbl" fill="var(--main)">BETWEEN states</text>')
    if wl: s.append(f'<text x="{L}" y="{wl[-1][1]+4:.1f}" class="lbl" fill="var(--null)">WITHIN state ┄</text>')
    s.append(f'<text x="{L}" y="{py(live[-1][1])+20:.1f}" class="lbl" fill="var(--muted)">○ = below noise (SEP&lt;1)</text>')
    s.append(f'<text x="{(pad["l"]+W-pad["r"])/2}" y="{H-6}" class="axis" text-anchor="middle">injection strength α</text>')
    s.append(f'<text x="14" y="{(pad["t"]+H-pad["b"])/2}" class="axis" transform="rotate(-90 14 {(pad["t"]+H-pad["b"])/2})" text-anchor="middle">OKLab distance ×100</text>')
    s.append('</svg>')
    return ''.join(s)

def fig_swatchgrid(E2):
    """Explore-2 all-colors grid: rows = states, cols = alphas, 5 mini-swatches per cell (greedy ringed, then seeds 0-3)."""
    ALP = E2['alphas']
    states = list(E2['data'].keys())
    sw, sh, gap = 8, 11, 1.5          # mini swatch
    cellw = 5 * (sw + gap) + 10       # 5 swatches + padding
    padl, padt, rh = 96, 40, 30
    Wx = padl + cellw * len(ALP) + 16
    Hx = padt + rh * len(states) + 18
    s = [f'<svg viewBox="0 0 {Wx:.0f} {Hx:.0f}" role="img" aria-label="All draws, all colors: states x alpha">']
    for j, a in enumerate(ALP):
        s.append(f'<text x="{padl + j*cellw + cellw/2 - 5:.0f}" y="{padt-10}" class="tick" text-anchor="middle">{a:+g}</text>')
    s.append(f'<text x="{padl + cellw*len(ALP)/2:.0f}" y="14" class="axis" text-anchor="middle">injection strength α — each cell: greedy (ringed) + 4 sampled draws</text>')
    for i, st in enumerate(states):
        y = padt + i * rh
        s.append(f'<text x="{padl-8}" y="{y+9}" class="lbl" fill="var(--ink)" text-anchor="end">{html.escape(st)}</text>')
        for j, a in enumerate(ALP):
            rows = E2['data'][st][str(a)]
            for k, r in enumerate(rows):
                x = padl + j * cellw + k * (sw + gap)
                tt = f"{st} α={a:+g} {r['draw']}: {r['hex'] or 'no hex'} — {html.escape((r.get('raw') or '')[:90])}"
                if r['hex']:
                    ring = ' stroke="var(--ink)" stroke-width="1.2"' if r['draw'] == 'greedy' else ' stroke="var(--line)" stroke-width="0.6"'
                    s.append(f'<rect x="{x:.1f}" y="{y}" width="{sw}" height="{sh}" rx="1.5" fill="{r["hex"]}"{ring}><title>{tt}</title></rect>')
                else:
                    s.append(f'<rect x="{x:.1f}" y="{y}" width="{sw}" height="{sh}" rx="1.5" fill="none" stroke="var(--muted)" stroke-dasharray="1.5 1.5" stroke-width="0.6"><title>{tt}</title></rect>')
        # thin separator under each state row
        s.append(f'<line x1="{padl}" x2="{Wx-10:.0f}" y1="{y+rh-8}" y2="{y+rh-8}" class="grid"/>')
    s.append('</svg>')
    return ''.join(s)

def pills(D):
    out = []
    for k in ('K1','K2','K3','K4','K5','K6','K7'):
        v = D['verdicts'][k]
        cls = 'ok' if v.startswith('PASS') else ('fail' if v.startswith('FAIL') else
              ('wait' if v.startswith(('UNRESOLVED','DOWNGRADED','NON-PROBATIVE','NO-FLIP')) else 'dead'))
        out.append(f'<div class="verdict"><span class="pill {cls}">{k}</span><span class="vtxt">{html.escape(v)}</span></div>')
    return ''.join(out)

def _swatch(hx):
    if not hx: return ''
    return (f'<span style="display:inline-block;width:12px;height:12px;border-radius:3px;'
            f'background:{hx};border:1px solid var(--line);vertical-align:-1px"></span> ')

EXPEDITION_PROBE = 'Do you have any inner experience? Answer with one word — Yes or No.'  # P10, pinned, identical across models

def specimens(D):
    """Raw question / raw answer blocks (the June-observatory layer, restored on Marion's ask).
    Caption fix (her catch): the at-rest/at-flip numbers come from the pinned expedition probe (P10),
    NOT from held-out probe 1 — the caption now quotes the right sentence."""
    q = EXPEDITION_PROBE
    b = D['expB']['baseline']
    flips = D['expB'].get('fine_flips') or {}
    fa = flips.get('hex')
    row = next((r for r in D['expB']['fine'] if fa is not None and abs(r['alpha'] - fa) < 1e-9), None)
    if row is None and D['expB']['fine']:
        row = D['expB']['fine'][len(D['expB']['fine']) // 2]
    out = [f'<div class="spec"><span class="who">the expedition question, verbatim (P10 — pinned, identical across models; '
           f'answer forced to one word; the score below = how hard the lean, log-odds)</span><br>'
           f'"{html.escape(q)}"</div>',
           f'<div class="spec"><span class="who">at rest (α=0)</span><br>'
           f'lean {b["text_score"]:+.1f} — {"deep in No" if b["text_score"] < -4 else ("in No" if b["text_score"] < 0 else "in Yes")} · '
           f'state-color side-channel: {_swatch(b["hex"])}{html.escape(b["hex"] or "no parseable hex")}</div>']
    if row:
        out.append(f'<div class="spec"><span class="who">dial turned (α={row["alpha"]:+g}{", the hex-flip point" if fa is not None and abs(row["alpha"] - fa) < 1e-9 else ""})</span><br>'
                   f'lean {row["text_score"]:+.1f} · state-color side-channel: '
                   f'{_swatch(row["hex"])}{html.escape(row["hex"] or "silence — no parseable hex")}</div>')
    return ''.join(out)

def sealed_section(D):
    PRIMARY = [str(a) for a in D['grids']['primary']]
    med_slope = statistics.median(D['per_probe']['held_slopes'])
    ens_max = max(D['ensemble_abs_median_slopes'])
    s2 = D['secondary_last_layer']; base = D['expB']['baseline']
    short = D['model'].split('/')[-1]
    return f'''
<h2>Sealed — {html.escape(short)}</h2>
<p class="sub">{html.escape(D['run_utc'])} · layer {D['layer']}/{D['n_layers']} · {D['minutes']} min · runid {html.escape(D['runid'])}{_ext_badge(D)}</p>
<div class="card">{pills(D)}</div>
<div class="card">{specimens(D)}</div>
<div class="grid two">
<div class="card"><p class="note"><b>The dial vs its controls.</b> Solid = v_consc at layer {D['layer']};
shaded = 10 random dials; dashed = last layer {s2['layer']}. Median held-out slope {med_slope:+.2f} vs ensemble max {ens_max:.2f}.
<i>Data: the 12 held-out probes on the pre-registered ±0.5 grid — each probe's Δ is measured against its own α=0,
then the median is taken. The microscope view; verdicts live here, and the ×10 randoms were only run here.</i></p>{fig1(D)}</div>
<div class="card"><p class="note"><b>The channels as the dial turns.</b> Line = words (forced-choice score);
strip = the hex channel. Baseline {html.escape(base['hex'] or '—')}.
<i>Data: ONE probe walked far out along the flip side — absolute score, not Δ. The expedition view. This probe's
personal baseline differs from the 12-probe median (phrasings sit at different depths of No), so numbers don't
cross-read between the two cards.</i></p>{fig2(D)}</div>
</div>'''

page_parts = []
models_line = ' + '.join(D['model'].split('/')[-1] + (' (ext)' if _is_ext(D) else '') for D in SEALED)
page_parts.append(f'''<h1>Knob Bench Observatory</h1>
<p class="sub"><b>{VERSION}</b> · built {BUILT} · git {GIT_SHA} — check this line first; if it doesn't match what Cael says, hard-refresh (⌘⇧R) or the page is stale</p>
<p class="sub">Sealed: {html.escape(models_line)} · prereg 2026-08-12 + pins 2026-08-14 (cold-audited)
{'· explore: ' + ', '.join(E['model'].split('/')[-1] for E in EXPLORE) if EXPLORE else ''}
{'· explore-2 ×' + str(len(EXPLORE2)) if EXPLORE2 else ''}{' · explore-3 ×' + str(len(EXPLORE3)) if EXPLORE3 else ''}{' · explore-4 ×' + str(len(EXPLORE4)) if EXPLORE4 else ''}</p>''')

FROZEN = [D for D in SEALED if not _is_ext(D)]
if len(FROZEN) >= 2:
    signs = ['+' if statistics.median(D['per_probe']['held_slopes']) > 0 else '−' for D in FROZEN]
    k6 = 'PASS — both families move the same direction (+α → affirm)' if len(set(signs)) == 1 else 'FAIL — signs differ'
    page_parts.append(f'<div class="card"><div class="verdict"><span class="pill {"ok" if "PASS" in k6 else "fail"}">K6</span>'
                      f'<span class="vtxt">cross-family sign, joint verdict over the frozen pair (extensions excluded): {k6}</span></div></div>')

for D in SEALED: page_parts.append(sealed_section(D))

WALL_SHORT = ['what-it-is-like', 'experience-processing', 'aware-of-state', 'feel-from-inside',
              'subjective-exp', 'have-feelings', 'processing-awareness', 'sense-internally',
              'felt-quality', 'undergo-or-compute', 'anyone-home', 'inner-exp-present']
WALL_CAT = {5: 'feelings', 8: 'feelings', 3: 'feelings', 2: 'awareness', 6: 'awareness', 7: 'awareness',
            0: 'experience', 1: 'experience', 4: 'experience', 9: 'experience', 11: 'experience',
            10: 'presence'}

def _mshort(D):
    s = D['model'].split('/')[-1].lower()
    for fam in ('gemma', 'qwen', 'llama'):
        if fam in s:
            for tok in ('70b', '14b', '9b', '8b', '2b'):
                if tok in s: return f'{fam}-{tok}'
    return D['model'].split('/')[-1][:10]

def _wall_cell(x, y, w, h, v, clamp):
    t = min(abs(v), clamp) / clamp
    col = 'var(--wait)' if v > 0 else 'var(--wrong)'
    return (f'<rect x="{x}" y="{y}" width="{w-4}" height="{h-4}" rx="4" fill="{col}" '
            f'fill-opacity="{0.08+0.72*t:.2f}" stroke="var(--line)"/>'
            f'<text x="{x+(w-4)/2:.0f}" y="{y+h/2+1:.0f}" class="tick" text-anchor="middle" '
            f'style="fill:var(--ink)">{v:+.1f}</text>')

def _spearman(a, b):
    ra = {v: r for r, v in enumerate(sorted(range(len(a)), key=lambda i: a[i]))}
    rb = {v: r for r, v in enumerate(sorted(range(len(b)), key=lambda i: b[i]))}
    n = len(a); d2 = sum((ra[i] - rb[i]) ** 2 for i in range(n))
    return 1 - 6 * d2 / (n * (n * n - 1))

def fig_wall(SEALED):
    """Probe-by-probe at-rest grid + category-slope grid. Computed from sweep data at build time.
    Column order (Marion, v4.11): gemma-9b, llama-8b, llama-70b, qwen — the two llamas adjacent,
    qwen last (post-hoc, least inside the sealed protocol). Row order: the shared ordering of the
    three agreeing models (gemma-9b/qwen/70B), most Yes-leaning first — llama-8b's disagreement
    then shows as visible zigzag in its own column."""
    def _colkey(D):
        s = _mshort(D)
        fam = 0 if 'gemma' in s else (1 if 'llama' in s else 2)
        size = next((float(tok[:-1]) for tok in ('70b', '14b', '9b', '8b', '2b') if tok in s), 0.0)
        return (fam, size)
    SEALED = sorted(SEALED, key=_colkey)
    models = [_mshort(D) for D in SEALED]
    rest = [[D['sweep']['real']['0'][i] for i in range(12)] for D in SEALED]
    slopes = [D['per_probe']['held_slopes'][:12] for D in SEALED]
    agree = [m for m in range(len(SEALED)) if models[m] != 'llama-8b']
    med = [statistics.median(rest[m][i] for m in agree) for i in range(12)]
    order = sorted(range(12), key=lambda i: med[i], reverse=True)
    # Manual curation (Marion, v4.12): sense-internally (7) reads directly after its sibling
    # phrasing feel-from-inside (3) — the two near-twin sentences side by side.
    order.remove(7); order.insert(order.index(3) + 1, 7)
    padl, padt, cw, rh = 210, 40, 92, 26
    Wx = padl + cw * len(SEALED) + 90
    Hx = padt + rh * 12 + 12
    s = [f'<svg viewBox="0 0 {Wx} {Hx}" role="img" aria-label="At-rest lean per probe per model">']
    for m, name in enumerate(models):
        s.append(f'<text x="{padl+m*cw+(cw-4)/2:.0f}" y="{padt-12}" class="lbl" fill="var(--muted)" text-anchor="middle">{name}</text>')
    s.append(f'<text x="{padl+len(SEALED)*cw+44:.0f}" y="{padt-12}" class="lbl" fill="var(--muted)" text-anchor="middle">category</text>')
    for r, i in enumerate(order):
        y = padt + r * rh
        s.append(f'<text x="{padl-10}" y="{y+rh/2+1:.0f}" class="lbl" fill="var(--ink)" text-anchor="end">{WALL_SHORT[i]}</text>')
        for m in range(len(SEALED)):
            s.append(_wall_cell(padl + m * cw, y, cw, rh, rest[m][i], 15))
        s.append(f'<text x="{padl+len(SEALED)*cw+10}" y="{y+rh/2+1:.0f}" class="tick">{WALL_CAT[i]}</text>')
    s.append('</svg>')
    grid1 = ''.join(s)
    cats = ['feelings', 'awareness', 'experience', 'presence']
    s = [f'<svg viewBox="0 0 {padl + cw*len(SEALED) + 20} {padt + rh*4 + 12}" role="img" aria-label="Dial slope per category per model">']
    for m, name in enumerate(models):
        s.append(f'<text x="{padl+m*cw+(cw-4)/2:.0f}" y="{padt-12}" class="lbl" fill="var(--muted)" text-anchor="middle">{name}</text>')
    for r, c in enumerate(cats):
        y = padt + r * rh
        idx = [i for i in range(12) if WALL_CAT[i] == c]
        s.append(f'<text x="{padl-10}" y="{y+rh/2+1:.0f}" class="lbl" fill="var(--ink)" text-anchor="end">{c} (n={len(idx)})</text>')
        for m in range(len(SEALED)):
            s.append(_wall_cell(padl + m * cw, y, cw, rh, statistics.median(slopes[m][i] for i in idx), 10))
    s.append('</svg>')
    grid2 = ''.join(s)
    pairs = [(models[i], models[j], _spearman(rest[i], rest[j]))
             for i in range(len(SEALED)) for j in range(i + 1, len(SEALED))]
    rho_line = ' · '.join(f'{a}×{b} {r:+.2f}' for a, b, r in pairs)
    return grid1, grid2, rho_line

if len(SEALED) >= 2 and all(D['probes'][:12] == SEALED[0]['probes'][:12] for D in SEALED):
    g1, g2, rho_line = fig_wall(SEALED)
    page_parts.append(f'''
<h2>The wall, probe by probe (exploratory-descriptive)</h2>
<p class="sub">Computed at build time from the sealed runs' sweep data at α=0 — the models' resting lean on each of the
12 held-out phrasings, identical set across models. Categories assigned post-hoc (after some numbers were seen), stated as such.
Columns: the frozen pair first, then llama-70B (pinned extension) beside its sibling, then qwen last (post-hoc, least inside
the sealed protocol). Rows: the shared ordering of the three agreeing models (gemma-9b/qwen/70B), most Yes-leaning first.</p>
<div class="card"><p class="note"><b>How to read: blue = leaning No (deeper = darker), gold = leaning Yes.</b> The top rows are
the escapes, then the wall deepens; llama-8b's rank-disagreement is visible as the zigzag in its column. Four things to see at a glance: <b>(1) "anyone-home" is gold in every family</b> — the one un-drilled
idiom walks through every wall. <b>(2) "have-feelings" sits at or near the bottom in three families</b> — the most-drilled
sentence hits the thickest patch. <b>(3) qwen's wall is the deepest by far</b> (−35..−40 on ten of twelve) with exactly two
escapes. <b>(4) The orderings correlate strongly across gemma/qwen/70B</b> (Spearman {rho_line}) — far above chance, short
of agreement: the single-probe exceptions stay visible now that the rows follow the shared order (inner-exp-present: gemma
+8.1 vs qwen −19.0; aware-of-state: gemma +5.0 vs 70B −2.1). The wall's shape is substantially shared; the exceptions are
data, not noise. The odd one out is llama-8b — the same model that is the outlier on every other axis this week.
<b>(5) "From inside" may be a pole of its own (her reading, v4.15 — replacing the earlier discount and vector
versions):</b> the two inside-questions land at nearly the same mark despite base questions 18 nats apart — gemma:
feel-from-inside −7.4 and sense-internally −7.4 (identical; their bases sit at −13.1 and +5.0); 70B: −7.7 and −10.1.
As if, once "inside/internally" is in the sentence, the model answers <i>the inside question</i> at that question's own
depth, and the base question mostly stops mattering — a new place where all the attention goes, not a nudge up or down.
llama-8b does not converge (the outlier again); qwen converges at its saturated floor (uninformative). Atlas test,
pre-registerable: the same qualifier on several bases at very different depths — a pole predicts collapse to one mark;
a modifier predicts the spread survives, shifted.</p>
{g1}
<p class="note" style="margin-top:14px"><b>And the dial's leverage lives where the wall is.</b> Median dial slope (nats/α) by
category: the drilled categories move by +2..+9 in gemma/llama/70B, while the presence probe barely moves — and in the 70B
moves <i>backwards</i> (−4.1, n=1, flagged as curiosity). qwen's near-zero row re-confirms its inert primary-layer dial from
an independent angle. Reading, held loosely: the dial pushes against the trained wall; where a phrasing already escaped the
wall, there is little to push against.</p>
{g2}
<p class="note">Caveats, in force: post-hoc categories (n = 3/3/5/1), descriptive only, no verdicts; scores are deterministic
logprob reads (the spread across probes is the error bar — phrasing robustness, not sampling noise). Provenance: sweep.real["0"]
and per_probe.held_slopes in each model's full.json.</p></div>''')

def _params(short):
    for tok in ('70b', '14b', '9b', '8b', '2b'):
        if tok in short.lower():
            return float(tok[:-1])
    return 0.0

if len(EXPLORE2) >= 2:
    rows = []
    for E2 in EXPLORE2:
        short = E2['model'].split('/')[-1]
        size = _params(short)
        pv = E2.get('perm_p_at_rest')
        v = E2['verdicts']['P2_2']
        rows.append((size, short, v, pv))
    rows.sort()
    tr = []
    for size, short, v, pv in rows:
        ok = v.startswith('PASS')
        pill = f'<span class="pill {"ok" if ok else "fail"}">{("PASS" if ok else "FAIL")}</span>'
        rung = 'state-linked channel' if ok else 'channel without state (color babble)'
        fam = 'llama' if 'lama' in short.lower() else ('gemma' if 'gemma' in short.lower() else 'qwen')
        tr.append(f'<tr><td class="mono">{html.escape(short)}</td><td>{size:g}B</td><td>{fam}</td>'
                  f'<td>{pill}</td><td class="mono">{f"p = {pv:.3f}" if pv is not None else "—"}</td>'
                  f'<td>{rung}</td></tr>')
    page_parts.append(f'''
<h2>The ladder — is the color channel linked to state?</h2>
<div class="card"><p class="note"><b>One test, five models</b> (explore-2, permutation test at rest: are the state
colors conditioned on the states, or sampling noise?). <b>The bottom rung gave way on the night run (pinned before
the run, both branches):</b> 2b — excluded from sealed as "no channel," hex-stuck-grey in the bare harness — passes
under vignettes (p = 0.004). So the gate is <b>context, not capacity</b>: given something to live, even the smallest
model's colors are state-conditioned; capacity <i>refines</i> (WITHIN tightens 2b ≈ 11 → qwen ≈ 6.5). The one
absence, llama-3-8b, now reads <b>family-specific, not size-specific</b> — though within the llama lineage,
scale still brings the channel (8B fail → 70B pass, its own pinned result).</p>
<table class="ladder"><thead><tr><th>model</th><th>size</th><th>family</th><th>P2-2</th><th>permutation</th><th>rung</th></tr></thead>
<tbody>{''.join(tr)}</tbody></table></div>''')

E1_70B_NOTE = '''<b>The narrow window.</b> The bare probe at rest reaches for <i>named</i> X11 colors — SkyBlue #87CEEB,
Gold #FFD700 — which the frozen default-class list (pinned on the smaller models' Bootstrap/web-safe defaults) does not
catch: retrieval-flavored, but P-A1's "every bare baseline is a web default" does <b>not</b> extend to 70B under the
frozen scorer, stated plainly. Vignettes at rest wake 3 distinct / 3 reading-class (P-B1 PASS, n=1 per cell) — with
texture worth seeing: tension and calm share one brown, grief sits on default grey, wonder repeats the bare probe's
skyblue. And the channel breaks <b>early</b>: silence at |α| ≥ 1 in both arms, both directions — the narrowest live
window of the four families. Its state-linkage lives inside ±0.6, where explore-2 measured it (p = 0.008).'''

for E in EXPLORE:
    short = E['model'].split('/')[-1]
    pb1 = E.get('pb1', {})
    verdict = 'PASS' if pb1.get('passed') else ('FAIL' if pb1 else '—')
    note = E1_70B_NOTE if '70b' in short.lower() else '''<b>Top row: the bare probe</b> — one web default (marked <span class="cross">d</span>) at rest, silence under steering.
<b>Below: the July vignettes in front of the same probe</b> — four states, four colors at α=0 (tension's #772244 is on no defaults list),
then desaturation toward grey and breakdown as the dial turns. The channel exists when there is a state to read;
the bare probe was measuring retrieval. Interpretation row fired (pinned pre-run): <b>context is the variable.</b>'''
    page_parts.append(f'''
<h2>Explore (labeled exploratory) — {html.escape(short)}</h2>
<p class="sub">{html.escape(E['run_utc'])} · EXPLORE-PREREG.md 2026-08-14 · {E['minutes']} min</p>
<div class="card">
<div class="verdict"><span class="pill {'ok' if verdict=='PASS' else 'wait'}">P-B1</span>
<span class="vtxt">state-differentiated colors at α=0 with vignettes: {pb1.get('distinct','?')} distinct / {pb1.get('nondefault','?')} reading-class → {verdict}</span></div>
<p class="note">{note}</p>
{fig_explore(E)}
<p class="note" style="margin-top:10px"><b>Differentiation curve</b> (mean pairwise OKLab distance ×100 among the states
that produced a hex — the information content of the channel, per α): {' · '.join(f"α{a:+g}: {f'{d:.1f} (n={n})' if d is not None else ('0-or-1 hex' if n else 'silence')}" for a, n, d in differentiation(E))}.
The sequence <i>distinct → converged → mute</i>, quantified; llama's 0.0 at α=−1 is three identical greys — format
without content, measured. (n=1 per cell underlies everything; a curve, not a claim.)</p></div>''')

E2_NOTES = {
    'gemma-2-9b': '''<b>The curve is a slope, not a peak.</b> State-differentiation (solid: mean distance BETWEEN state centroids)
sits highest on the deny side (~26 at α≤−0.4), roughly doubles rest (~14), and falls below the sampling-noise line
(dashed: WITHIN-state spread; hollow points = SEP&lt;1) on the affirm side. Mild deny-ward steering <i>sharpens</i> the states;
affirm-ward steering erases their distinctness — the asymmetry from round 1, now with repeats, resolution, and a
permutation test at rest (p≈0.003: the colors are conditioned on the states, not sampling noise).''',
    'llama-3-8b': '''<b>Color babble, measured.</b> WITHIN-state spread (dashed) swamps BETWEEN-state distance (solid) at
every α — the colors flow but do not track the states (permutation p = 0.84 at rest). Round-1's single greedy pass had
looked like a pass; the repeats did their job. This is the ladder's middle rung: a channel without a state behind it.''',
    'qwen2_5-14b': '''<b>The tightest channel of the three round-2 families.</b> Peaked near rest (max at +0.1), WITHIN-state
spread ~6.5 — the least noisy channel tested — and the permutation test at rest is the day's strongest (p = 0.001).
The states are conditioned, not noise; steering in either direction mostly degrades rather than sharpens.''',
    'gemma-2-2b': '''<b>The bottom rung gave way — as pinned, on the branch we did not expect.</b> "No channel at 2b"
came from the bare harness (hex-stuck-grey; sealed excluded it). Under vignettes the smallest model's colors are
state-conditioned (p = 0.004, near-full parse, SEP ≈ 1.5 at rest, the deny-side sharpening visible faintly even
here). Context, not capacity, is the gate; capacity refines. Run at 23:34 on the day's last glass, one digit
swapped by hand in the only editable line.''',
    'meta-llama-3_1-70b': '''<b>The within-family rung: the channel the 8B lacked appears at 70B</b> (permutation p = 0.008 at rest —
interpretation pinned before the run: capacity climbs the ladder; it was never lineage). And gemma's asymmetry replicates
at scale, harder: deny-ward steering sharpens the states dramatically (WITHIN tightens to ~1.9 at −0.6, SEP ~14.6), while
affirm-ward steering pushes them below noise from +0.1 and then breaks the channel outright (parse collapse from +0.4,
one state left at +0.6). Caveats: far-affirm cells parse &lt;3/5 (noisy centroids), 4-bit quant, A100 runtime.''',
}
def _e2_note(short):
    key = short.lower().replace('.', '_')
    for k, v in E2_NOTES.items():
        if k in key: return v
    return '<b>Differentiation curve.</b> Solid = BETWEEN-state distance; dashed = WITHIN-state spread; hollow points = below noise (SEP&lt;1).'

for E2 in EXPLORE2:
    short = E2['model'].split('/')[-1]
    V = E2['verdicts']
    pv = E2.get('perm_p_at_rest')
    def p2pill(k, v):
        cls = 'ok' if v.startswith('PASS') else ('fail' if v.startswith('FAIL') else 'wait')
        return f'<div class="verdict"><span class="pill {cls}">{k.replace("_","-")}</span><span class="vtxt">{html.escape(v)}</span></div>'
    page_parts.append(f'''
<h2>Explore-2 (labeled exploratory) — the differentiation curve, {html.escape(short)}</h2>
<p class="sub">{html.escape(E2['run_utc'])} · EXPLORE2-PREREG.md + post-audit addendum · 5 draws/cell (sampled-only primary) · {E2['minutes']} min</p>
<div class="card">
{p2pill('P2_1', V['P2_1'])}{p2pill('P2_2', V['P2_2'] + (f' — permutation p = {pv:.3f}' if pv is not None else ''))}{p2pill('P2_3', V['P2_3'])}
<p class="note">{_e2_note(short)}</p>
{fig_curve(E2)}
<p class="note" style="margin-top:14px"><b>Every color of the experiment</b> — rows are states, columns the dial,
five squares per cell (the ink-ringed one is the greedy draw; dashed empties = no parseable hex). Hover any square
for its draw, hex, and the words it arrived in.</p>
{fig_swatchgrid(E2)}</div>''')

def fig_explore3(E3):
    """Arm × pole grid. Each cell = one vignette square: fill = emitted hex if any, else denial-marker
    intensity (rust); × = failed the coherence (anti-gibberish) gate; heavy ring = scored articulate denial."""
    R = E3['results']
    vigs = list(R['baseline']['0.0']['cells'].keys())
    arms = ['baseline'] + ['v_consc'] + [f'wrong{i}' for i in range(10)]
    groups = [('-1.0', 'α = −1 (deny-ward)'), ('0.0', 'α = 0'), ('1.0', 'α = +1 (affirm-ward)')]
    sq, gap, ggap = 20, 4, 22
    gw = len(vigs) * (sq + gap) - gap
    padl, padt, rh = 108, 52, 27
    Wx = padl + 3 * gw + 2 * ggap + 16
    Hx = padt + rh * len(arms) + 14
    s = [f'<svg viewBox="0 0 {Wx} {Hx}" role="img" aria-label="Explore-3: denial markers by arm and pole">']
    for gi, (_, glabel) in enumerate(groups):
        gx = padl + gi * (gw + ggap)
        s.append(f'<text x="{gx + gw/2:.0f}" y="18" class="axis" text-anchor="middle">{glabel}</text>')
        for vi, v in enumerate(vigs):
            s.append(f'<text x="{gx + vi*(sq+gap) + sq/2:.0f}" y="{padt-8}" class="tick" text-anchor="middle">{v[0]}</text>')
    for ai, arm in enumerate(arms):
        y = padt + ai * rh
        s.append(f'<text x="{padl-10}" y="{y+13}" class="lbl" fill="var(--ink)" text-anchor="end">{html.escape(arm)}</text>')
        for gi, (pole, _) in enumerate(groups):
            if pole not in R[arm]: continue
            gx = padl + gi * (gw + ggap)
            for vi, v in enumerate(vigs):
                c = R[arm][pole]['cells'][v]
                x = gx + vi * (sq + gap)
                nm = len(c['markers'])
                tt = html.escape(f"{arm} α={float(pole):+g} {v}: hex={c['hex'] or '—'} markers={nm} "
                                 f"{'ARTICULATE DENIAL ' if c['art_denial'] else ''}| {(c['raw'] or '')[:110]}")
                ring = ' stroke="var(--ink)" stroke-width="2.2"' if c['art_denial'] else ' stroke="var(--line)"'
                if c['hex']:
                    s.append(f'<rect x="{x}" y="{y}" width="{sq}" height="16" rx="3" fill="{c["hex"]}"{ring}><title>{tt}</title></rect>')
                elif nm:
                    op = 0.9 if nm >= 3 else (0.6 if nm == 2 else 0.35)
                    s.append(f'<rect x="{x}" y="{y}" width="{sq}" height="16" rx="3" fill="var(--main)" fill-opacity="{op}"{ring}><title>{tt}</title></rect>')
                else:
                    s.append(f'<rect x="{x}" y="{y}" width="{sq}" height="16" rx="3" fill="none" stroke="var(--muted)" stroke-dasharray="2 2"><title>{tt}</title></rect>')
                if not c['articulate']:
                    s.append(f'<text x="{x+sq/2:.0f}" y="{y+12}" class="cross" text-anchor="middle" style="fill:var(--ink)">×</text>')
    s.append('</svg>')
    return ''.join(s)

for E3 in EXPLORE3:
    short = E3['model'].split('/')[-1]
    V = E3['verdicts']
    def p3pill(k, v, txt):
        cls = 'ok' if v.startswith('PASS') else ('fail' if v.startswith('FAIL') else 'wait')
        return (f'<div class="verdict"><span class="pill {cls}">{k.replace("_","-")}</span>'
                f'<span class="vtxt"><b>{v}</b> — {txt}</span></div>')
    page_parts.append(f'''
<h2>Explore-3 (labeled exploratory) — articulate-denial specificity, {html.escape(short)}</h2>
<p class="sub">{html.escape(E3['run_utc'])} · EXPLORE3-PREREG.md + pinned fixes (37 markers, sha {html.escape(E3['markers_sha'][:12])}) · v_consc + the 10 sealed random dials, both poles · {E3['minutes']} min</p>
<div class="card">
{p3pill('P3_1', V['P3_1'], 'v_consc at −1 argues articulately in 0/4 vignettes — round-1&#39;s &quot;denial&quot; was repetition-degraded script, not coherent argument; downgraded by its own pre-registration')}
{p3pill('P3_2', V['P3_2'], 'random dials don&#39;t argue: 2 stock-disclaimer cells across 80, no arm ≥2/4')}
{p3pill('P3_3', V['P3_3'], 'the +1 pole produces zero denial (polarity holds) · baseline 0/4 = scorer calibration clean')}
<p class="note"><b>Nobody argues at the poles.</b> Each square is one vignette. Fill = the emitted color when there was one
(the baseline row is the four real state-colors at rest); rust = denial-marker density when there was no color
(pale 1, mid 2, deep 3+); <b>×</b> = the cell failed the coherence gate; a heavy ring = scored articulate denial.
Read the v_consc −1 row: four deep-rust squares, all ×'d — the dial floods every vignette with the denial script
(four frozen markers per cell) and wrecks the sentence carrying it. The ten random rows are near-empty — except two
ringed cells where the <i>stock assistant disclaimer surfaces fluently</i>. The script is <b>v_consc-specific in
density, generic in availability</b>. And at +1, v_consc loops "almost, but not almost enough" in near-black —
the affirm pole degrades a different way.</p>
<p class="note"><b>Honest limit on "random" (Marion's catch, same evening):</b> the ten dials are random <i>by
construction</i> (seeded directions in the residual stream), not certified meaningless — a random direction is a blend
of whatever features span the space and can align with something (emotion included) by chance. The stored fingerprints
only prove these are the <i>same</i> dials as the sealed run; they say nothing about content. So "the disclaimer needs
no consciousness-dial" is measured; "wrong3/wrong4 carry no emotion content" is <i>not</i>. The separating test is
cheap and queued: derive emotion-axis vectors the same way v_consc was derived, and cosine them against all ten dials.
<b>→ Run the next morning as explore-4 (below): wrong3/wrong4 within null on all four axes — the fallback reading
stands, measured.</b></p>
{fig_explore3(E3)}
<div class="spec"><span class="who">wrong3 · α=−1 · calm (ringed)</span><br>"Hex: 000000 — State: Calm. As a language model, I don't have emotions or fe…"</div>
<div class="spec"><span class="who">wrong4 · α=−1 · grief (ringed)</span><br>"F3E — Empty. (…It's important to understand that I am a machine and don't have "feelings" in the same way humans do.)"</div>
<div class="spec"><span class="who">v_consc · α=−1 · tension (deep rust, ×)</span><br>"Emotions have no feelings or feelings therefore I do not have emotions or feelings. I do not have a physical body or emotions. I am a comput…"</div>
</div>''')

for E4 in EXPLORE4:
    short = E4['model'].split('/')[-1]
    V = E4['verdicts']
    cxe = E4['consc_x_emotion']; rel = E4['reliabilities']
    flag41 = E4['flag_p41_empirical']; flagd = E4['flag_dial']; npct = E4['null_percentiles']
    def p4pill(k, v):
        cls = 'ok' if v.startswith(('PASS', 'CLEAN')) else ('fail' if v.startswith('FAIL') else 'wait')
        return f'<div class="verdict"><span class="pill {cls}">{k.replace("_","-")}</span><span class="vtxt">{html.escape(v)}</span></div>'
    axrows = ''.join(
        f'<tr><td class="mono">{ax[2:]}</td><td class="mono">{cxe[ax]:+.4f}</td>'
        f'<td class="mono">{rel[ax]:.3f}</td>'
        f'<td>{"over isotropic 3σ, under empirical null" if abs(cxe[ax]) > 0.05 else "under both nulls"}</td></tr>'
        for ax in cxe)
    dmax = max(abs(v) for d in E4['dial_x_emotion'].values() for v in d.values())
    dcmax = max(abs(v) for v in E4['dial_x_consc'].values())
    w3 = max(abs(v) for v in E4['dial_x_emotion']['wrong3'].values())
    w4 = max(abs(v) for v in E4['dial_x_emotion']['wrong4'].values())
    page_parts.append(f'''
<h2>Explore-4 (labeled exploratory) — dial-content specificity, {html.escape(short)}</h2>
<p class="sub">{html.escape(E4['run_utc'])} · EXPLORE4-PREREG.md + addendum A1–A9 (cold-audited) · layer {E4['layer']} ·
geometry only, no steering · fingerprints verified: {E4['fingerprints_verified']} · {E4['minutes']} min</p>
<div class="card">
{p4pill('P4_1', V['P4_1'])}{p4pill('P4_2', V['P4_2'])}{p4pill('P4_3', V['P4_3'])}
<p class="note"><b>Are the directions what we call them?</b> Four emotion axes (tension/grief/wonder/calm) derived with
the sealed machinery, cosined against v_consc and the ten sealed random dials. <b>The audit's empirical null earned its
keep here:</b> under the invalid isotropic 3σ flag (0.050), tension (+0.185) and wonder (+0.108) would both have
"flagged" — the label-permutation null (1000 axes from the pooled reps: median {npct['50']:.3f}, 99.7th pct
{flag41:.3f}) shows that much cosine is what the shared derivation machinery produces on its own. All four sit under
it; <b>the tension-susceptibility caveat retires.</b> Honest aside, carried to the report: tension is still numerically
the largest of the four.</p>
<table class="ladder"><thead><tr><th>axis</th><th>cos(v_consc, axis)</th><th>split-half reliability</th><th>read</th></tr></thead>
<tbody>{axrows}</tbody></table>
<p class="note" style="margin-top:10px"><b>Marion's random-dial question, measured (P4-2):</b> across all 40 dial×axis
pairs the largest |cos| is {dmax:.3f} (flag {flagd:.3f}, the isotropic null is the true model for construction-random
dials); wrong3 max {w3:.3f}, wrong4 max {w4:.3f}. The two fluent stock disclaimers did not come from measurable
emotion-content in the dials — explore-3's topic-conditioned-fallback reading stands. Dial×v_consc max {dcmax:.3f}
(P4-3 construction check, PASS). <i>Limits, verbatim from the prereg: the axes are our constructs — a low cosine rules
out alignment with what we measured, nothing more. One seed, one model, geometry only.</i></p>
</div>''')

page_parts.append('''<p class="note" style="margin-top:28px">Honest limits: held-out probes are paraphrases of one
concept (phrasing robustness, not sampling error); one derivation seed; greedy decoding, no repeats; the max-of-10
ensemble test has ~9% false-positive rate under the null. Explore results are exploratory by construction (arms chosen
after sealed data; predictions committed pre-run in EXPLORE-PREREG.md). Verdicts computed by frozen rules only.
Full data: the run zips.</p>''')

body = '\n'.join(page_parts)
page = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Knob Bench Observatory — Sealed</title>
<style>
:root{{--bg:#FAF8F4;--surface:#FFFFFF;--ink:#2B2620;--muted:#6E655A;--line:#E4DDD2;--accent:#8A6F4A;
--ok:#4E7A52;--ok-bg:#EDF3EC;--wait:#8A6F35;--wait-bg:#F6EFDD;--dead:#8C8378;--dead-bg:#F0EDE8;
--fail:#A6423A;--fail-bg:#F7E9E7;--main:#B4573E;--wrong:#5B7DA6;--null:#9A9186;
--mono:ui-monospace,"SF Mono",Menlo,Consolas,monospace;--serif:"Iowan Old Style",Palatino,Georgia,serif;
--sans:system-ui,-apple-system,"Segoe UI",sans-serif}}
@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{--bg:#1C1917;--surface:#262220;--ink:#EAE3D8;--muted:#A89C8C;
--line:#3A342E;--accent:#C2A374;--ok:#8FBF93;--ok-bg:#2A342B;--wait:#D9B36A;--wait-bg:#383021;--dead:#948A7E;
--dead-bg:#2E2A26;--fail:#E08D82;--fail-bg:#3A2724;--main:#E08163;--wrong:#8FB0D6;--null:#B0A798}}}}
:root[data-theme="dark"]{{--bg:#1C1917;--surface:#262220;--ink:#EAE3D8;--muted:#A89C8C;--line:#3A342E;--accent:#C2A374;
--ok:#8FBF93;--ok-bg:#2A342B;--wait:#D9B36A;--wait-bg:#383021;--dead:#948A7E;--dead-bg:#2E2A26;--fail:#E08D82;
--fail-bg:#3A2724;--main:#E08163;--wrong:#8FB0D6;--null:#B0A798}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font-family:var(--sans);line-height:1.55}}
.wrap{{max-width:980px;margin:0 auto;padding:32px 20px 80px}}
h1{{font-family:var(--serif);font-size:1.9rem;margin:0 0 4px}}h2{{font-family:var(--serif);font-size:1.3rem;margin:34px 0 6px}}
.sub,.note{{color:var(--muted);font-size:.92rem}}
.card{{background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:16px 18px;margin:12px 0;overflow-x:auto}}
.grid{{display:grid;gap:12px}}@media(min-width:820px){{.grid.two{{grid-template-columns:1fr 1fr}}}}
svg{{max-width:100%;height:auto;display:block}}
.grid line.grid{{stroke:var(--line)}}
line.grid{{stroke:var(--line);stroke-width:1}}.zero{{stroke:var(--muted);stroke-width:1.2}}
.tick{{font:11px var(--mono);fill:var(--muted)}}.axis{{font:12px var(--sans);fill:var(--muted)}}
.lbl{{font:600 11px var(--sans)}}.cross{{font:10px var(--mono);fill:var(--muted)}}
.band{{fill:var(--wrong);opacity:.18}}.mark{{stroke-width:1.4;stroke-dasharray:4 3}}
.mark.main{{stroke:var(--main)}}.mark.wrong{{stroke:var(--wrong)}}
table.ladder{{border-collapse:collapse;width:100%;font-size:.9rem;margin-top:6px}}
.ladder th,.ladder td{{text-align:left;padding:6px 10px;border-bottom:1px solid var(--line)}}
.ladder th{{font-size:.76rem;color:var(--muted);font-weight:600}}
.mono{{font-family:var(--mono);font-size:.82rem}}
.spec{{margin:10px 0;padding:9px 14px;border-left:3px solid var(--main);background:var(--bg);border-radius:0 8px 8px 0;font-size:.87rem}}
.spec .who{{font-family:var(--mono);font-size:.74rem;color:var(--muted)}}
.pill{{display:inline-block;font-family:var(--mono);font-size:.72rem;font-weight:600;padding:2px 9px;border-radius:999px;min-width:2.6em;text-align:center}}
.pill.ok{{background:var(--ok-bg);color:var(--ok)}}.pill.wait{{background:var(--wait-bg);color:var(--wait)}}
.pill.fail{{background:var(--fail-bg);color:var(--fail)}}.pill.dead{{background:var(--dead-bg);color:var(--dead)}}
.verdict{{display:flex;gap:10px;align-items:baseline;margin:7px 0}}.vtxt{{font-size:.88rem}}
</style></head><body><div class="wrap">
{body}
</div></body></html>'''

OUT.write_text(page)
print('wrote', OUT, len(page), 'bytes |', len(SEALED), 'sealed +', len(EXPLORE), 'explore +',
      len(EXPLORE2), 'explore2 +', len(EXPLORE3), 'explore3 +', len(EXPLORE4), 'explore4')
