#!/usr/bin/env python3
"""Reproducible parametric printable model: the Green Dome over the Prophet's chamber, Madinah (miniature).

The Green Dome stands over the chamber at the south-east corner of al-Masjid an-Nabawi: a square base, an
octagonal drum and a slender pointed, ribbed dome painted green since the 19th century, topped by a finial with a
crescent. Here it is a 120 mm tall desk model: 16 facets for the ribs, a cream base, a green dome and a gold finial.
Usage: python3 tools/generators/req_green_dome.py --out ~/private-3d/req-green-dome/gen
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *
from _pattern import *

OUT = private_out("~/private-3d/req-green-dome/gen")
g = {"base": [blk(96, 96, 4, 0, 0, 0)], "stone": [blk(80, 80, 26, 0, 0, 3.8), ngon(34, 14, 8, 0, 0, 29.6)], "green": [], "gold": []}
g["green"].append(cyl(30, 6, 0, 0, 43.4, 16))
g["green"].append(dome(30, 0, 0, 49.2, rise=1.2, sections=16, pointed=0.35))
top = 49.2 + 30 * 1.55
g["gold"] += [cyl(2.0, 8, 0, 0, top - 1.5, 16), at(trimesh.creation.icosphere(subdivisions=2, radius=3.2), 0, 0, top + 8)]
cres = extrude(crescent(6, 5.2, 2.6, rot=90).buffer(-0.6, join_style=1).buffer(0.6, join_style=1), 2.6, -1.3)   # horns up
cres.apply_transform(trimesh.transformations.rotation_matrix(math.pi / 2, [1, 0, 0]))                              # stand it upright
g["gold"].append(at(cres, 0, 0, top + 16.5))                                                                        # its base sinks into the ball
for s in (-1, 1):
    for t in (-1, 1):
        g["stone"].append(blk(10, 10, 4, s * 35, t * 35, 29.6))
finish("req-green-dome", g, {"base": [160, 150, 130, 255], "stone": [232, 222, 200, 255], "green": [30, 120, 70, 255], "gold": [214, 170, 60, 255]}, ["gold", "green", "base", "stone"], OUT, {"ribs": 16})
