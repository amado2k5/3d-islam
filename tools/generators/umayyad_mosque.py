#!/usr/bin/env python3
"""Reproducible parametric printable model of the Umayyad Mosque, Damascus (stylised).

Verified architecture used (sources in research/listings/umayyad-mosque.md):
- A rectangular enclosure about 157 x 97 m. The prayer hall runs along the south (qibla) wall: three parallel
  aisles under gabled roofs, cut by a higher central transept with a gabled courtyard facade.
- The Dome of the Eagle sits over the transept on an octagonal drum.
- A large courtyard surrounded by arcades on the east, north and west.
- The Dome of the Treasury: an octagonal kiosk raised on columns in the west of the courtyard.
- Three minarets: of the Bride (north wall centre), of Jesus (south-east corner, the tallest, about 77 m) and of
  Qaytbay (south-west corner, octagonal Mamluk shaft).
Model axes: x = long axis (east +x), qibla at -y. Scale about 1.06 mm per metre. Arches 2.8 mm wide, 1.6 mm piers.
Usage: python3 tools/generators/umayyad_mosque.py --out ~/private-3d/umayyad-mosque/gen
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *

OUT = private_out("~/private-3d/umayyad-mosque/gen")
COLORS = {"base": [170, 164, 150, 255], "stone": [226, 214, 190, 255], "roof": [120, 126, 132, 255]}
g = {k: [] for k in COLORS}
S = 1.04; P = 3.0; Z = P - 0.4
L, W = 157 * S, 97 * S
WALL_H = 12.0
g["base"].append(blk(L + 6, W + 8, P, 0, 0, 0))
HD = 38 * S                                         # prayer hall depth
CY0, CY1, CX = -W/2 + HD, W/2 - 7 * S, L/2 - 7 * S  # courtyard
enclosure = blk(L, W, WALL_H, 0, 0, Z)
g["stone"].append(subtract(enclosure, [blk(2 * CX, CY1 - CY0, 40, 0, (CY0 + CY1) / 2, Z + 1.6)]))
# arcades facing the courtyard (E, N, W) and the prayer-hall facade
arc = []
for s in (-1, 1):
    arc += arcade(CY0 + 3, CY1 - 3, s * CX, Z + 1.6, 2.8, 6.4, 1.6, 0.8, 1, "x")
arc += arcade(-CX + 3, CX - 3, CY1, Z + 1.6, 2.8, 6.4, 1.6, 0.8, 1, "y")
arc += arcade(-CX + 3, -12, CY0, Z + 1.6, 2.8, 6.4, 1.6, 0.8, 1, "y") + arcade(12, CX - 3, CY0, Z + 1.6, 2.8, 6.4, 1.6, 0.8, 1, "y")
g["stone"][-1] = subtract(g["stone"][-1], arc)
# three gabled aisle roofs parallel to the qibla wall (ridges along x)
aw = HD / 3
for i in range(3):
    gy = -W/2 + aw * (i + 0.5)
    r = gable(aw, L - 0.4, 4.0, 0, -L/2 + 0.2, 0)
    r = at(r, rz=90)                                 # ridge along x
    g["roof"].append(at(r, 0, gy, Z + WALL_H - 0.2))
# transept: higher block across the aisles, gable ridge along y, courtyard gable facade
TW = 16 * S
g["stone"].append(blk(TW, HD + 2, WALL_H + 6.0, 0, -W/2 + HD/2 + 1, Z))
g["roof"].append(gable(TW, HD + 2, 5.0, 0, -W/2, Z + WALL_H + 5.8))
g["stone"].append(subtract(blk(TW + 4, 2.4, WALL_H + 10.0, 0, CY0 + 1.0, Z),
                           [at(arch_cutter(7.0, WALL_H + 3, 2.0, "y"), 0, CY0 + 2.2, Z + 1.6)]))
# Dome of the Eagle on an octagonal drum
DY = -W/2 + HD/2
g["stone"].append(ngon(9.0, 7.0, 8, 0, DY, Z + WALL_H + 5.0))
g["roof"].append(dome(9.4, 0, DY, Z + WALL_H + 11.8, rise=1.05, sections=48, pointed=0.12))
TOP = Z + WALL_H + 11.8 + 9.4 * 1.17
g["roof"].append(cyl(0.9, 4.0, 0, DY, TOP - 1.0, 12))
g["roof"].append(at(trimesh.creation.icosphere(subdivisions=2, radius=1.3), 0, DY, TOP + 3.0))
# Dome of the Treasury: octagonal kiosk on a solid chamfered pedestal (columns too thin to print at this scale)
TX, TY = -CX + 22, (CY0 + CY1) / 2
g["stone"].append(frustum(2.6, 4.4, 4.0, TX, TY, Z + 1.4, 8))
g["stone"].append(ngon(4.0, 3.0, 8, TX, TY, Z + 5.2))
g["roof"].append(dome(3.6, TX, TY, Z + 8.0, rise=0.9, sections=24))
# minarets
def tower(x, y, base_w, base_h):
    g["stone"].append(blk(base_w, base_w, base_h, x, y, Z))
    return Z + base_h
z = tower(0, W/2 - 3.5, 7.0, 24.0)                                           # Bride: square tower + lantern
g["stone"].append(blk(5.4, 5.4, 6.0, 0, W/2 - 3.5, z - 0.2))
g["stone"] += merlons(-3.5, 3.5, W/2 - 0.8, z - 0.2, 1.4) + merlons(-3.5, 3.5, W/2 - 6.2, z - 0.2, 1.4)
b, t = minaret(0, W/2 - 3.5, z + 5.6, tiers=(0.55,), base_w=4.4, shaft_r=1.8, height=14.0)
g["stone"] += b; g["roof"] += t
z = tower(L/2 - 4, -W/2 + 4, 8.0, 30.0)                                      # Jesus: tall square shaft + pencil spire
b, t = minaret(L/2 - 4, -W/2 + 4, z - 0.4, tiers=(0.35, 0.6), base_w=6.4, shaft_r=2.6, height=48.0)
g["stone"] += b; g["roof"] += t
z = tower(-L/2 + 4, -W/2 + 4, 7.0, 14.0)                                     # Qaytbay: octagonal Mamluk shaft
b, t = minaret(-L/2 + 4, -W/2 + 4, z - 0.4, tiers=(0.3, 0.55, 0.78), base_w=6.0, shaft_r=2.6, height=46.0)
g["stone"] += b; g["roof"] += t

finish("umayyad-mosque", g, COLORS, ["roof", "base", "stone"], OUT, {"minarets": 3, "dome_of_the_eagle": 1, "treasury_kiosk": 1})
