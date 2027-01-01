#!/usr/bin/env python3
"""Reproducible parametric printable model of the Great Mosque of Xi'an, China (stylised).

Verified architecture used (sources in research/listings/xian-great-mosque.md):
- A long, narrow walled compound on an east-west axis (about 245 x 47 m) with four courtyards in a row, entered from
  the east.
- Chinese timber architecture: a wooden memorial archway (pailou) with a tiled hipped roof in the first courtyard,
  and the Shengxin Lou (Introspection Tower, serving as the minaret), an octagonal two-storey pavilion with stacked
  roofs, in the third courtyard.
- The prayer hall at the west end (qibla) under large hipped roofs of glazed tiles.
Model axes: x = east (+x). The length is compressed (x0.6) so the compound fits 170 mm with readable buildings (stated in the listing).
Usage: python3 tools/generators/xian_great_mosque.py --out ~/private-3d/xian-great-mosque/gen
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *

OUT = private_out("~/private-3d/xian-great-mosque/gen")
P = 3.0; Z = P - 0.4
COLORS = {"base": [176, 166, 146, 255], "walls": [190, 186, 178, 255], "roof": [60, 110, 110, 255]}
g = {k: [] for k in COLORS}
L, W = 164.0, 52.0
g["base"].append(blk(L + 6, W + 8, P, 0, 0, 0))
WT, WH = 2.0, 7.0
for s in (-1, 1):
    g["walls"].append(blk(L, WT, WH, 0, s * (W/2 - WT/2), Z))
    g["walls"].append(blk(WT, W, WH, s * (L/2 - WT/2), 0, Z))
for x in (40.0, 0.0, -36.0):                                      # cross walls with gate halls between courtyards
    g["walls"].append(blk(WT, W, WH, x, 0, Z))
    g["walls"].append(blk(10, 16, 8, x, 0, Z))
    g["roof"] += hip_roof(10, 16, 5.0, x, 0, Z + 7.8)
# pailou in the first courtyard
PX = 60.0
for y in (-9, -3, 3, 9):
    g["walls"].append(blk(2.0, 2.0, 12, PX, y, Z))
g["walls"].append(blk(3.0, 22, 2.0, PX, 0, Z + 11.8))
g["roof"] += hip_roof(4.0, 24, 4.0, PX, 0, Z + 13.6)
# Shengxin Lou: octagonal two-storey pavilion with stacked roofs (third courtyard)
TX = 18.0
z = Z
for (ap, h, rr) in ((7.0, 9.0, 9.2), (5.6, 7.0, 7.6)):
    g["walls"].append(ngon(ap, h + 0.2, 8, TX, 0, z - 0.2))
    g["roof"].append(ngon(rr, 1.2, 8, TX, 0, z + h - 0.2))
    g["roof"].append(frustum(rr, ap * 0.7, 3.0, TX, 0, z + h + 0.8, 8))
    z += h + 3.6
g["roof"].append(at(cone(radius=4.4, height=6.0, sections=8), TX, 0, z - 0.6, rz=22.5))
g["roof"].append(cyl(0.9, 3.0, TX, 0, z + 4.4, 12))
# prayer hall at the west end with a double hipped roof
HX = -L/2 + 22
g["walls"].append(blk(34, 40, 12, HX, 0, Z))
g["roof"] += hip_roof(34, 40, 9.0, HX, 0, Z + 11.8)
g["walls"].append(blk(14, 30, 9, HX + 22, 0, Z))                   # front porch
g["roof"] += hip_roof(14, 30, 5.0, HX + 22, 0, Z + 8.8)

finish("xian-great-mosque", g, COLORS, ["roof", "base", "walls"], OUT, {"courtyards": 4, "pavilion_storeys": 2})
