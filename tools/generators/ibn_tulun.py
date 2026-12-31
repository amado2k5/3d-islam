#!/usr/bin/env python3
"""Reproducible parametric printable model of the Mosque of Ibn Tulun, Cairo (879; stylised).

Verified architecture used (sources in research/listings/ibn-tulun.md):
- A near-square mosque about 122 x 118 m around a courtyard about 92 m square. The arcades are five aisles deep on
  the qibla side and two deep on the other three sides.
- An outer enclosure (ziyada) on three sides, giving about 162 m overall; walls crowned by openwork cresting.
- A domed ablution fountain in the centre of the courtyard: a square base and a dome on an octagonal drum.
- The minaret stands in the north-west ziyada and is linked to the mosque by a bridge. It has a square lower stage,
  a cylindrical stage with an external spiral stair, and an octagonal top with a small dome (mabkhara).
Model axes: qibla at -y. Scale about 1.03 mm per metre. Cresting 1.6 mm, ziyada wall 2.0 mm, stair 1.6 mm wide.
Usage: python3 tools/generators/ibn_tulun.py --out ~/private-3d/ibn-tulun/gen
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *

OUT = private_out("~/private-3d/ibn-tulun/gen")
COLORS = {"base": [178, 166, 146, 255], "stone": [214, 190, 152, 255]}
g = {k: [] for k in COLORS}
S = 1.03; P = 3.0; Z = P - 0.4
OUTER = 162 * S
MW, ML = 118 * S, 122 * S                 # mosque: x width, y length
MY = -OUTER/2 + 2.0 + ML/2                # mosque flush with the qibla side (no ziyada there)
g["base"].append(blk(OUTER + 4, OUTER + 4, P, 0, 0, 0))
# ziyada walls (W, N, E) with cresting
ZH = 7.0
for (sx, sy, x, y) in ((2.0, OUTER, -OUTER/2 + 1, 0), (2.0, OUTER, OUTER/2 - 1, 0), (OUTER, 2.0, 0, OUTER/2 - 1)):
    g["stone"].append(blk(sx, sy, ZH, x, y, Z))
g["stone"] += merlons(-OUTER/2 + 2, OUTER/2 - 2, OUTER/2 - 1, Z + ZH - 0.2)
g["stone"] += merlons(-OUTER/2 + 2, OUTER/2 - 2, -OUTER/2 + 1, Z + ZH - 0.2, along="y")
g["stone"] += merlons(-OUTER/2 + 2, OUTER/2 - 2, OUTER/2 - 1, Z + ZH - 0.2, along="y")
# mosque block with courtyard; arcade faces with arches
H = 11.0
C = 92 * S
CY = MY + (ML/2 - 2 * 7 * S) - C/2        # courtyard: two aisles from the north wall
mosque = blk(MW, ML, H, 0, MY, Z)
cut = [blk(C, C, 40, 0, CY, Z + 1.6)]
for s in (-1, 1):
    cut += arcade(CY - C/2 + 3, CY + C/2 - 3, s * C/2, Z + 1.6, 3.0, 6.6, 1.6, 0.8, 1, "x")
    cut += arcade(-C/2 + 3, C/2 - 3, CY + s * C/2, Z + 1.6, 3.0, 6.6, 1.6, 0.8, 1, "y")
g["stone"].append(subtract(mosque, cut))
for s in (-1, 1):
    g["stone"] += merlons(-MW/2 + 1, MW/2 - 1, MY + s * (ML/2 - 0.8), Z + H - 0.2)
    g["stone"] += merlons(MY - ML/2 + 1, MY + ML/2 - 1, s * (MW/2 - 0.8), Z + H - 0.2, along="y")
# central fountain
g["stone"].append(blk(13 * S, 13 * S, 7.0, 0, CY, Z + 1.4))
g["stone"].append(ngon(5.2, 3.0, 8, 0, CY, Z + 8.2))
g["stone"].append(dome(5.4, 0, CY, Z + 11.0, rise=1.0, sections=32, pointed=0.15))
# minaret in the north ziyada on the axis, bridge to the mosque
MX, MNY = 0, (MY + ML/2 + OUTER/2) / 2
g["stone"].append(blk(4.0, MNY - (MY + ML/2) + 1, 8.0, 0, (MNY + MY + ML/2) / 2, Z))   # bridge (solid)
SQ, SQH = 13 * S, 18.0
g["stone"].append(blk(SQ, SQ, SQH, MX, MNY, Z))
CR, CH = 4.6, 11.0
g["stone"].append(cyl(CR, CH + 0.4, MX, MNY, Z + SQH - 0.4, 48))
g["stone"] += helix_ramp(CR, CR, Z + SQH + 0.8, CH - 1.2, 1.5, 1.6, 1.4, MX, MNY, seg_per_turn=40)
g["stone"].append(ngon(3.0, 5.0, 8, MX, MNY, Z + SQH + CH - 0.2))
g["stone"].append(ngon(2.2, 3.0, 8, MX, MNY, Z + SQH + CH + 4.6))
g["stone"].append(dome(2.4, MX, MNY, Z + SQH + CH + 7.4, rise=1.1, sections=24, pointed=0.3))

finish("ibn-tulun", g, COLORS, ["base", "stone"], OUT, {"minaret_spiral_turns": 1.5, "fountain": 1})
