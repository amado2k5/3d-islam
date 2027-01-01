#!/usr/bin/env python3
"""Reproducible parametric printable model: qibla indicator dial (original design).

A 90 mm dial with a 20.5 mm recess for a standard 20 mm button compass, raised 10-degree ticks and N/E/S/W letters,
and a rotating bezel with a qibla pointer. Set the bezel pointer to your local qibla bearing (e.g. from a qibla
table), turn the dial until the compass needle points to N, and the pointer shows the qibla. The bezel snaps over a
0.4 mm-clearance hub. A sundial gnomon is not included.
Usage: python3 tools/generators/inv_qibla_compass.py --out ~/private-3d/inv-qibla-compass/gen"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *
from _pattern import *
from shapely.geometry import Polygon, Point, LineString, box as sbox
from shapely.ops import unary_union
from shapely import affinity

from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties
OUT = private_out("~/private-3d/inv-qibla-compass/gen")
def letter(s, h):
    tp = TextPath((0, 0), s, size=h, prop=FontProperties(family="DejaVu Sans", weight="bold"))
    g = None
    for p in tp.to_polygons():
        if len(p) < 3: continue
        q = Polygon(p).buffer(0); g = q if g is None else g.symmetric_difference(q)
    b = g.bounds
    return affinity.translate(g, -(b[0] + b[2]) / 2, -(b[1] + b[3]) / 2)
base = cyl(45, 5, 0, 0, 0, 96)
hub = cyl(30, 4, 0, 0, 5, 96)
ticks = unary_union([affinity.rotate(sbox(-0.6, 22.5, 0.6, 27.5 if k % 9 == 0 else 25.5), 10 * k, origin=(0, 0)) for k in range(36)])
labs = unary_union([affinity.rotate(affinity.translate(letter(s, 6.5).buffer(0.15), 0, 16.0), -90 * i, origin=(0, 0)) for i, s in enumerate("NESW")])
dial = union([base, hub, extrude(ticks, 0.8, 9), extrude(labs, 0.8, 9)])
dial = subtract(dial, [cyl(10.25, 6, 0, 0, 5.0, 64)])
bezel_ring = Point(0, 0).buffer(44).difference(Point(0, 0).buffer(30.4, resolution=96))
arrow = Polygon([(-5, 42), (5, 42), (0, 52)])
bezel = extrude(unary_union([bezel_ring, arrow]), 3.6)
kaaba_mark = extrude(sbox(-2.5, 44.5, 2.5, 49.5), 1.0, 3.6)
finish_pieces("inv-qibla-compass", {"dial": [dial], "bezel": [union([bezel, kaaba_mark])]}, OUT,
              {"compass_recess_mm": 20.5, "bezel_clearance_mm": 0.4})
