#!/usr/bin/env python3
"""Huskron logo as fixed outlines, so the broken O can never move against the letters (needs fonttools + brotli; run by hand).
Archivo 900 letters, ring centred on the capitals with the same overshoot above and below, original husk orange #C0622B.
python3 tools/logo.py <archivo-900.woff2> <inter-600.woff2>  -> prints wordmark and tagline; joined in i18n/static/images/huskron-logo.svg"""
import sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
def run(font, text, size, x, base, track):
    t = TTFont(font); gs = t.getGlyphSet(); cm = t.getBestCmap(); k = size / t["head"].unitsPerEm; p = SVGPathPen(gs, lambda v: f"{v:.1f}".rstrip("0").rstrip(".")); pos = []
    for c in text:
        g = gs[cm[ord(c)]]; g.draw(TransformPen(p, (k, 0, 0, -k, x, base))); pos.append(x); x += g.width * k + track
    return p.getCommands(), x - track, t["OS/2"].sCapHeight * k, pos
A, I = sys.argv[1:3]; S = 100; TR = 3
d1, x, cap, _ = run(A, "HUSKR", S, 0, 0, TR)
D = cap * 1.06; r = D / 2; gap = 9.4; cx = x + gap + r; k = D / 76
ring = lambda a, f: f'<path fill="{f}" transform="translate({cx:.2f} {-cap / 2:.2f}) scale({k:.4f}) rotate(24) translate(-42 -40)" d="{a}"/>'
O = ring("M40 2A38 38 0 0 0 40 78L40 62A22 22 0 0 1 40 18Z", "#F4F1EA") + ring("M44 2A38 38 0 0 1 44 78L44 62A22 22 0 0 0 44 18Z", "#C0622B")
d2, end, _, _ = run(A, "N", S, cx + r + gap - 2, 0, TR)
L = 6.5; W = end - L + 0; o = (D - cap) / 2 + .6; H = cap + 2 * o   # L: side bearing of the H
W -= 6
print(f'<svg class="w" viewBox="{L:.1f} {-cap - o:.1f} {W:.1f} {H:.1f}" aria-hidden="true"><path fill="#F4F1EA" d="{d1}{d2}"/>{O}</svg>')
s = 25; T = "AGRICULTURAL INDUSTRY"
_, w0, ch, _ = run(I, T, s, 0, 0, 0); tr = (W - w0 + 3) / (len(T) - 1)
d3, e3, ch, _ = run(I, T, s, 0, 0, tr)
print(f'<svg class="t" viewBox="1 {-ch - .6:.1f} {W:.1f} {ch + 1.2:.1f}" aria-hidden="true"><path fill="#C9CDD2" d="{d3}"/></svg>')
