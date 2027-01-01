#!/usr/bin/env python3
"""Reproducible parametric printable model of the Great Mosque of Djenné, Mali (rebuilt 1907) (stylised).

Verified architecture used (sources in research/listings/djenne.md):
- The largest mud-brick building in the world, standing on a raised platform about 75 m square.
- Walls articulated by engaged buttresses (pilasters), each topped with a conical pinnacle.
- The qibla (east) facade has three massive tower-like minarets, each crowned by a pinnacle with an ostrich-egg finial.
- Rows of projecting palm-wood beams (torons) serve as permanent scaffolding for the annual replastering (Crepissage).
- A prayer hall on the east and a courtyard on the west.
Scale about 1.9 mm per metre. Torons are 1.6 mm square stubs projecting 1.5 mm; pinnacles are at least 2.4 mm across.
Usage: python3 tools/generators/djenne.py --out ~/private-3d/djenne/gen
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *

OUT = private_out("~/private-3d/djenne/gen")
P = 3.0; Z = P - 0.4
COLORS = {"base": [170, 140, 100, 255], "mud": [176, 128, 84, 255]}
g = {k: [] for k in COLORS}
g["base"].append(blk(170, 150, P, 0, 0, 0))
PL = 4.0
g["mud"].append(blk(150, 132, PL, 0, 0, Z))                       # raised platform
Z2 = Z + PL - 0.2
W, L = 110.0, 100.0                                                 # x = east-west, qibla east (+x)
H = 20.0
body = blk(W, L, H, 0, 0, Z2)
g["mud"].append(subtract(body, [blk(W * 0.42, L - 16, 40, -W/2 + W * 0.21 + 8, 0, Z2 + 8.0)]))   # west courtyard
# pilasters with pinnacles round the outside, torons between
def pilaster(x, y, h):
    g["mud"].append(blk(3.6, 3.6, h, x, y, Z2))
    g["mud"].append(frustum(1.8, 0.9, 4.0, x, y, Z2 + h - 0.2, 12))
for s in (-1, 1):
    for i in range(12):
        x = -W/2 + 4 + i * (W - 8) / 11
        pilaster(x, s * (L/2 + 1.2), H + 2.0)
    for i in range(10):
        y = -L/2 + 5 + i * (L - 10) / 9
        if s < 0:
            pilaster(-W/2 - 1.2, y, H + 2.0)
for s in (-1, 1):                                                   # torons on the long walls
    for i in range(22):
        x = -W/2 + 6 + i * (W - 12) / 21
        for hz in (6.0, 12.0, 17.0):
            g["mud"].append(blk(1.6, 1.5 + 1.0, 1.6, x, s * (L/2 + 0.75 - 0.5 + 0.5 * 0), Z2 + hz))
# qibla facade: three towers with pinnacles and egg finials, torons
for y in (-L/3, 0, L/3):
    tw, th = 14.0, 44.0 if y == 0 else 40.0
    g["mud"].append(blk(tw, tw, th, W/2 - 2, y, Z2))
    for k in (-1, 0, 1):
        g["mud"].append(frustum(2.2, 1.0, 6.0, W/2 - 2 + 4 * k * 0, y + 4.5 * k, Z2 + th - 0.2, 12))
        g["mud"].append(at(trimesh.creation.icosphere(subdivisions=2, radius=1.6), W/2 - 2, y + 4.5 * k, Z2 + th + 6.4))
    for hz in (10, 20, 30):
        for k in (-1, 1):
            g["mud"].append(blk(2.5, 1.6, 1.6, W/2 - 2 + tw/2 + 0.75, y + 3.5 * k, Z2 + hz))
    g["mud"].append(blk(2.5, 1.6, 1.6, W/2 - 2 + tw/2 + 0.75, y, Z2 + th - 8))

finish("djenne", g, COLORS, ["base", "mud"], OUT, {"towers": 3})
