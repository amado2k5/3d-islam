#!/usr/bin/env python3
"""Reproducible parametric printable model of the Sultan Ahmed (Blue) Mosque, Istanbul (1616) (stylised).

Verified architecture used (sources in research/listings/blue-mosque.md):
- A near-square prayer hall (about 64 x 72 m) with a central dome about 23.5 m across and 43 m high, four half-domes
  and four smaller corner domes in a cascade.
- A forecourt of about the same size on the north-west, ringed by a portico with small domes.
- Six minarets: four at the corners of the prayer hall with three balconies each, and two at the far corners of the
  forecourt with two balconies each.
Model axes: qibla at -y. Scale about 1.15 mm per metre.
Usage: python3 tools/generators/blue_mosque.py --out ~/private-3d/blue-mosque/gen
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *

OUT = private_out("~/private-3d/blue-mosque/gen")
COLORS = {"base": [170, 166, 158, 255], "stone": [214, 208, 196, 255], "lead": [120, 128, 138, 255]}
g = {k: [] for k in COLORS}
P = 3.0; Z = P - 0.4
def add(b_t):
    g["stone"].extend(b_t[0]); g["lead"].extend(b_t[1])
def domed(r, x, y, z, drum=1.6, rise=0.9):
    g["stone"].append(cyl(r, drum + 0.2, x, y, z - 0.2, 32))
    g["lead"].append(dome(r, x, y, z + drum - 0.2, rise=rise, sections=32))
S = 1.15
HW, HL = 64 * S, 72 * S
CW = 64 * S
Y_H, Y_C = -HL/2, CW/2 + 1
g["base"].append(blk(HW + 30, HL + CW + 16, P, 0, -2, 0))
g["stone"].append(blk(HW, HL, 18, 0, Y_H, Z))
R = 23.5 * S / 2
g["stone"].append(blk(2 * R + 4, 2 * R + 4, 30, 0, Y_H, Z))
g["stone"].append(cyl(R, 4.0, 0, Y_H, Z + 29.8, 64))
g["lead"].append(dome(R, 0, Y_H, Z + 33.6, rise=0.8, sections=64))
for k in range(4):                  # four half-domes
    a = 90 * k
    dx, dy = (R - 1.0) * math.cos(math.radians(a)), (R - 1.0) * math.sin(math.radians(a))
    g["lead"].append(half_dome(R, dx, Y_H + dy, Z + 30.6 - 0.75 * R, a, rise=0.75))
    g["stone"].append(at(blk(2 * R, R + 2, 30.8 - 0.75 * R, 0, 0, 0), dx * 1.5 + math.cos(math.radians(a)) * 0.5, Y_H + dy * 1.5 + math.sin(math.radians(a)) * 0.5, Z, rz=a + 90))
for sx in (-1, 1):
    for sy in (-1, 1):
        domed(5.0, sx * (HW/2 - 8), Y_H + sy * (HL/2 - 8), Z + 17.8)
court = subtract(blk(CW, CW, 9, 0, Y_C, Z), [blk(CW - 14, CW - 14, 20, 0, Y_C, Z + 1.6)])
g["stone"].append(court)
n = 6
for i in range(n):
    t = -CW/2 + 3.5 + i * (CW - 7) / (n - 1)
    for (x, y) in ((t, Y_C - CW/2 + 3.5), (t, Y_C + CW/2 - 3.5), (-CW/2 + 3.5, Y_C + t), (CW/2 - 3.5, Y_C + t)):
        domed(3.0, x, y, Z + 8.8, drum=0.8)
for sx in (-1, 1):
    for yy in (Y_H - HL/2 + 2, Y_H + HL/2 - 2):
        add(ottoman_minaret(sx * (HW/2 + 4), yy, Z, 82.0, (0.45, 0.6, 0.74), shaft_r=2.3, base_w=6.2))
    add(ottoman_minaret(sx * (CW/2 + 4.5), Y_C + CW/2 + 1, Z, 66.0, (0.55, 0.72), shaft_r=2.2, base_w=6.0))

finish("blue-mosque", g, COLORS, ["lead", "base", "stone"], OUT, {"minarets": 6, "half_domes": 4})
