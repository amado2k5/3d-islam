#!/usr/bin/env python3
"""Reproducible parametric printable model: Allah and Muhammad calligraphy medallion pair.

Two 110 mm round medallions, 3 mm plate, raised 2 mm border and the words الله and محمد (ﷺ) raised 2 mm
for a colour change at 3 mm. Text shaped with HarfBuzz in the Amiri Bold font (SIL Open Font License,
https://github.com/aliftype/amiri); strokes thickened by 0.3 mm for printing. A keyhole hanger on the back.
Usage: python3 tools/generators/req_allah_muhammad.py --out ~/private-3d/req-allah-muhammad/gen"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *
from _pattern import *
from _text import text_shape
from shapely.geometry import Polygon, Point, box as sbox
from shapely.ops import unary_union
from shapely import affinity

OUT = private_out("~/private-3d/req-allah-muhammad/gen")
def medallion(word, h):
    g, names = text_shape(word, h, "Amiri-Bold.ttf")
    disc = Point(0, 0).buffer(55, resolution=96)
    plate = extrude(disc, 3.0)
    border = extrude(disc.difference(disc.buffer(-3.0)).union(Point(0, 0).buffer(50).difference(Point(0, 0).buffer(49))), 2.0, 3.0)
    text = extrude(g.buffer(0.3).intersection(Point(0, 0).buffer(47)), 2.0, 3.0)
    key = [cyl(4.0, 1.8, 0, 38, -0.01, 32), blk(3.6, 8, 1.8, 0, 34, -0.01), cyl(2.0, 3.2, 0, 30, -0.01, 24)]
    return subtract(union([plate, border, text]), key), names
a, na = medallion("الله", 62)
m, nm = medallion("محمد", 52)
finish_pieces("req-allah-muhammad", {"allah": [a], "muhammad": [m]}, OUT,
              {"font": "Amiri Bold (OFL)", "glyphs_allah": na, "glyphs_muhammad": nm, "colour_change_mm": 3.0}, relief_z=3.0)
