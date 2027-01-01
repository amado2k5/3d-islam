#!/usr/bin/env python3
"""Reproducible parametric printable model of the Sheikh Lotfollah Mosque, Isfahan (1603-1619) (stylised).

Verified architecture used (sources in research/listings/sheikh-lotfollah.md):
- A single square domed chamber with no courtyard and no minarets.
- A shallow dome on a low drum, tiled in cream and buff (it shifts to pink in sunlight) with an arabesque net and a
  turquoise band at the drum.
- A recessed tiled entrance portal on Naqsh-e Jahan Square, off the axis of the chamber.
Scale about 2.4 mm per metre (a small building). Drum windows are shown as a band.
Usage: python3 tools/generators/sheikh_lotfollah.py --out ~/private-3d/sheikh-lotfollah/gen
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *

OUT = private_out("~/private-3d/sheikh-lotfollah/gen")
P = 3.0; Z = P - 0.4
COLORS = {"base": [176, 166, 146, 255], "walls": [212, 192, 156, 255], "dome": [222, 200, 160, 255], "tile": [40, 150, 170, 255]}
g = {k: [] for k in COLORS}
g["base"].append(blk(150, 150, P, 0, 0, 0))
B = 86.0
g["walls"].append(blk(B, B, 34, 0, 6, Z))
g["walls"].append(ngon(B/2 - 4, 6, 8, 0, 6, Z + 33.8))
R = 34.0
g["tile"].append(cyl(R, 9, 0, 6, Z + 39.6, 64))
g["tile"].append(cyl(R + 0.8, 1.4, 0, 6, Z + 47.2, 64))
g["dome"].append(dome(R, 0, 6, Z + 48.4, rise=0.78, sections=64, pointed=0.12))
g["tile"].append(cyl(1.2, 5.0, 0, 6, Z + 48.4 + R * 0.9 - 1.0, 12))
g["tile"].append(at(trimesh.creation.icosphere(subdivisions=2, radius=1.8), 0, 6, Z + 48.4 + R * 0.9 + 4.6))
# entrance portal on the square (off-axis), arcaded wings
g["tile"].append(pishtaq(40, 12, 40, -16, -B/2 - 6 + 6, Z, rz=0, recess=3.0))
for s in (-1, 1):
    wing = blk(44, 8, 16, s * 46 - 10, -B/2 + 2, Z)
    g["walls"].append(subtract(wing, arcade(s * 46 - 30, s * 46 + 10, -B/2 - 2, Z + 2.0, 3.6, 9.0, 2.0, 1.0, -1, "y")))

finish("sheikh-lotfollah", g, COLORS, ["tile", "dome", "base", "walls"], OUT, {"minarets": 0, "domes": 1})
