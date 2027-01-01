#!/usr/bin/env python3
"""Reproducible parametric printable model of the Shah (Imam) Mosque, Isfahan (1611-1629) (stylised).

Verified architecture used (sources in research/listings/imam-mosque-isfahan.md):
- The entrance portal (pishtaq) faces Naqsh-e Jahan Square and is flanked by two minarets. The mosque behind it is
  turned 45 degrees so that it faces the qibla; here the portal block is turned the same way.
- A four-iwan courtyard ringed by two-storey arcades.
- Behind the qibla iwan, a turquoise-tiled bulbous double dome on a high drum (about 52 m), with two minarets
  flanking the qibla iwan.
Model axes: qibla at -y. Scale about 0.95 mm per metre. Arches 3.0 mm wide; minarets 2.6 mm radius.
Usage: python3 tools/generators/imam_mosque_isfahan.py --out ~/private-3d/imam-mosque-isfahan/gen
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *

OUT = private_out("~/private-3d/imam-mosque-isfahan/gen")
P = 3.0; Z = P - 0.4
COLORS = {"base": [176, 166, 146, 255], "walls": [214, 196, 160, 255], "tile": [40, 150, 170, 255]}
g = {k: [] for k in COLORS}
W, L = 130.0, 150.0
g["base"].append(blk(W + 14, 170, P, 0, 0, 0))
H1 = 14.0
C = 74.0
body = blk(W, L - 30, H1, 0, -8, Z)
cut = [blk(C, C, 40, 0, 4, Z + 1.6)]
for s in (-1, 1):
    cut += arcade(4 - C/2 + 14, 4 + C/2 - 14, s * C/2, Z + 1.6, 3.0, 5.0, 1.6, 0.8, 1, "x")
    cut += arcade(4 - C/2 + 14, 4 + C/2 - 14, s * C/2, Z + 7.6, 3.0, 5.0, 1.6, 0.8, 1, "x")
g["walls"].append(subtract(body, cut))
# four iwans facing the courtyard
g["tile"].append(pishtaq(30, 8, 26, 0, 4 - C/2 + 4, Z, rz=180))     # qibla iwan (south side, opens north)
g["tile"].append(pishtaq(22, 7, 20, 0, 4 + C/2 - 3.5, Z, rz=0))       # north iwan
for s in (-1, 1):
    g["tile"].append(pishtaq(22, 7, 20, s * (C/2 - 3.5), 4, Z, rz=-90 * s))
# domed sanctuary behind the qibla iwan
DY = 4 - C/2 - 20
g["walls"].append(blk(40, 34, H1 + 6, 0, DY, Z))
g["tile"].append(cyl(15, 14, 0, DY, Z + H1 + 5.8, 48))
g["tile"].append(onion_dome(15, 0, DY, Z + H1 + 19.6, bulge=1.12, height=30, sections=48))
g["tile"].append(cyl(0.9, 5.0, 0, DY, Z + H1 + 19.6 + 29.0, 12))
for s in (-1, 1):                                                         # qibla iwan minarets
    b, t = minaret(s * 17, 4 - C/2 + 3, Z, tiers=(0.82,), base_w=6.0, shaft_r=2.6, height=62.0)
    g["walls"] += b; g["tile"] += t
# entrance portal block on the square, turned 45 degrees, with its two minarets
PY = 4 + C/2 + 20
g["tile"].append(pishtaq(34, 12, 30, 0, PY + 8, Z, rz=180))
g["walls"].append(blk(24, 20, H1, 0, PY - 6, Z))
for s in (-1, 1):
    b, t = minaret(s * 19, PY + 12, Z, tiers=(0.82,), base_w=6.0, shaft_r=2.6, height=54.0)
    g["walls"] += b; g["tile"] += t

finish("imam-mosque-isfahan", g, COLORS, ["tile", "base", "walls"], OUT, {"iwans": 4, "minarets": 4, "main_dome": 1})
