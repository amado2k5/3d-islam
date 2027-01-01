#!/usr/bin/env python3
"""Reproducible parametric printable model of the Jama Masjid, Delhi (1656) (stylised).

Verified architecture used (sources in research/listings/jama-masjid-delhi.md):
- Raised on a high plinth. The courtyard (about 100 m square) is reached by wide flights of steps through three
  gateways (north, south and east), each crowned with kiosks.
- The prayer hall on the west, in red sandstone faced with white marble, carries three white-marble onion domes
  striped in black marble (the stripes are not modelled; paint or use multi-colour filament).
- Two tall minarets (about 41 m) with balconies and crowning kiosks stand at the front corners of the prayer hall.
- Corner pavilions on the courtyard walls.
Model axes: x = east (+x), qibla west. Scale about 1.0 mm per metre.
Usage: python3 tools/generators/jama_masjid_delhi.py --out ~/private-3d/jama-masjid-delhi/gen
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *

OUT = private_out("~/private-3d/jama-masjid-delhi/gen")
P = 3.0; Z = P - 0.4
COLORS = {"base": [176, 166, 146, 255], "red": [170, 74, 56, 255], "marble": [240, 238, 232, 255]}
g = {k: [] for k in COLORS}
C = 100.0
HD = 26.0
g["base"].append(blk(C + HD + 30, C + 30, P, -HD/2 + 6, 0, 0))
PH = 8.0
g["red"].append(blk(C + HD, C, PH, -HD/2, 0, Z))                     # high plinth
Z2 = Z + PH - 0.2
ring = subtract(blk(C, C, 7.0, 0, 0, Z2), [blk(C - 8, C - 8, 30, 0, 0, Z2 + 1.6)])
cut = []
for s in (-1, 1):
    cut += arcade(-C/2 + 8, C/2 - 8, s * C/2, Z2 + 1.4, 2.8, 4.4, 1.8, 0.8, 1, "y")
cut += arcade(-C/2 + 8, C/2 - 8, C/2, Z2 + 1.4, 2.8, 4.4, 1.8, 0.8, 1, "x")
g["red"].append(subtract(ring, cut))
HX = -C/2 - HD/2 + 3
g["red"].append(blk(HD, 80, 14, HX, 0, Z2))
g["marble"].append(pishtaq(24, 6, 22, HX + HD/2 - 1, 0, Z2, rz=90))
for (y, r) in ((0, 10.0), (-24, 7.5), (24, 7.5)):
    g["marble"].append(cyl(r, 3.6, HX - 2, y, Z2 + 13.8, 32))
    g["marble"].append(onion_dome(r, HX - 2, y, Z2 + 17.2, bulge=1.2, height=2.1 * r, sections=32))
    g["marble"].append(cyl(0.9, 4.0, HX - 2, y, Z2 + 17.2 + 2.1 * r - 1.0, 12))
for sy in (-1, 1):                                                      # two tall minarets at the front corners
    x, y = HX + HD/2 - 2, sy * 42
    g["red"].append(ngon(3.6, 6.0, 16, x, y, Z2))
    g["red"].append(cyl(3.0, 36.0, x, y, Z2 + 5.8, 16))
    for hz in (16.0, 28.0):
        g["marble"].append(cyl(3.8, 1.2, x, y, Z2 + hz, 16)); g["red"].append(cyl(3.4, 0.8, x, y, Z2 + hz - 0.8, 16))
    g["marble"] += chhatri(x, y, Z2 + 41.6, r=3.0, h=3.0)
for sx in (-1, 1):                                                      # corner pavilions
    for sy in (-1, 1):
        if sx < 0: continue
        g["marble"] += chhatri(sx * (C/2 - 3), sy * (C/2 - 3), Z2 + 6.8, r=3.0, h=3.0)
# three gateways with steps (east, north, south)
for (x, y, rz) in ((C/2 + 2, 0, -90), (0, C/2 + 2, 0), (0, -C/2 - 2, 180)):
    g["red"].append(pishtaq(24, 10, 18, x, y, Z2, rz=rz))
    dx, dy = (1, 0) if rz == -90 else ((0, 1) if rz == 0 else (0, -1))
    for i in range(4):
        w = 18 - i * 2
        g["red"].append(blk(4.0 if dx else w, w if dx else 4.0, PH - i * 2.0, x + dx * (7 + i * 3.6), y + dy * (7 + i * 3.6), Z))
    g["marble"] += chhatri(x, y, Z2 + 17.8, r=2.6, h=2.6)

finish("jama-masjid-delhi", g, COLORS, ["marble", "base", "red"], OUT, {"domes": 3, "minarets": 2, "gateways": 3})
