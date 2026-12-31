#!/usr/bin/env python3
"""Reproducible parametric printable model of the Great Mosque of Samarra and the Malwiya minaret, Iraq (851; stylised).

Verified architecture used (sources in research/listings/great-mosque-samarra.md):
- A rectangular baked-brick enclosure about 240 x 156 m whose outer walls carry 44 semicircular towers.
- The hypostyle roof and columns no longer exist; the enclosure walls survive and the interior is open ground.
  This model shows that current state.
- The Malwiya minaret stands about 27 m north of the north wall on a square base about 33 m across. Its
  conical tower about 52 m tall is wound by an external ramp that turns anticlockwise five times, topped by a pavilion.
Scale about 0.56 mm per metre. The minaret is enlarged x1.4 relative to the enclosure so the ramp prints (stated in the listing).
Walls 2.0 mm thick, towers 3.6 mm across, ramp 2.0 mm wide and 1.4 mm thick.
Usage: python3 tools/generators/great_mosque_samarra.py --out ~/private-3d/great-mosque-samarra/gen
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *

OUT = private_out("~/private-3d/great-mosque-samarra/gen")
COLORS = {"base": [196, 178, 140, 255], "brick": [182, 140, 96, 255]}
g = {k: [] for k in COLORS}
S = 0.56; P = 3.0; Z = P - 0.4
L, W = 240 * S, 156 * S
M = 1.4                                       # minaret enlargement
MB = 33 * S * M
Y0 = -85 + 2 + L/2                            # enclosure centre so everything fits in 170 mm
g["base"].append(blk(W + 8, 170, P, 0, 0, 0))
WH, WT = 5.6, 2.0
for (sx, sy, x, y) in ((WT, L, -W/2 + WT/2, Y0 - L/2 + L/2 - 0), (WT, L, W/2 - WT/2, Y0), (W, WT, 0, Y0 - L/2 + WT/2), (W, WT, 0, Y0 + L/2 - WT/2)):
    g["brick"].append(blk(sx, sy, WH, x, Y0 if sx == WT else y, Z))
# 44 semicircular towers: 4 corners + 12 per long side + 8 per short side
towers = [(sx * W/2, Y0 + sy * L/2) for sx in (-1, 1) for sy in (-1, 1)]
towers += [(sx * W/2, Y0 - L/2 + L * (i + 1) / 13) for sx in (-1, 1) for i in range(12)]
towers += [(-W/2 + W * (i + 1) / 9, Y0 + sy * L/2) for sy in (-1, 1) for i in range(8)]
assert len(towers) == 44
for (x, y) in towers:
    g["brick"].append(cyl(1.8, WH + 0.6, x, y, Z, 24))
# Malwiya: square base, tapering core, 5 anticlockwise ramp turns, top pavilion
MX, MYc = 0, Y0 + L/2 + 27 * S + MB/2
MYc = min(MYc, 85 - MB/2 - 1)
BH = 3 * S * M + 1.0
g["brick"].append(blk(MB, MB, BH, MX, MYc, Z))
r0, r1, CH = 13.0 * S * M, 4.6 * S * M, 46 * S * M
g["brick"].append(frustum(r0, r1, CH, MX, MYc, Z + BH - 0.4, 64))
g["brick"] += helix_ramp(r0, r1, Z + BH + 1.0, CH - 2.0, 5, 2.0, 1.4, MX, MYc, seg_per_turn=40, ccw=True)
g["brick"].append(cyl(r1 * 0.9, 3.4, MX, MYc, Z + BH + CH - 0.6, 32))

finish("great-mosque-samarra", g, COLORS, ["base", "brick"], OUT, {"towers": len(towers), "ramp_turns": 5, "minaret_scale": M})
