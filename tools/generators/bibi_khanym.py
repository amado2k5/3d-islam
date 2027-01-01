#!/usr/bin/env python3
"""Reproducible parametric printable model of the Bibi-Khanym Mosque, Samarkand (1399-1404, restored) (stylised).

Verified architecture used (sources in research/listings/bibi-khanym.md):
- A rectangular courtyard complex about 167 x 109 m.
- A colossal entrance portal on the east, flanked by two minarets.
- The main sanctuary on the west, with a huge iwan and a turquoise ribbed dome on a tall drum (about 40 m).
- Two smaller domed mosques face each other across the courtyard on the north and south, and there are four corner
  minarets.
- Glazed-brick decoration; the building was heavily restored in the Soviet and post-Soviet periods, and the model
  shows the restored form.
Model axes: x = east (+x), qibla west. Scale about 0.95 mm per metre. The dome's 24 ribs are shown as facets.
Usage: python3 tools/generators/bibi_khanym.py --out ~/private-3d/bibi-khanym/gen
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *

OUT = private_out("~/private-3d/bibi-khanym/gen")
P = 3.0; Z = P - 0.4
COLORS = {"base": [176, 166, 146, 255], "brick": [196, 160, 118, 255], "tile": [40, 150, 170, 255]}
g = {k: [] for k in COLORS}
S = 0.95
L, W = 167 * S, 109 * S
g["base"].append(blk(L + 8, W + 10, P, 0, 0, 0))
ring = subtract(blk(L, W, 10, 0, 0, Z), [blk(L - 16, W - 16, 30, 0, 0, Z + 1.6)])
cut = []
for s in (-1, 1):
    cut += arcade(-L/2 + 14, L/2 - 14, s * (W/2 - 8), Z + 1.6, 3.0, 6.0, 1.8, 0.8, 1, "y")
g["brick"].append(subtract(ring, cut))
# main sanctuary (west): iwan + ribbed dome on tall drum
SX = -L/2 + 18
g["brick"].append(blk(36, 44, 26, SX, 0, Z))
g["tile"].append(pishtaq(40, 10, 40, SX + 20, 0, Z, rz=90, recess=3.0))
g["tile"].append(cyl(17, 16, SX - 4, 0, Z + 25.8, 24))
g["tile"].append(onion_dome(17, SX - 4, 0, Z + 41.6, bulge=1.1, height=32, sections=24))
g["tile"].append(cyl(1.0, 5.0, SX - 4, 0, Z + 41.6 + 31.0, 12))
# side mosques (north and south)
for s in (-1, 1):
    y = s * (W/2 - 10)
    g["brick"].append(blk(24, 20, 18, 0, y, Z))
    g["tile"].append(pishtaq(22, 6, 24, 0, y - s * 10, Z, rz=0 if s > 0 else 180))
    g["tile"].append(cyl(8.5, 6, 0, y + s * 2, Z + 17.8, 24))
    g["tile"].append(onion_dome(8.5, 0, y + s * 2, Z + 23.6, bulge=1.1, height=16, sections=24))
# east portal with two minarets
g["brick"].append(pishtaq(44, 14, 44, L/2 - 4, 0, Z, rz=-90, recess=3.0))
for s in (-1, 1):
    b, t = minaret(L/2 - 4, s * 25, Z, tiers=(0.85,), base_w=7.0, shaft_r=3.0, height=56.0, sections=16)
    g["brick"] += b; g["tile"] += t
for sx in (-1, 1):
    for sy in (-1, 1):
        b, t = minaret(sx * (L/2 - 3), sy * (W/2 - 3), Z, tiers=(0.85,), base_w=6.6, shaft_r=2.8, height=36.0, sections=16)
        g["brick"] += b; g["tile"] += t

finish("bibi-khanym", g, COLORS, ["tile", "base", "brick"], OUT, {"domes": 3, "minarets": 6})
