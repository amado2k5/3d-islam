#!/usr/bin/env python3
"""Reproducible parametric printable model of the Qarawiyyin Mosque, Fez (stylised).

Verified architecture used (sources in research/listings/al-qarawiyyin.md):
- Founded in 857/859 and mostly shaped by the Almoravid expansion (1135). A hypostyle prayer hall whose aisles run
  parallel to the qibla wall (south-east) under green-tiled gabled roofs.
- An elongated courtyard on the north-west side with two Saadian pavilions (fountain kiosks) projecting from its
  east and west ends.
- A square minaret (956) with a lantern and small dome at the top, whitewashed.
Model axes: qibla at -y. Scale about 1.9 mm per metre (the mosque is hemmed in by the medina; the outline is simplified
to a rectangle). Roof tiles are shown as gables 3 mm high; merlons 1.4 mm.
Usage: python3 tools/generators/al_qarawiyyin.py --out ~/private-3d/al-qarawiyyin/gen
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *

OUT = private_out("~/private-3d/al-qarawiyyin/gen")
COLORS = {"base": [176, 166, 146, 255], "walls": [240, 236, 226, 255], "roof": [40, 130, 90, 255]}
g = {k: [] for k in COLORS}
P = 3.0; Z = P - 0.4
W, L = 150.0, 122.0
H = 8.0
g["base"].append(blk(W + 8, L + 8, P, 0, 0, 0))
CW, CL, CY = 96.0, 30.0, L/2 - 24.0
body = blk(W, L, H, 0, 0, Z)
cut = [blk(CW, CL, 30, 0, CY, Z + 1.6)]
for s in (-1, 1):
    cut += arcade(-CW/2 + 3, CW/2 - 3, CY + s * CL/2, Z + 1.6, 2.8, 4.6, 1.6, 0.8, 1, "y")
g["walls"].append(subtract(body, cut))
# green-tiled gabled roofs: aisles parallel to the qibla wall (ridges along x) south of the courtyard
hall_y0, hall_y1 = -L/2 + 1, CY - CL/2 - 1
n = 10
aw = (hall_y1 - hall_y0) / n
for i in range(n):
    y = hall_y0 + aw * (i + 0.5)
    r = at(gable(aw, W - 2, 3.0, 0, -(W - 2) / 2, 0), rz=90)
    g["roof"].append(at(r, 0, y, Z + H - 0.2))
# roofs on the side galleries round the courtyard
for s in (-1, 1):
    gw = (W - CW) / 2 - 1
    g["roof"].append(gable(gw, CL + 2, 2.4, s * (CW/2 + gw/2 + 0.5), CY - CL/2 - 1, Z + H - 0.2))
# Saadian pavilions at the east and west ends of the courtyard
for s in (-1, 1):
    x = s * (CW/2 - 7)
    g["walls"].append(blk(12, 12, 9.0, x, CY, Z + 1.4))
    g["roof"].append(at(trimesh.creation.cone(radius=8.2, height=6.0, sections=4), x, CY, Z + 10.2, rz=45))
# minaret (square, lantern, small dome)
MX, MY = -CW/2 + 4, L/2 - 4
g["walls"].append(blk(11, 11, 34, MX, MY, Z))
g["walls"] += [at(at(m, rz=k * 90), MX, MY, 0) for k in range(4) for m in merlons(-5.3, 5.3, 4.8, Z + 33.8, 1.4)]
g["walls"].append(blk(5.2, 5.2, 7.0, MX, MY, Z + 33.8))
g["roof"].append(dome(2.6, MX, MY, Z + 40.6, rise=1.0, sections=24, pointed=0.3))
g["walls"].append(cyl(0.9, 3.0, MX, MY, Z + 40.6 + 2.6 * 1.3 - 0.6, 12))
g["walls"].append(at(trimesh.creation.icosphere(subdivisions=2, radius=1.3), MX, MY, Z + 40.6 + 2.6 * 1.3 + 2.6))

finish("al-qarawiyyin", g, COLORS, ["roof", "base", "walls"], OUT, {"hall_roofs": n, "pavilions": 2})
