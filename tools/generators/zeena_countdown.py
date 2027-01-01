#!/usr/bin/env python3
"""Reproducible parametric printable model: Ramadan countdown mosque calendar (original design).

A 160 mm mosque-silhouette board (dome, two minarets) with 30 numbered peg holes (1-30) and a crescent-moon peg
that moves one hole each night. Numbers are raised 0.8 mm (DejaVu Sans Bold) for a colour change.
Usage: python3 tools/generators/zeena_countdown.py --out ~/private-3d/zeena-countdown/gen"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *
from _pattern import *
from shapely.geometry import Polygon, Point, LineString, box as sbox
from shapely.ops import unary_union
from shapely import affinity

from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties
OUT = private_out("~/private-3d/zeena-countdown/gen")
def num(n, h):
    tp = TextPath((0, 0), str(n), size=h, prop=FontProperties(family="DejaVu Sans", weight="bold"))
    polys = [Polygon(p) for p in tp.to_polygons() if len(p) > 2]
    g = None
    for p in polys:
        p = p.buffer(0); g = p if g is None else g.symmetric_difference(p)
    b = g.bounds
    return affinity.translate(g, -(b[0] + b[2]) / 2, -(b[1] + b[3]) / 2)
W = 150
board = unary_union([sbox(-W / 2, 0, W / 2, 100),                              # hall
                     Point(0, 100).buffer(34).intersection(sbox(-40, 100, 40, 140)),   # dome
                     Polygon([(-3, 133), (3, 133), (1, 146), (-1, 146)]),                   # finial
                     sbox(-W / 2, 0, -W / 2 + 10, 128), sbox(W / 2 - 10, 0, W / 2, 128),   # minarets
                     Polygon([(-W/2, 128), (-W/2 + 10, 128), (-W/2 + 6, 142), (-W/2 + 4, 142)]), Polygon([(W/2 - 10, 128), (W/2, 128), (W/2 - 4, 142), (W/2 - 6, 142)])])
holes, nums = [], []
for i in range(30):
    r, c = divmod(i, 6)
    x = -50 + c * 20; y = 88 - r * 18
    holes.append(Point(x, y).buffer(2.7, resolution=16))
    nums.append(affinity.translate(num(i + 1, 6.5).buffer(0.2), x, y - 9.0))
plate = board.difference(unary_union(holes))
base = extrude(plate, 4.0)
text = extrude(unary_union(nums).difference(unary_union([h.buffer(1.0) for h in holes])), 0.8, 4.0)
frame = extrude(board.difference(board.buffer(-2.0)), 1.2, 4.0)
# peg: 5.0 mm pin (0.4 mm clearance) with a crescent head
peg = union([cyl(6, 2.4, 0, 0, 0, 48), extrude(crescent(5, 4, 2.2).buffer(0.3), 0.8, 2.4), cyl(2.5, 5.0, 0, 0, 2.4, 24)])
finish_pieces("zeena-countdown", {"board": [union([base, text, frame])], "peg": [peg]}, OUT,
              {"days": 30, "peg_pin_mm": 5.0, "hole_mm": 5.4, "number_colour_change_mm": 4.0}, relief_z=4.0)
