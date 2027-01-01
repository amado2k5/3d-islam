#!/usr/bin/env python3
"""Reproducible parametric printable model of the Süleymaniye Mosque, Istanbul (Sinan, 1557) (stylised).

Verified architecture used (sources in research/listings/suleymaniye.md):
- A square prayer hall with a central dome about 26.5 m across and 53 m high, two half-domes on the qibla axis and
  rows of smaller domes over the side aisles.
- A forecourt on the north-west, the same width as the hall, ringed by porticoes with small domes.
- Four minarets at the corners of the forecourt: the two next to the mosque are taller, with three balconies each;
  the two at the far corners have two each (ten balconies in total).
Model axes: qibla at -y. Scale about 1.3 mm per metre.
Usage: python3 tools/generators/suleymaniye.py --out ~/private-3d/suleymaniye/gen
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *

OUT = private_out("~/private-3d/suleymaniye/gen")
COLORS = {"base": [170, 166, 158, 255], "stone": [214, 208, 196, 255], "lead": [120, 128, 138, 255]}
g = {k: [] for k in COLORS}
P = 3.0; Z = P - 0.4
def add(b_t):
    g["stone"].extend(b_t[0]); g["lead"].extend(b_t[1])
def domed(r, x, y, z, drum=1.6, rise=0.9):
    g["stone"].append(cyl(r, drum + 0.2, x, y, z - 0.2, 32))
    g["lead"].append(dome(r, x, y, z + drum - 0.2, rise=rise, sections=32))
S = 1.3
HW = 58 * S                       # hall and forecourt width/length
Y_H, Y_C = -HW/2 - 1, HW/2 + 1    # hall centre, forecourt centre
g["base"].append(blk(HW + 30, 2 * HW + 14, P, 0, 0, 0))
g["stone"].append(blk(HW, HW, 16, 0, Y_H, Z))
R = 26.5 * S / 2
g["stone"].append(blk(2 * R + 4, 2 * R + 4, 26, 0, Y_H, Z))
g["stone"].append(cyl(R, 4.0, 0, Y_H, Z + 25.8, 64))
g["lead"].append(dome(R, 0, Y_H, Z + 29.6, rise=0.8, sections=64))
for s in (-1, 1):
    g["lead"].append(half_dome(R, 0, Y_H + s * (R - 1.0), Z + 26.6 - 0.75 * R, 90 * s, rise=0.75))
    g["stone"].append(blk(2 * R, R, 26.8 - 0.75 * R, 0, Y_H + s * (R + R / 2), Z))
    for i in range(5):             # side aisle domes
        domed(4.0, s * (HW/2 - 6), Y_H - HW/2 + 7 + i * (HW - 14) / 4, Z + 15.8)
# forecourt: wall ring + domed porticoes (cut courtyard)
court = subtract(blk(HW, HW, 9, 0, Y_C, Z), [blk(HW - 16, HW - 16, 20, 0, Y_C, Z + 1.6)])
g["stone"].append(court)
n = 6
for i in range(n):
    t = -HW/2 + 4 + i * (HW - 8) / (n - 1)
    for (x, y) in ((t, Y_C - HW/2 + 4), (t, Y_C + HW/2 - 4), (-HW/2 + 4, Y_C + t), (HW/2 - 4, Y_C + t)):
        domed(3.2, x, y, Z + 8.8, drum=0.8)
# minarets: two tall (3 balconies) next to the mosque, two shorter (2) at the far corners
for sx in (-1, 1):
    add(ottoman_minaret(sx * (HW/2 + 4.5), Y_C - HW/2 - 1, Z, 100.0, (0.45, 0.6, 0.74), shaft_r=2.5, base_w=7.0))
    add(ottoman_minaret(sx * (HW/2 + 4.5), Y_C + HW/2 + 1, Z, 76.0, (0.55, 0.72), shaft_r=2.3, base_w=6.4))

finish("suleymaniye", g, COLORS, ["lead", "base", "stone"], OUT, {"minarets": 4, "balconies": 10, "half_domes": 2})
