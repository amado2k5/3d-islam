#!/usr/bin/env python3
"""Reproducible parametric printable model: Abbas ibn Firnas glider (stylised display model, original design).

Ibn Firnas (Cordoba, 9th century) is reported to have attempted a flight with a feathered wing frame. No drawing
survives, so this is an imaginative display piece: a 150 mm feathered wing frame with a central rider silhouette,
printed flat, 3 mm thick with raised feather ribs, plus a stand whose 3.4 x 11 mm slot takes the 8 x 14 mm tab under the rider.
Usage: python3 tools/generators/inv_ibn_firnas.py --out ~/private-3d/inv-ibn-firnas/gen"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *
from _pattern import *
from shapely.geometry import Polygon, Point, LineString, box as sbox
from shapely.ops import unary_union
from shapely import affinity

OUT = private_out("~/private-3d/inv-ibn-firnas/gen")
half = Polygon([(0, 8), (20, 14), (45, 20), (70, 16), (75, 8), (68, 2), (60, -2), (52, -6), (44, -4), (36, -8), (28, -6), (18, -8), (8, -4), (0, -6)])
wing = unary_union([half, affinity.scale(half, -1, 1, origin=(0, 0))])
rider = unary_union([Point(0, 20).buffer(5), sbox(-4, -14, 4, 16), Polygon([(-4, -14), (4, -14), (0, -30)]),
                     sbox(-4, -40, 4, -26)])   # 8 x 14 mm tab (3 mm thick, no ribs) that seats in the stand's 3.4 mm slot
body = unary_union([wing, rider]).buffer(-1.0).buffer(1.2)
ribs = unary_union([LineString([(4, 8), (72 * math.cos(math.radians(a)) + 4, 72 * math.sin(math.radians(a)) * 0.35 + 4)]).buffer(0.9) for a in (-6, 2, 10, 18, 26)])
ribs = unary_union([ribs, affinity.scale(ribs, -1, 1, origin=(0, 0))]).intersection(wing.buffer(-1.5))
glider = union([extrude(body, 3.0), extrude(ribs, 1.0, 3.0)])
stand = union([extrude(Point(0, 0).buffer(22), 4.0), subtract(blk(10, 10, 28, 0, 0, 4.0), [blk(3.4, 12, 12, 0, 0, 21.0)])])
finish_pieces("inv-ibn-firnas", {"glider": [glider], "stand": [stand]}, OUT, {"wingspan_mm": 150})
