#!/usr/bin/env python3
"""Reproducible parametric printable model: tasbih bead dish (original design).

A 100 mm dish with a circular channel that holds a 33- or 99-bead tasbih neatly, a raised 8-point star centre and
a low scalloped rim. Prints flat, no supports.
Usage: python3 tools/generators/req_tasbih.py --out ~/private-3d/req-tasbih/gen"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *
from _pattern import *
from shapely.geometry import Polygon, Point, LineString, box as sbox
from shapely.ops import unary_union
from shapely import affinity

OUT = private_out("~/private-3d/req-tasbih/gen")
R = 50.0
outer = unary_union([Point(0, 0).buffer(R - 3)] + [Point((R - 4) * math.cos(2 * math.pi * k / 16), (R - 4) * math.sin(2 * math.pi * k / 16)).buffer(4.5) for k in range(16)])
base = extrude(outer, 3.0)
wall = extrude(outer.difference(outer.buffer(-2.4)), 9.0, 3.0)
channel_wall = extrude(Point(0, 0).buffer(24).difference(Point(0, 0).buffer(21.6)), 6.0, 3.0)
star = extrude(khatam(16).difference(khatam(16).buffer(-2.0)).union(khatam(6)), 4.0, 3.0)
finish("req-tasbih", {"dish": [base, wall, channel_wall, star]}, {"dish": [60, 110, 90, 255]}, ["dish"], OUT,
       {"channel_width_mm": round(R - 3 - 2.4 - 24, 1)})
