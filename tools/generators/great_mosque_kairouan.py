#!/usr/bin/env python3
"""Reproducible parametric printable model of the Great Mosque of Kairouan (Mosque of Uqba), Tunisia (stylised).

Verified architecture used (sources in research/listings/great-mosque-kairouan.md):
- An irregular rectangle about 127 x 77 m with massive buttressed outer walls.
- A large courtyard surrounded by porticoes; the hypostyle prayer hall is on the south-east (qibla) side.
- Two ribbed domes on the axial nave: one over the mihrab bay and one at the nave entrance from the courtyard.
- A square minaret about 31.5 m tall on the side opposite the qibla, in three receding stages; the top stage is
  crowned by a small ribbed dome.
Model axes: y = long axis, qibla at -y. Scale: 170 / 135 mm per metre (about 1.26). Buttresses 2.4 mm, merlons 1.6 mm.
Usage: python3 tools/generators/great_mosque_kairouan.py --out ~/private-3d/great-mosque-kairouan/gen
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *

OUT = private_out("~/private-3d/great-mosque-kairouan/gen")
COLORS = {"base": [176, 160, 130, 255], "stone": [222, 196, 150, 255]}
g = {k: [] for k in COLORS}
S = 1.26; P = 3.0; Z = P - 0.4
L, W = 127 * S, 77 * S
WALL_H, HALL_H = 9 * S, 10 * S
g["base"].append(blk(W + 8, L + 6, P, 0, 0, 0))
# outer wall block, courtyard cut out
CY0, CY1, CX = -L/2 + 50 * S, L/2 - 6 * S, W/2 - 8 * S
outer = blk(W, L, WALL_H, 0, 0, Z)
g["stone"].append(subtract(outer, [blk(2 * CX, CY1 - CY0, 40, 0, (CY0 + CY1) / 2, Z + 1.6)]))
# porticoes inside the courtyard (roofed, arcaded inner faces)
por = []
for s in (-1, 1):
    p = blk(7 * S, CY1 - CY0, WALL_H * 0.7, s * (CX - 3.5 * S), (CY0 + CY1) / 2, Z)
    por.append(subtract(p, arcade(CY0 + 3, CY1 - 3, s * (CX - 7 * S), Z + 1.6, 2.6, 4.6, 1.6, 0.8, 1, "x")))
g["stone"] += por
# prayer hall higher, with axial raised nave
g["stone"].append(blk(W, 50 * S, HALL_H, 0, -L/2 + 25 * S, Z))
g["stone"].append(subtract(blk(W - 4, 1.6, 0.1 + 7.0, 0, CY0 - 0.8, Z), arcade(-W/2 + 6, W/2 - 6, CY0, Z + 1.6, 2.6, 5.4, 1.6, 0.8, 1, "y")))
g["stone"].append(blk(10 * S, 50 * S, HALL_H + 2.5, 0, -L/2 + 25 * S, Z))
for (yy, r) in ((-L/2 + 6 * S, 5.4 * S), (CY0 - 5 * S, 4.6 * S)):
    g["stone"].append(blk(2 * r + 2, 2 * r + 2, HALL_H + 4.0, 0, yy, Z))
    g["stone"].append(cyl(r, 2.5, 0, yy, Z + HALL_H + 3.8, 24))
    g["stone"].append(dome(r, 0, yy, Z + HALL_H + 5.9, rise=0.95, sections=24))   # 24-facet = ribbed look
# buttresses along the long outer walls
for s in (-1, 1):
    for i in range(9):
        yy = -L/2 + 10 + i * (L - 20) / 8
        g["stone"].append(blk(2.4, 2.4, WALL_H - 1.0, s * (W/2 + 1.0), yy, Z))
# merlons on the outer wall
for s in (-1, 1):
    g["stone"] += merlons(-W/2 + 1, W/2 - 1, s * (L/2 - 0.8), Z + WALL_H - 0.2)
    g["stone"] += merlons(-L/2 + 1, L/2 - 1, s * (W/2 - 0.8), Z + WALL_H - 0.2, along="y")
# minaret: 3 receding square stages + small dome, centred on the far (north-west) wall
MY = L/2 - 5.5 * S
b1, b2, b3 = 10.5 * S, 8.0 * S, 5.5 * S
h1, h2, h3 = 19 * S, 5.5 * S, 4.5 * S
win = [at(at(arch_cutter(2.4, 6.0, 1.6, "y"), 0, -b1 / 2, 0), rz=k * 90) for k in range(4)]   # blind arched windows
g["stone"].append(at(subtract(blk(b1, b1, h1, 0, 0, 0), [at(c, 0, 0, h1 * 0.55) for c in win]), 0, MY, Z))
g["stone"].append(blk(b2, b2, h2 + 0.2, 0, MY, Z + h1 - 0.2))
g["stone"].append(blk(b3, b3, h3 + 0.2, 0, MY, Z + h1 + h2 - 0.2))
for (bb, zz) in ((b1, Z + h1 - 0.2), (b2, Z + h1 + h2 - 0.2)):     # merlons round each stage top
    for k in range(4):
        g["stone"] += [at(at(m, rz=k * 90), 0, MY, 0) for m in merlons(-bb/2 + 0.2, bb/2 - 0.2, bb/2 - 0.7, zz, size=1.4)]
g["stone"].append(dome(b3 * 0.42, 0, MY, Z + h1 + h2 + h3, rise=1.0, sections=24))

finish("great-mosque-kairouan", g, COLORS, ["base", "stone"], OUT, {"domes": 3, "minaret_stages": 3})
