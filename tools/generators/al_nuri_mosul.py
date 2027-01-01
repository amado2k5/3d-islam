#!/usr/bin/env python3
"""Reproducible parametric printable model of the Great Mosque of al-Nuri and the al-Hadba minaret, Mosul (rebuilt 2018-2025) (stylised).

Verified architecture used (sources in research/listings/al-nuri-mosul.md):
- Founded by Nur al-Din Zangi in 1172. The leaning brick minaret al-Hadba ("the hunchback") and the prayer hall were
  destroyed in 2017 and rebuilt with UNESCO (2018-2025), the minaret reproducing its famous lean.
- The minaret: a tall square base decorated with brick lattice panels, then a slender cylindrical shaft with bands of
  geometric brickwork, a small balcony and a domed cap. It leans noticeably to the east.
- The prayer hall has a ribbed dome over the mihrab, with a courtyard to the north.
Scale about 1.6 mm per metre. The lean is modelled at about 3 degrees; the shaft radius is 3.2 mm, printable without supports.
Usage: python3 tools/generators/al_nuri_mosul.py --out ~/private-3d/al-nuri-mosul/gen
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *

OUT = private_out("~/private-3d/al-nuri-mosul/gen")
P = 3.0; Z = P - 0.4
COLORS = {"base": [176, 166, 146, 255], "brick": [196, 160, 118, 255], "dome": [120, 150, 140, 255]}
g = {k: [] for k in COLORS}
g["base"].append(blk(150, 130, P, 0, 0, 0))
HALL_W, HALL_D = 110.0, 40.0
g["brick"].append(blk(HALL_W, HALL_D, 14, 0, -40, Z))
ring = subtract(blk(HALL_W, 66, 8, 0, 14, Z), [blk(HALL_W - 10, 58, 30, 0, 14, Z + 1.6)])
g["brick"].append(ring)
g["brick"].append(cyl(12, 6, 0, -44, Z + 13.8, 24))
g["dome"].append(dome(12, 0, -44, Z + 19.6, rise=1.05, sections=24, pointed=0.35))   # 24 facets = ribbed look
# al-Hadba: square base with lattice panels, leaning cylindrical shaft
MX, MY = -44.0, 38.0
BASE = 17.0
base = blk(BASE, BASE, 28, 0, 0, 0)
panels = [at(at(blk(BASE - 6, 1.6, 12, 0, 0, 0), 0, -BASE / 2, 12), rz=k * 90) for k in range(4)]
g["brick"].append(at(subtract(base, panels), MX, MY, Z))
shaft = union([cyl(6.4, 1.6, 0, 0, 0, 32), cyl(5.6, 52, 0, 0, 1.2, 32), cyl(6.2, 1.4, 0, 0, 20, 32), cyl(6.2, 1.4, 0, 0, 36, 32),
               cyl(6.6, 1.2, 0, 0, 52.6, 32), cyl(6.0, 0.8, 0, 0, 51.8, 32), cyl(4.0, 5.0, 0, 0, 53.6, 24)])
cap = dome(4.0, 0, 0, 58.4, rise=1.1, sections=24, pointed=0.3)
lean = trimesh.transformations.rotation_matrix(math.radians(3.0), [0, 1, 0])
for part, key in ((shaft, "brick"), (cap, "dome")):
    part.apply_transform(lean); g[key].append(at(part, MX, MY, Z + 27.6))

finish("al-nuri-mosul", g, COLORS, ["dome", "base", "brick"], OUT, {"minaret_lean_deg": 3.0})
