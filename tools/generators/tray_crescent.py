#!/usr/bin/env python3
"""Reproducible parametric printable model: Crescent moon serving tray (original design).

A crescent-shaped tray about 170 x 150 x 35 mm with 2.4 mm walls, a 2.4 mm floor, a rounded rim and a small raised
8-point star in the inner curve. PLA is not food-safe: use a food-safe PETG and a liner or paper doily for food.
Usage: python3 tools/generators/tray_crescent.py --out ~/private-3d/tray-crescent/gen
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *
from _pattern import *

OUT = private_out("~/private-3d/tray-crescent/gen")
COLORS = {"tray": [214, 178, 92, 255]}
C = crescent(80, 66, 34).simplify(0.05)
C = affinity.scale(C, 1.0, 0.92).buffer(-6, join_style=1).buffer(6, join_style=1)   # blunt horns: no knife-edge tips
wall = C.difference(C.buffer(-2.4))
g = {"tray": [extrude(C, 2.4), extrude(wall, 35, 2.2), extrude(C.buffer(-2.4).difference(C.buffer(-5.0)), 1.0, 2.2),
              extrude(khatam(12, -66 + 34 + 70, 0).intersection(C.buffer(-8)) if False else khatam(10, 60, 0).intersection(C.buffer(-6)), 1.6, 2.2)]}
finish("tray-crescent", g, COLORS, ["tray"], OUT, {"wall_mm": 2.4})
