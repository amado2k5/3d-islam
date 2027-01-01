#!/usr/bin/env python3
"""Reproducible parametric printable model: Mashrabiya screen panel (original geometric design).

Original design inspired by Cairene and Gulf mashrabiya: a 160 x 160 x 6 mm frame filled with an 8-point-star
(khatam) lattice cut through. Bars are at least 1.6 mm, prints flat without supports, and can hang or stand in a window.
Usage: python3 tools/generators/arabesque_mashrabiya.py --out ~/private-3d/arabesque-mashrabiya/gen
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *
from _pattern import *

OUT = private_out("~/private-3d/arabesque-mashrabiya/gen")
COLORS = {"panel": [150, 98, 60, 255]}
W, T, F = 160.0, 6.0, 8.0
inner = sbox(-W/2 + F, -W/2 + F, W/2 - F, W/2 - F)
holes = lattice(lambda x, y: khatam(6.2, x, y), W, W, 16.0).intersection(inner.buffer(-1.8))
holes = unary_union([holes, lattice(lambda x, y: regular(4, 2.6, x, y, 45), W, W, 16.0).intersection(inner.buffer(-1.8)).difference(holes.buffer(1.6))])
panel = sbox(-W/2, -W/2, W/2, W/2).difference(holes)
for s in (-1, 1):                                   # hanging holes in the top frame
    panel = panel.difference(Point(s * (W/2 - F/2 - 12), W/2 - F/2).buffer(2.0, 32))
assert min_width_ok(panel, 1.6), "bars thinner than 1.6 mm"
g = {"panel": [extrude(panel, T)]}
finish("arabesque-mashrabiya", g, COLORS, ["panel"], OUT, {"min_bar_mm": 1.6})
