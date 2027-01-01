#!/usr/bin/env python3
"""Reproducible parametric printable model: Ramadan crescent and star table decoration (original design).

A standing crescent 10 mm thick (about 160 x 170 mm) holding an 8-point star on a 3 mm bridge, on a stepped
oval base. It prints upright without supports (the crescent's inner curve stays under 45 degrees of overhang
near the base); two colours: base and crescent.
Usage: python3 tools/generators/zeena_crescent_star.py --out ~/private-3d/zeena-crescent-star/gen
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *
from _pattern import *

OUT = private_out("~/private-3d/zeena-crescent-star/gen")
COLORS = {"base": [60, 60, 70, 255], "moon": [216, 178, 92, 255]}
C = crescent(70, 58, 30, 0, 86, rot=0).buffer(-3, join_style=1).buffer(3, join_style=1)   # rounded horn tips
Sst = khatam(16, 18, 96)
bridge = sbox(-31, 94.5, 6, 97.5)                  # 3 mm bridge from the crescent horn to the star
shape = unary_union([C, Sst, bridge])
m = extrude(shape, 10)
m.apply_transform(trimesh.transformations.rotation_matrix(math.pi / 2, [1, 0, 0]))
m.apply_translation([0, 5, 0])
lo = float(m.bounds[0][2]); m.apply_translation([0, 0, 6.0 - lo - 1.0])
base = [extrude(Point(0, 0).buffer(1, 64).buffer(0), 0.1)] if False else []
oval = affinity.scale(Point(0, 0).buffer(40, 96), 1.6, 0.6)
g = {"base": [extrude(oval, 3), extrude(oval.buffer(-5), 3, 2.8)], "moon": [m]}
finish("zeena-crescent-star", g, COLORS, ["moon", "base"], OUT, {"parts": 1})
