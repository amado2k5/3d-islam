#!/usr/bin/env python3
"""Reproducible parametric printable model of the Selimiye Mosque, Edirne (Sinan, 1575) (stylised).

Verified architecture used (sources in research/listings/selimiye.md):
- A square prayer hall covered by a single large dome (about 31 m across) carried on an octagon of eight piers. Eight
  small buttress turrets with domes ring the base of the dome.
- Four very tall, slender minarets (about 83 m) at the corners of the prayer hall, each with three balconies.
- A forecourt on the north-west ringed by porticoes with small domes.
Model axes: qibla at -y. Scale about 1.1 mm per metre (minarets about 91 mm).
Usage: python3 tools/generators/selimiye.py --out ~/private-3d/selimiye/gen
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *

OUT = private_out("~/private-3d/selimiye/gen")
COLORS = {"base": [170, 166, 158, 255], "stone": [214, 208, 196, 255], "lead": [120, 128, 138, 255]}
g = {k: [] for k in COLORS}
P = 3.0; Z = P - 0.4
def add(b_t):
    g["stone"].extend(b_t[0]); g["lead"].extend(b_t[1])
def domed(r, x, y, z, drum=1.6, rise=0.9):
    g["stone"].append(cyl(r, drum + 0.2, x, y, z - 0.2, 32))
    g["lead"].append(dome(r, x, y, z + drum - 0.2, rise=rise, sections=32))
S = 1.1
HW = 75 * S
CW = 60 * S
Y_H, Y_C = -HW/2 + 6, CW/2 + 7
g["base"].append(blk(HW + 20, HW + CW + 10, P, 0, 0, 0))
g["stone"].append(blk(HW, HW, 16, 0, Y_H, Z))
R = 31 * S / 2
g["stone"].append(ngon(R + 4, 14, 8, 0, Y_H, Z + 15.8))
for k in range(8):                   # eight buttress turrets
    a = 2 * math.pi * (k + 0.5) / 8
    x, y = (R + 4) * math.cos(a), Y_H + (R + 4) * math.sin(a)
    g["stone"].append(cyl(2.2, 17.0, x, y, Z + 15.8, 16))
    g["lead"].append(dome(2.2, x, y, Z + 32.6, rise=1.2, sections=16, pointed=0.4))
g["stone"].append(cyl(R, 3.0, 0, Y_H, Z + 29.6, 64))
g["lead"].append(dome(R, 0, Y_H, Z + 32.4, rise=0.72, sections=64))
court = subtract(blk(CW, CW, 9, 0, Y_C, Z), [blk(CW - 14, CW - 14, 20, 0, Y_C, Z + 1.6)])
g["stone"].append(court)
n = 5
for i in range(n):
    t = -CW/2 + 3.5 + i * (CW - 7) / (n - 1)
    for (x, y) in ((t, Y_C - CW/2 + 3.5), (t, Y_C + CW/2 - 3.5), (-CW/2 + 3.5, Y_C + t), (CW/2 - 3.5, Y_C + t)):
        domed(3.0, x, y, Z + 8.8, drum=0.8)
for sx in (-1, 1):
    for sy in (-1, 1):
        add(ottoman_minaret(sx * (HW/2 - 1), Y_H + sy * (HW/2 - 1), Z, 92.0, (0.45, 0.6, 0.74), shaft_r=2.3, base_w=6.0, sections=12))

finish("selimiye", g, COLORS, ["lead", "base", "stone"], OUT, {"minarets": 4, "balconies": 12, "turrets": 8})
