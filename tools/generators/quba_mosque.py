#!/usr/bin/env python3
"""Reproducible parametric printable model of Quba Mosque, Madinah (El-Wakil, 1986; stylised).

Verified architecture used (sources in research/listings/quba-mosque.md):
- A rectangular prayer hall raised on a second-storey platform, arranged around a central courtyard.
- On the south (qibla) side of the courtyard, a hall of 6 large domes resting on clustered columns.
- A portico two bays deep on the east and west of the courtyard; a one-bay portico on the north, separating it
  from the women's prayer area. 56 domes in total (6 large + 50 small).
- 4 minarets at the corners: square bases and octagonal shafts that become round near the top. White walls with a
  crenellated parapet and arched openings.
Scale: 170 mm is the long side. Features: merlons 1.6 mm, arches 2.6 mm wide with 1.6 mm piers cut 0.8 mm deep,
minaret shaft radius 2.4 mm, finials 1.8 mm.
Usage: python3 tools/generators/quba_mosque.py --out ~/private-3d/quba-mosque/gen
Then:  python3 tools/local_repair.py ~/private-3d/quba-mosque/gen/quba-mosque.stl --id quba-mosque --out ~/private-3d
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *

OUT = private_out("~/private-3d/quba-mosque/gen")
COLORS = {"base": [120, 122, 128, 255], "building": [244, 242, 236, 255], "metal": [196, 200, 206, 255]}
g = {k: [] for k in COLORS}
P = 3.0; Z = P - 0.4
W, L = 100.0, 160.0
G1, G2 = 7.0, 6.0             # ground storey (platform) and upper storey heights
g["base"].append(blk(W + 10, L + 10, P, 0, 0, 0))

ground = blk(W, L, G1, 0, 0, Z)
cut = []
for yf in (-L/2, L/2):
    cut += arcade(-W/2 + 5, W/2 - 5, yf, Z + 1.0, 2.6, 4.6, 1.6, 0.8, 1, "y")
for xf in (-W/2, W/2):
    cut += arcade(-L/2 + 5, L/2 - 5, xf, Z + 1.0, 2.6, 4.6, 1.6, 0.8, 1, "x")
g["building"].append(subtract(ground, cut))

# upper storey: everything except the courtyard; courtyard floor = platform top
CX, CY0, CY1 = 26.0, -12.0, 52.0
upper = blk(W, L, G2, 0, 0, Z + G1 - 0.2)
ucut = [blk(2 * CX, CY1 - CY0, 20, 0, (CY0 + CY1) / 2, Z + G1)]
for yf in (-L/2, L/2):
    ucut += arcade(-W/2 + 5, W/2 - 5, yf, Z + G1 + 0.6, 2.6, 4.2, 1.6, 0.8, 1, "y")
for xf in (-W/2, W/2):
    ucut += arcade(-L/2 + 5, L/2 - 5, xf, Z + G1 + 0.6, 2.6, 4.2, 1.6, 0.8, 1, "x")
g["building"].append(subtract(upper, ucut))
TOP = Z + G1 + G2 - 0.2
# crenellated parapet: merlons 1.6 x 1.6 x 1.6 every 3.2 mm on a 1.6 mm wall
for s in (-1, 1):
    g["building"].append(blk(W, 1.6, 0.8, 0, s * (L/2 - 0.8), TOP - 0.2))
    g["building"].append(blk(1.6, L, 0.8, s * (W/2 - 0.8), 0, TOP - 0.2))
    for i in range(int(W // 3.2)):
        g["building"].append(blk(1.6, 1.6, 1.8, -W/2 + 1.6 + i * 3.2, s * (L/2 - 0.8), TOP + 0.4))
    for i in range(int(L // 3.2)):
        g["building"].append(blk(1.6, 1.6, 1.8, s * (W/2 - 0.8), -L/2 + 1.6 + i * 3.2, TOP + 0.4))

# 6 large domes over the qibla hall (2 rows of 3); drums with a moulded band
large = [(x, y) for x in (-30, 0, 30) for y in (-62, -34)]
for (x, y) in large:
    r = 11.0 if (x, y) == (0, -62) else 9.5
    g["building"].append(cyl(r, 3.0, x, y, TOP - 0.2, 32))
    g["building"].append(cyl(r + 0.8, 1.2, x, y, TOP - 0.2, 32))      # drum band (windows omitted: they made sub-0.8 mm slivers)
    g["building"].append(dome(r, x, y, TOP + 2.6, rise=0.95, sections=40))
# 50 small domes: E/W porticoes 2 bays x 9, north portico 1 x 7, women's area 1 x 7
small = [(sx * x, y) for sx in (-1, 1) for x in (32, 42) for y in range(-8, 57, 8)]
small += [(x, 60) for x in range(-24, 25, 8)] + [(x, 70) for x in range(-24, 25, 8)]
assert len(small) == 50, len(small)
for (x, y) in small:
    g["building"].append(dome(3.2, x, y, TOP - 0.2, rise=0.9, drum=0.8, sections=24))

# 4 corner minarets
mins = [(sx * (W/2 - 1), sy * (L/2 - 1)) for sx in (-1, 1) for sy in (-1, 1)]
for (x, y) in mins:
    b, t = minaret(x, y, Z, tiers=(0.55, 0.78), base_w=6.0, shaft_r=2.4, height=60.0)
    g["building"] += b; g["metal"] += t

finish("quba-mosque", g, COLORS, ["metal", "base", "building"], OUT,
       {"minarets": len(mins), "large_domes": len(large), "small_domes": len(small), "domes_total": len(large) + len(small)})
