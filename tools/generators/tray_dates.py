#!/usr/bin/env python3
"""Reproducible parametric printable model: Ramadan dates tray (original design).

An octagonal serving tray about 170 mm across corners and 30 mm high, with a central 8-point-star well and
eight radial compartments for dates. Walls and dividers are 2.4 mm, the floor 2.4 mm. Food use: food-safe PETG
plus a liner.
Usage: python3 tools/generators/tray_dates.py --out ~/private-3d/tray-dates/gen
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *
from _pattern import *

OUT = private_out("~/private-3d/tray-dates/gen")
COLORS = {"tray": [120, 80, 50, 255]}
O = regular(8, 85, rot=22.5)
parts = [extrude(O, 2.4), extrude(O.difference(O.buffer(-2.4)), 30, 2.2)]
S = khatam(34)
parts.append(extrude(S.difference(S.buffer(-2.4)), 24, 2.2))
from shapely.geometry import LineString
for k in range(8):
    a = 2 * math.pi * k / 8 + math.pi / 8
    ln = LineString([(34 * math.cos(a), 34 * math.sin(a)), (86 * math.cos(a), 86 * math.sin(a))]).buffer(1.2, cap_style=2)
    parts.append(extrude(ln.intersection(O.buffer(-1.0)).difference(S.buffer(-1.0)), 24, 2.2))
g = {"tray": parts}
finish("tray-dates", g, COLORS, ["tray"], OUT, {"compartments": 9})
