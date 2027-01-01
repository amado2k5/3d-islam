#!/usr/bin/env python3
"""Reproducible parametric printable model of the Badshahi Mosque, Lahore (1673) (stylised).

Verified architecture used (sources in research/listings/badshahi.md):
- A vast square courtyard (about 160 m each side) entered through a monumental gateway on the east, up a flight of steps.
- The prayer hall on the west side, in red sandstone with white-marble inlay, carries three white-marble onion domes
  (the central one the largest) behind a tall central iwan.
- Four tall octagonal minarets (about 54 m) at the corners of the courtyard, topped by open kiosks (chhatris), here
  shown solid. Four smaller minarets stand at the corners of the prayer hall.
Model axes: x = east (+x), qibla west. Scale about 0.95 mm per metre.
Usage: python3 tools/generators/badshahi.py --out ~/private-3d/badshahi/gen
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *

OUT = private_out("~/private-3d/badshahi/gen")
P = 3.0; Z = P - 0.4
COLORS = {"base": [176, 166, 146, 255], "red": [170, 74, 56, 255], "marble": [240, 238, 232, 255]}
g = {k: [] for k in COLORS}
S = 0.95
C = 160 * S
HD = 30.0
g["base"].append(blk(C + HD + 14, C + 14, P, -HD/2, 0, 0))
WH, WT = 9.0, 6.0
ring = subtract(blk(C, C, WH, 0, 0, Z), [blk(C - 2 * WT, C - 2 * WT, 30, 0, 0, Z + 1.6)])
cut = []
for s in (-1, 1):
    cut += arcade(-C/2 + 10, C/2 - 10, s * (C/2 - WT), Z + 1.6, 3.0, 5.6, 2.0, 0.8, 1, "y")
cut += arcade(-C/2 + 10, C/2 - 10, C/2 - WT, Z + 1.6, 3.0, 5.6, 2.0, 0.8, 1, "x")
g["red"].append(subtract(ring, cut))
# prayer hall on the west
HX = -C/2 - HD/2 + 4
g["red"].append(blk(HD, C * 0.62, 16, HX, 0, Z))
g["red"].append(pishtaq(34, 8, 26, HX + HD/2 - 2, 0, Z, rz=90))
for (y, r) in ((0, 11.0), (-26, 8.0), (26, 8.0)):
    g["marble"].append(cyl(r, 4.0, HX - 4, y, Z + 15.8, 32))
    g["marble"].append(onion_dome(r, HX - 4, y, Z + 19.6, bulge=1.18, height=2.0 * r, sections=32))
    g["marble"].append(cyl(0.9, 4.0, HX - 4, y, Z + 19.6 + 2.0 * r - 1.0, 12))
for sy in (-1, 1):                                                      # small minarets at the hall corners
    for x in (HX - HD/2 + 3, HX + HD/2 - 3):
        g["red"].append(ngon(2.6, 26, 8, x, sy * (C * 0.31 - 3), Z))
        g["marble"] += chhatri(x, sy * (C * 0.31 - 3), Z + 25.8, r=2.4, h=2.6)
# four tall corner minarets with chhatris
for sx in (-1, 1):
    for sy in (-1, 1):
        x, y = sx * (C/2 - 1), sy * (C/2 - 1)
        g["red"].append(ngon(4.6, 8.0, 8, x, y, Z))
        g["red"].append(ngon(3.4, 44.0, 8, x, y, Z + 7.8))
        for hz in (20.0, 36.0):
            g["red"].append(cyl(4.6, 1.2, x, y, Z + hz, 8)); g["red"].append(cyl(3.9, 0.8, x, y, Z + hz - 0.8, 8))
        g["marble"] += chhatri(x, y, Z + 51.6, r=3.4, h=3.4)
# east gateway with steps
GX = C/2
g["red"].append(pishtaq(30, 12, 22, GX + 2, 0, Z, rz=-90))
for i in range(3):
    g["red"].append(blk(4.0, 20 - i * 3, 1.6 + i * 1.6, GX + 10 - i * 2.2, 0, Z))
for sy in (-1, 1):
    g["marble"] += chhatri(GX + 2, sy * 12, Z + 21.8, r=2.2, h=2.4)

finish("badshahi", g, COLORS, ["marble", "base", "red"], OUT, {"domes": 3, "corner_minarets": 4, "hall_minarets": 4})
