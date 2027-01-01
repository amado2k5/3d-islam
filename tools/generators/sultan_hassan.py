#!/usr/bin/env python3
"""Reproducible parametric printable model of the Mosque-Madrasa of Sultan Hassan, Cairo (1356-1363) (stylised).

Verified architecture used (sources in research/listings/sultan-hassan.md):
- A colossal stone block (about 150 x 68 m) with walls about 36 m high, crowned by a deep cornice.
- A monumental entrance portal (about 38 m) on the north side with a deep muqarnas-vaulted recess.
- Inside, a cruciform courtyard with four vaulted iwans (the qibla iwan is the largest) and a domed ablution fountain
  in the centre.
- The domed mausoleum projects on the qibla (south-east) side, flanked by two minarets; the southern one, about
  84 m, was long the tallest in Cairo.
Model axes: qibla at -y. Scale about 1.0 mm per metre (the long axis is turned to fit). Portal recess 3 mm deep.
Usage: python3 tools/generators/sultan_hassan.py --out ~/private-3d/sultan-hassan/gen
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *

OUT = private_out("~/private-3d/sultan-hassan/gen")
P = 3.0; Z = P - 0.4
COLORS = {"base": [176, 166, 146, 255], "stone": [206, 184, 146, 255], "dome": [150, 140, 126, 255]}
g = {k: [] for k in COLORS}
L, W = 150.0, 68.0
g["base"].append(blk(W + 60, L + 14, P, 0, 0, 0))
H = 36.0
C = 32.0
body = blk(W, L - 40, H, 0, 20, Z)
cuts = [blk(C, C, 60, 0, 20, Z + 2.0)]
cuts.append(blk(C - 12, 14, 60, 0, 20 - C/2 - 7 + 0.5, Z + 8.0))   # qibla iwan (largest)
cuts.append(blk(C - 16, 10, 60, 0, 20 + C/2 + 5 - 0.5, Z + 12.0))
for s in (-1, 1):
    cuts.append(blk(10, C - 16, 60, s * (C/2 + 5 - 0.5), 20, Z + 12.0))
g["stone"].append(subtract(body, cuts))
g["stone"].append(blk(W + 1.6, L - 38.4, 2.0, 0, 20, Z + H - 0.4))   # cornice band
domed_z = Z + 2.0
g["stone"].append(blk(8, 8, 6, 0, 20, domed_z - 0.2))
g["dome"].append(dome(4.0, 0, 20, domed_z + 5.6, rise=1.2, sections=24, pointed=0.3))
# entrance portal on the north side
PX = -W/2 + 14
g["stone"].append(pishtaq(20, 10, 42, PX, 20 + (L - 40) / 2 + 3, Z, rz=180, recess=3.0))
# mausoleum on the qibla side with its dome, flanked by two minarets
MY = 20 - (L - 40) / 2 - 16
g["stone"].append(blk(34, 34, 34, 0, MY, Z))
g["stone"].append(ngon(15, 6, 8, 0, MY, Z + 33.8))
g["dome"].append(cyl(14, 4, 0, MY, Z + 39.6, 48))
g["dome"].append(dome(14, 0, MY, Z + 43.4, rise=1.15, sections=48, pointed=0.35))
for (sx, h) in ((-1, 84.0), (1, 60.0)):
    b, t = minaret(sx * 24, MY + 8, Z, tiers=(0.42, 0.62, 0.8), base_w=8.0, shaft_r=3.0, height=h)
    g["stone"] += b; g["dome"] += t

finish("sultan-hassan", g, COLORS, ["dome", "base", "stone"], OUT, {"iwans": 4, "minarets": 2, "mausoleum_dome": 1})
