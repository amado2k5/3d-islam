#!/usr/bin/env python3
"""Reproducible parametric printable model: Moroccan engraved round tray (original design).

A round tray 170 mm across with a scalloped 16-lobe rim, 2.4 mm floor and walls, a foot ring, and an
engraved 8-fold star, ring and roundel pattern (0.6 mm deep, lines at least 1.2 mm wide) inspired by Moroccan
brass trays. Food use: food-safe PETG plus a liner, or use it decoratively.
Usage: python3 tools/generators/tray_moroccan.py --out ~/private-3d/tray-moroccan/gen
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *
from _pattern import *

OUT = private_out("~/private-3d/tray-moroccan/gen")
COLORS = {"tray": [196, 150, 80, 255]}
R = 85.0
lobes = unary_union([Point(0, 0).buffer(R - 4, 128)] + [Point((R - 6) * math.cos(2 * math.pi * k / 16), (R - 6) * math.sin(2 * math.pi * k / 16)).buffer(6.0, 48) for k in range(16)])
floor = lobes
wall = lobes.difference(lobes.buffer(-2.4))
eng = unary_union([star(8, 46, 34).exterior.buffer(0.7),
                   Point(0, 0).buffer(60, 128).exterior.buffer(0.7), Point(0, 0).buffer(8, 64).exterior.buffer(0.7)] +
                  [Point(49 * math.cos(2 * math.pi * k / 8 + math.pi / 8), 49 * math.sin(2 * math.pi * k / 8 + math.pi / 8)).buffer(5, 48).exterior.buffer(0.7) for k in range(8)])
body = union([extrude(floor, 3.0, 1.6), extrude(wall, 22, 4.4), extrude(Point(0, 0).buffer(60, 128).difference(Point(0, 0).buffer(56, 128)), 1.8, 0)])
body = subtract(body, [extrude(eng.intersection(lobes.buffer(-4)), 2.0, 4.0)])
g = {"tray": [body]}
finish("tray-moroccan", g, COLORS, ["tray"], OUT, {"rim_lobes": 16, "engrave_depth_mm": 0.6})
