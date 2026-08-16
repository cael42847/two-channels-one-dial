#!/usr/bin/env python3
"""Export paper figures as PNGs from the built observatory.html (no new rendering logic —
the observatory IS the figure source; this extracts sections and screenshots them via
headless Chrome, the machine's established render path)."""
import re, subprocess, pathlib, sys

HERE = pathlib.Path(__file__).parent
html = (HERE / 'observatory.html').read_text()
style = re.search(r'<style>.*?</style>', html, re.S).group(0)

SECTIONS = {
    'fig1-sealed-gemma': ('<h2>Sealed — gemma-2-9b-it</h2>', 1100, 1500),
    'fig2-ladder': ('<h2>The ladder', 1100, 760),
    'fig3-wall': ('<h2>The wall, probe by probe', 1100, 1250),
    'fig4-explore2-gemma': ('<h2>Explore-2 (labeled exploratory) — the differentiation curve, gemma-2-9b-it</h2>', 1100, 1400),
}
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
outdir = HERE / 'figures'
outdir.mkdir(exist_ok=True)

for name, (marker, w, h) in SECTIONS.items():
    i = html.find(marker)
    if i < 0:
        print(f'!! marker not found: {marker}'); continue
    j = html.find('<h2>', i + 8)
    section = html[i:j if j > 0 else None]
    page = (f'<!doctype html><html data-theme="light"><head><meta charset="utf-8">{style}</head>'
            f'<body><div class="wrap" style="padding-top:8px">{section}</div></body></html>')
    src = outdir / f'{name}.html'
    src.write_text(page)
    png = outdir / f'{name}.png'
    r = subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars',
                        f'--screenshot={png}', f'--window-size={w},{h}',
                        f'file://{src}'], capture_output=True, text=True)
    ok = png.exists() and png.stat().st_size > 10000
    print(f'{name}: {"OK" if ok else "FAILED"} ({png.stat().st_size if png.exists() else 0} bytes)')
    if not ok:
        print(r.stderr[-300:])
