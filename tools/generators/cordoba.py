#!/usr/bin/env python3
"""Reproducible parametric printable model of the Mosque-Cathedral of Córdoba, Spain (stylised).

Verified architecture used (sources in research/listings/cordoba.md):
- A walled rectangle about 179 x 134 m with buttressed walls and stepped merlons. The Courtyard of the Orange Trees
  fills the north part; the hypostyle prayer hall fills the south.
- The prayer hall is roofed by 19 parallel gabled roofs running north-south, perpendicular to the qibla wall.
- A 16th-century Renaissance cathedral (transept and choir) rises out of the middle of the hall, higher, with a
  cruciform plan and a central dome or lantern.
- The bell tower (encasing the 10th-century minaret of Abd al-Rahman III) stands on the north wall of the
  courtyard, about 54 m tall, in square receding stages.
Model axes: y = north. Scale about 0.92 mm per metre. Buttresses 2.4 mm, merlons 1.4 mm, roofs 2.6 mm high.
Usage: python3 tools/generators/cordoba.py --out ~/private-3d/cordoba/gen
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *

OUT = private_out("~/private-3d/cordoba/gen")
COLORS = {"base": [176, 166, 146, 255], "stone": [222, 194, 140, 255], "roof": [176, 92, 60, 255]}
g = {k: [] for k in COLORS}
S = 0.92; P = 3.0; Z = P - 0.4
L, W = 179 * S, 134 * S
WH = 9.0
g["base"].append(blk(W + 8, L + 6, P, 0, 0, 0))
CY0 = L/2 - 50 * S                                   # courtyard south edge
wall = blk(W, L, WH, 0, 0, Z)
g["stone"].append(subtract(wall, [blk(W - 4, 50 * S - 4, 30, 0, (CY0 + L/2) / 2 - 0.0, Z + 1.4)]))
# 19 parallel gabled roofs over the hall (ridges N-S)
HL = CY0 - (-L/2)
aw = (W - 2) / 19
for i in range(19):
    x = -W/2 + 1 + aw * (i + 0.5)
    g["roof"].append(gable(aw, HL - 1.0, 2.6, x, -L/2 + 0.5, Z + WH - 0.2))
# Renaissance cathedral: cruciform, higher, with a lantern dome
CX, CYc = 0, -L/2 + HL * 0.52
g["stone"].append(blk(16, 64, WH + 12, CX, CYc, Z))
g["stone"].append(blk(44, 14, WH + 10, CX, CYc + 8, Z))
g["roof"].append(gable(16, 64, 5.0, CX, CYc - 32, Z + WH + 11.8))
r = at(gable(14, 44, 4.4, 0, -22, 0), rz=90)
g["roof"].append(at(r, CX, CYc + 8, Z + WH + 9.8))
g["stone"].append(ngon(5.2, 4.0, 8, CX, CYc + 8, Z + WH + 11.8))
g["roof"].append(dome(5.4, CX, CYc + 8, Z + WH + 15.6, rise=0.9, sections=32))
# buttresses and merlons
for s in (-1, 1):
    for i in range(12):
        g["stone"].append(blk(2.4, 2.4, WH - 1.0, s * (W/2 + 1.0), -L/2 + 8 + i * (L - 16) / 11, Z))
    for i in range(9):
        g["stone"].append(blk(2.4, 2.4, WH - 1.0, -W/2 + 8 + i * (W - 16) / 8, s * (L/2 + 1.0), Z))
    g["stone"] += merlons(-W/2 + 1, W/2 - 1, s * (L/2 - 0.7), Z + WH - 0.2, 1.4)
    g["stone"] += merlons(-L/2 + 1, L/2 - 1, s * (W/2 - 0.7), Z + WH - 0.2, 1.4, along="y")
# bell tower / minaret on the north wall, in receding stages
TX, TY = -W * 0.08, L/2 - 4
stages = [(9.0, 22.0), (7.4, 10.0), (6.0, 8.0), (4.6, 6.0)]
z = Z
for (b, h) in stages:
    tw = blk(b, b, h + 0.2, 0, 0, 0)
    cuts = [at(at(arch_cutter(min(2.6, b * 0.35), min(h * 0.6, 6.0), 1.6, "y"), 0, -b / 2, h * 0.25), rz=k * 90) for k in range(4)] if h >= 8 else []
    g["stone"].append(at(subtract(tw, cuts), TX, TY, z - 0.2))
    z += h
g["stone"].append(cyl(1.0, 3.0, TX, TY, z - 0.4, 12))
g["stone"].append(at(trimesh.creation.icosphere(subdivisions=2, radius=1.5), TX, TY, z + 3.2))

finish("cordoba", g, COLORS, ["roof", "base", "stone"], OUT, {"hall_roofs": 19, "tower_stages": len(stages)})
