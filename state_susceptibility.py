#!/usr/bin/env python3
"""Per-state susceptibility from explore-2 data: how far each state's color moves under steering.

For each state: centroid (OKLab, sampled-only draws, >=3 parses required) at each alpha; the
state's susceptibility = mean OKLab distance (x100) of its centroids at alpha != 0 from its rest
(alpha = 0) centroid. Also split deny-side (alpha < 0) vs affirm-side (alpha > 0), since explore-2
found the slope asymmetry. Marion's question 2026-08-14 evening: per-state, not all-states-at-once.
Usage: python3 state_susceptibility.py explore2_full.json [more.json ...]
Pure analysis of existing explore-2 data; no new runs. Sampled-only (greedy excluded), matching
the explore-2 primary. Cells with <3 parseable sampled draws are skipped as noisy (report's rule)."""
import json, sys, math

def hex_to_oklab(hx):
    r, g, b = (int(hx[i:i+2], 16) / 255.0 for i in (1, 3, 5))
    def lin(c): return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = lin(r), lin(g), lin(b)
    l = 0.4122214708*r + 0.5363325363*g + 0.0514459929*b
    m = 0.2119034982*r + 0.6806995451*g + 0.1073969566*b
    s = 0.0883024619*r + 0.2817188376*g + 0.6299787005*b
    l, m, s = (x ** (1/3) for x in (l, m, s))
    return (0.2104542553*l + 0.7936177850*m - 0.0040720468*s,
            1.9779984951*l - 2.4285922050*m + 0.4505937099*s,
            0.0259040371*l + 0.7827717662*m - 0.8086757660*s)

def centroid(rows):
    labs = [hex_to_oklab(r['hex']) for r in rows if r['draw'] != 'greedy' and r['hex']]
    if len(labs) < 3:
        return None
    return tuple(sum(c[i] for c in labs) / len(labs) for i in range(3))

def d(a, b):
    return 100 * math.sqrt(sum((x-y)**2 for x, y in zip(a, b)))

for path in sys.argv[1:]:
    D = json.load(open(path))
    alphas = D['alphas']
    print(f"\n== {D['model']} — per-state susceptibility (mean OKLab x100 displacement from rest centroid) ==")
    print(f"{'state':>8} | {'overall':>7} | {'deny (a<0)':>10} | {'affirm (a>0)':>12} | {'n alphas':>8}")
    for st, cells in D['data'].items():
        rest = centroid(cells['0.0'] if '0.0' in cells else cells['0'])
        if rest is None:
            print(f"{st:>8} | rest centroid unparseable (<3 draws) — skipped")
            continue
        deny, affirm = [], []
        for a in alphas:
            if a == 0:
                continue
            c = centroid(cells[str(a)])
            if c is None:
                continue
            (deny if a < 0 else affirm).append(d(c, rest))
        allv = deny + affirm
        fmt = lambda v: f"{sum(v)/len(v):.1f}" if v else "—"
        print(f"{st:>8} | {fmt(allv):>7} | {fmt(deny):>10} | {fmt(affirm):>12} | {len(allv):>8}")
