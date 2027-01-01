#!/usr/bin/env python3
"""Reproducible parametric printable model of Hagia Sophia (Ayasofya), Istanbul (stylised).

Verified architecture used (sources in research/listings/hagia-sophia.md):
- A near-rectangular body about 82 x 73 m, with massive buttresses on the north and south sides.
- A central square bay carries the main dome (about 31 m across, about 55 m high), shallow and ringed at its base by
  40 windows (shown as a 40-facet dome and drum band). Two half-domes continue the nave to the east and west.
- Four Ottoman minarets, one near each corner (they differ in the real building; here they are stylised alike,
  with one to three balconies).
- Reddish-ochre plaster walls and lead-grey domes.
Scale about 1.45 mm per metre. Minaret shafts 2.4 mm radius.
Usage: python3 tools/generators/hagia_sophia.py --out ~/private-3d/hagia-sophia/gen
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *

OUT = private_out("~/private-3d/hagia-sophia/gen")
COLORS = {"base": [170, 166, 158, 255], "stone": [206, 148, 118, 255], "lead": [120, 128, 138, 255]}
g = {k: [] for k in COLORS}
P = 3.0; Z = P - 0.4
def add(b_t):
    g["stone"].extend(b_t[0]); g["lead"].extend(b_t[1])
def domed(r, x, y, z, drum=1.6, rise=0.9):
    g["stone"].append(cyl(r, drum + 0.2, x, y, z - 0.2, 32))
    g["lead"].append(dome(r, x, y, z + drum - 0.2, rise=rise, sections=32))
S = 1.45
W, L = 73 * S, 82 * S            # x = north-south width, y = east-west length (apse to the east, +y)
g["base"].append(blk(W + 40, L + 40, P, 0, 0, 0))
BH = 20 * S
g["stone"].append(blk(W, L, BH, 0, 0, Z))
for s in (-1, 1):                 # north/south buttresses
    for yy in (-L/4, L/4):
        g["stone"].append(blk(8, 14, BH + 10, s * (W/2 + 2), yy, Z))
T = 31 * S; TH = 38 * S            # dome springs at about 40 m (the earlier 29 m made the dome read as sunk into the hall)
g["stone"].append(blk(T, T, TH, 0, 0, Z))
R = T / 2
g["stone"].append(cyl(R, 3.4, 0, 0, Z + TH - 0.2, 40))
# 40 window bays shown as a 40-facet drum with a moulded band (ribs left sub-0.8 mm slivers against the dome)
g["stone"].append(cyl(R + 0.8, 1.2, 0, 0, Z + TH - 0.2, 40))
g["lead"].append(dome(R, 0, 0, Z + TH + 3.0, rise=0.6, sections=40))
for k in range(20):               # drum buttresses between the window bays (reads as the ribbed window drum)
    a = 2 * math.pi * (k + 0.5) / 20
    g["stone"].append(at(blk(2.0, 2.2, 4.4, 0, 0, 0), (R + 0.4) * math.cos(a), (R + 0.4) * math.sin(a), Z + TH - 0.2, rz=math.degrees(a)))
for s in (-1, 1):                 # half-domes east and west
    g["stone"].append(blk(T, R, TH - 0.62 * R + 1.2, 0, s * (R + R / 2), Z))   # half-domes top out at the drum, below the main dome
    g["lead"].append(half_dome(R, 0, s * (T / 2 - 1.0), Z + TH + 1.0 - 0.62 * R, 90 * s, rise=0.62))
# minarets near the four corners
for (sx, sy, h, nb) in ((-1, 1, 88.0, (0.55, 0.7)), (1, 1, 86.0, (0.6,)), (-1, -1, 84.0, (0.5, 0.62, 0.74)), (1, -1, 84.0, (0.5, 0.62, 0.74))):
    add(ottoman_minaret(sx * (W/2 + 9), sy * (L/2 + 6), Z, h, nb, shaft_r=2.4, base_w=7.0))

finish("hagia-sophia", g, COLORS, ["lead", "base", "stone"], OUT, {"minarets": 4, "half_domes": 2, "dome_facets": 40})
