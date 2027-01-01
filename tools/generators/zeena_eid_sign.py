#!/usr/bin/env python3
"""Reproducible parametric printable model: Eid Mubarak calligraphy sign (original layout).

A 160 x 90 mm arched plaque, 3 mm thick, with the words عيد مبارك (Eid Mubarak) raised 2 mm above a crescent and
star, and a raised frame; colour change at 3 mm. Text shaped with HarfBuzz in Amiri Bold (SIL Open Font License,
https://github.com/aliftype/amiri), strokes thickened by 0.3 mm. Two hanging holes.
Usage: python3 tools/generators/zeena_eid_sign.py --out ~/private-3d/zeena-eid-sign/gen"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *
from _pattern import *
from _text import text_shape
from shapely.geometry import Polygon, Point, box as sbox
from shapely.ops import unary_union
from shapely import affinity

OUT = private_out("~/private-3d/zeena-eid-sign/gen")
g, names = text_shape("عيد مبارك", 38, "Amiri-Bold.ttf")
b = g.bounds
g = affinity.scale(g, min(1.0, 130 / (b[2] - b[0])), min(1.0, 130 / (b[2] - b[0])), origin=(0, 0))
g = affinity.translate(g, 0, -6)
shape = unary_union([sbox(-80, -45, 80, 25), Point(0, 25).buffer(80).intersection(sbox(-80, 25, 80, 45))])
holes = [Point(-66, 30).buffer(2.5), Point(66, 30).buffer(2.5)]
plate = extrude(shape.difference(unary_union(holes)), 3.0)
frame = extrude(shape.difference(shape.buffer(-2.5)), 2.0, 3.0)
moon = crescent(9, 7.6, 3.6, 0, 33).buffer(-0.6).buffer(0.6).union(khatam(3.5, 8, 35))
deco = extrude(unary_union([g.buffer(0.3), moon]).difference(unary_union([h.buffer(1.5) for h in holes])), 2.0, 3.0)
finish("zeena-eid-sign", {"plate": [plate], "text": [frame, deco]}, {"plate": [240, 236, 225, 255], "text": [214, 170, 60, 255]},
       ["text", "plate"], OUT, {"font": "Amiri Bold (OFL)", "glyphs": names, "colour_change_mm": 3.0})
