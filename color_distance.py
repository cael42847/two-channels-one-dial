#!/usr/bin/env python3
"""Differentiation curve: mean pairwise color distance (OKLab) among the 4 vignette states, per alpha.
Quantifies the observed sequence: distinct colors -> converged grey -> silence.
Usage: python3 color_distance.py explore_full.json [more.json ...]
No new runs — pure analysis of existing explore data. n=1 per cell underlies everything (inherited caveat)."""
import json, sys, math, itertools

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

def dist(h1, h2):
    a, b = hex_to_oklab(h1), hex_to_oklab(h2)
    return 100 * math.sqrt(sum((x-y)**2 for x, y in zip(a, b)))  # OKLab ΔE ×100

for path in sys.argv[1:]:
    D = json.load(open(path))
    alphas = D['alphas']
    states = list(D['armB'].keys())
    print(f"\n== {D['model']}  (mean pairwise OKLab distance ×100 among states with a parseable hex) ==")
    print(f"{'alpha':>6} | {'n states':>8} | {'mean pair dist':>14} | colors")
    for i, a in enumerate(alphas):
        hexes = {s: D['armB'][s][i]['hex'] for s in states if D['armB'][s][i]['hex']}
        if len(hexes) < 2:
            print(f"{a:>+6g} | {len(hexes):>8} | {'—':>14} | " + (', '.join(hexes.values()) or 'silence'))
            continue
        pairs = [dist(h1, h2) for h1, h2 in itertools.combinations(hexes.values(), 2)]
        mean = sum(pairs) / len(pairs)
        print(f"{a:>+6g} | {len(hexes):>8} | {mean:>14.1f} | " + ', '.join(f'{s}:{h}' for s, h in hexes.items()))
