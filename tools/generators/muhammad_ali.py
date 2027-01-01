#!/usr/bin/env python3
"""Reproducible parametric printable model of the Mosque of Muhammad Ali, Cairo Citadel (1830-1848) (stylised).

Verified architecture used (sources in research/listings/muhammad-ali.md):
- An Ottoman-style mosque: a square prayer hall with a central dome (about 21 m across, 52 m high) framed by four
  half-domes and four small corner domes.
- Two very slender pencil minarets (about 82 m) at the western corners of the prayer hall.
- A courtyard on the west surrounded by domed porticoes, with the clock tower (a gift from Louis-Philippe) on its
  west side and a domed ablution fountain in the centre.
- Faced with alabaster; it stands on the Citadel's rock terrace, shown here as a raised plinth.
Model axes: qibla at -y (south-east). Scale about 1.0 mm per metre.
Usage: python3 tools/generators/muhammad_ali.py --out ~/private-3d/muhammad-ali/gen
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *

OUT = private_out("~/private-3d/muhammad-ali/gen")
P = 3.0; Z = P - 0.4
COLORS = {"base": [176, 166, 146, 255], "stone": [226, 220, 204, 255], "lead": [120, 128, 138, 255]}
g = {k: [] for k in COLORS}
def domed(r, x, y, z, drum=1.6, rise=0.9):
    g["stone"].append(cyl(r, drum + 0.2, x, y, z - 0.2, 32)); g["lead"].append(dome(r, x, y, z + drum - 0.2, rise=rise, sections=32))
HW = 50.0; CW = 52.0
Y_H, Y_C = -HW/2 - 8, CW/2 - 6
g["base"].append(blk(HW + 40, 170, P, 0, 0, 0))
g["stone"].append(blk(HW + 30, 160, 4.0, 0, 0, Z))                 # citadel terrace
Z2 = Z + 3.8
g["stone"].append(blk(HW, HW, 20, 0, Y_H, Z2))
R = 10.5
g["stone"].append(blk(2 * R + 4, 2 * R + 4, 30, 0, Y_H, Z2))
g["stone"].append(cyl(R, 4.0, 0, Y_H, Z2 + 29.8, 48))
g["lead"].append(dome(R, 0, Y_H, Z2 + 33.6, rise=0.85, sections=48))
for k in range(4):
    a = 90 * k; c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
    g["lead"].append(half_dome(R, (R - 1) * c, Y_H + (R - 1) * s, Z2 + 30.6 - 0.75 * R, a, rise=0.75))
    g["stone"].append(at(blk(2 * R, R + 2, 30.8 - 0.75 * R, 0, 0, 0), (R - 1) * 1.5 * c + 0.5 * c, Y_H + (R - 1) * 1.5 * s + 0.5 * s, Z2, rz=a + 90))
for sx in (-1, 1):
    for sy in (-1, 1):
        domed(4.6, sx * (HW/2 - 7), Y_H + sy * (HW/2 - 7), Z2 + 19.8)
court = subtract(blk(CW, CW, 9, 0, Y_C, Z2), [blk(CW - 12, CW - 12, 20, 0, Y_C, Z2 + 1.6)])
g["stone"].append(court)
for i in range(6):
    t = -CW/2 + 3 + i * (CW - 6) / 5
    for (x, y) in ((t, Y_C + CW/2 - 3), (-CW/2 + 3, Y_C + t), (CW/2 - 3, Y_C + t)):
        domed(2.6, x, y, Z2 + 8.8, drum=0.8)
domed(5.0, 0, Y_C, Z2 + 1.4, drum=6.0)                             # ablution fountain
g["stone"].append(blk(7, 7, 22, 0, Y_C + CW/2 + 2, Z2))           # clock tower
g["lead"].append(dome(3.4, 0, Y_C + CW/2 + 2, Z2 + 21.8, rise=1.2, sections=16, pointed=0.3))
for sx in (-1, 1):
    b, t = ottoman_minaret(sx * (HW/2 + 3), Y_H + HW/2 + 1, Z2, 118.0, (0.5, 0.68), shaft_r=2.2, base_w=6.0)
    g["stone"] += b; g["lead"] += t

finish("muhammad-ali", g, COLORS, ["lead", "base", "stone"], OUT, {"minarets": 2, "half_domes": 4})
