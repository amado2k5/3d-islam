#!/usr/bin/env python3
"""Reproducible parametric printable model: Alhambra-inspired geometric wall panel (original design).

A 160 x 160 x 8 mm wall panel: a 4 mm back plate with a raised (4 mm) interlaced 8-fold star-and-cross
pattern inspired by the zellige and stucco geometry of the Alhambra. It is an original arrangement, not a copy of a
specific panel. Bands are at least 2 mm wide, it prints flat, and it has two keyhole hangers on the back.
Usage: python3 tools/generators/arabesque_alhambra_panel.py --out ~/private-3d/arabesque-alhambra-panel/gen
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *
from _pattern import *

OUT = private_out("~/private-3d/arabesque-alhambra-panel/gen")
W = 160.0
plate = sbox(-W/2, -W/2, W/2, W/2)
stars = lattice(lambda x, y: star(8, 16, 11.5, x, y, rot=22.5), W, W, 40.0)
crosses = lattice(lambda x, y: unary_union([sbox(-3, -11, 3, 11), sbox(-11, -3, 11, 3)]).buffer(0) if False else regular(4, 9, x, y, 45), W, W, 40.0)
crosses = affinity.translate(crosses, 20, 20)
motif = unary_union([stars.exterior.buffer(1.1) if hasattr(stars, "exterior") else unary_union([g.exterior.buffer(1.1) for g in stars.geoms]),
                     unary_union([g.exterior.buffer(1.1) for g in (crosses.geoms if hasattr(crosses, "geoms") else [crosses])]),
                     lattice(lambda x, y: Point(x, y).buffer(3.0, 24), W, W, 40.0)])
motif = unary_union([motif.intersection(plate.buffer(-4.5)), plate.difference(plate.buffer(-5))]).buffer(-0.5, join_style=1).buffer(0.5, join_style=1)   # merge with the border, drop slivers
back = extrude(plate, 4.0)
hang = [at(cyl(2.6, 3.0, 0, 0, 0, 24), s * 50, 50, -0.01) for s in (-1, 1)] + [at(blk(2.6, 8, 3.0, 0, 0, 0), s * 50, 46, -0.01) for s in (-1, 1)]
back = subtract(back, hang)
g = {"panel": [back, extrude(motif, 4.2, 3.8)]}
finish("arabesque-alhambra-panel", g, {"panel": [222, 200, 150, 255]}, ["panel"], OUT, {"min_band_mm": 2.2})
