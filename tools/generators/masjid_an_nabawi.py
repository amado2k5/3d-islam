#!/usr/bin/env python3
"""Reproducible parametric printable model of Al-Masjid an-Nabawi, Madinah (stylised; vertical x1.5 for roofs).

Verified architecture used (sources in research/listings/masjid-an-nabawi.md):
- Qibla is to the south. The Green Dome stands over the Prophet's chamber at the SE corner of the old (Ottoman) block,
  with a smaller silver dome near the mihrab.
- The King Fahd expansion wraps the old block on its west, north and east sides. It has 27 sliding domes on
  square bases 18 m each side.
- 10 minarets: 6 Fahd-era ones about 104 m tall (4 at the expansion corners, 2 at the King Fahd Gate, north side)
  and 4 older ones (Bab al-Salam, al-Ra'isiyya by the Green Dome, and the 1955 pair at the north of the old block).
- Two open courtyards between the Ottoman prayer hall and the first Saudi expansion; arcaded facades.
Scale: about 0.4 mm per metre, so 170 mm is the long side. Features: arches 2.4 mm wide with 1.4 mm piers, cut 0.8 mm deep;
minaret shafts 2 mm radius (2.2 mm for Fahd ones); finials 1.8 mm across.
Usage: python3 tools/generators/masjid_an_nabawi.py --out ~/private-3d/masjid-an-nabawi/gen
Then:  python3 tools/local_repair.py ~/private-3d/masjid-an-nabawi/gen/masjid-an-nabawi.stl --id masjid-an-nabawi --out ~/private-3d
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *

OUT = private_out("~/private-3d/masjid-an-nabawi/gen")
COLORS = {"base": [120, 122, 128, 255], "building": [232, 224, 206, 255], "green": [30, 120, 70, 255], "metal": [216, 178, 92, 255]}
g = {k: [] for k in COLORS}
P = 3.0                      # plinth height
Z = P - 0.4                  # features sink 0.4 mm into the plinth -> one connected solid
W, L = 108.0, 164.0          # building footprint (x = west-east, y = south-north)
ROOF = 8.0
g["base"].append(blk(W + 6, L + 6, P, 0, 0, 0))

# Fahd expansion mass (whole footprint) with arcaded outer facades
mass = blk(W, L, ROOF, 0, 0, Z)
cut = []
cut += arcade(-W/2 + 4, W/2 - 4, -L/2, Z + 1.0, 2.4, 5.0, 1.4, 0.8, -1, "y")
cut += arcade(-W/2 + 4, W/2 - 4, L/2, Z + 1.0, 2.4, 5.0, 1.4, 0.8, 1, "y")
cut += arcade(-L/2 + 4, L/2 - 4, -W/2, Z + 1.0, 2.4, 5.0, 1.4, 0.8, -1, "x")
cut += arcade(-L/2 + 4, L/2 - 4, W/2, Z + 1.0, 2.4, 5.0, 1.4, 0.8, 1, "x")
# two open courtyards in the old block (cut down to 2 mm above the plinth: the courtyard floor)
cut.append(blk(19, 24, 20, -12.5, -27, Z + 2.0))
cut.append(blk(19, 24, 20, 12.5, -27, Z + 2.0))
g["building"].append(subtract(mass, cut))
# old (Ottoman + first Saudi) block raised parapet ring, south centre
OB = dict(x0=-30, x1=30, y0=-L/2, y1=-8)
g["building"].append(blk(60, 1.6, 1.4, 0, -8.8, Z + ROOF - 0.2))
g["building"].append(blk(1.6, 74, 1.4, -29.2, -45, Z + ROOF - 0.2))
g["building"].append(blk(1.6, 74, 1.4, 29.2, -45, Z + ROOF - 0.2))

# 27 sliding domes (square 18 m bases = 7.2 mm) on the Fahd wings: 9 west, 9 east, 9 north (3x3)
domes = [(-42, y) for y in range(-64, 73, 17)] + [(42, y) for y in range(-64, 73, 17)]
domes += [(x, y) for x in (-17, 0, 17) for y in (20, 42, 64)]
assert len(domes) == 27
for (x, y) in domes:
    g["building"].append(blk(7.2, 7.2, 1.0, x, y, Z + ROOF - 0.2))
    g["building"].append(dome(3.2, x, y, Z + ROOF + 0.6, rise=0.75, sections=24))
# Green Dome (16 ribs = faceted revolve) on drum, gold finial; silver dome near the mihrab
GX, GY = 20.0, -72.0
g["building"].append(blk(11, 11, 2.0, GX, GY, Z + ROOF - 0.2))
g["green"].append(dome(4.6, GX, GY, Z + ROOF + 1.6, rise=1.05, drum=2.2, sections=16, pointed=0.35))
g["metal"].append(cyl(0.9, 3.2, GX, GY, Z + ROOF + 1.6 + 2.2 + 4.6 * 1.4 - 0.6, 12))
g["metal"].append(at(trimesh.creation.icosphere(subdivisions=2, radius=1.3), GX, GY, Z + ROOF + 1.6 + 2.2 + 4.6 * 1.4 + 2.6))
g["building"].append(dome(3.6, 0, -74, Z + ROOF - 0.2, rise=0.9, drum=1.6, sections=24))

# 10 minarets
fahd = [(-W/2 + 2, -L/2 + 2), (W/2 - 2, -L/2 + 2), (-W/2 + 2, L/2 - 2), (W/2 - 2, L/2 - 2), (-8, L/2 - 2), (8, L/2 - 2)]
old = [(-27, -L/2 + 3, 28.0), (27, -L/2 + 3, 30.0), (-27, -10, 30.0), (27, -10, 30.0)]
for (x, y) in fahd:
    b, t = minaret(x, y, Z, tiers=(0.42, 0.62, 0.80), base_w=5.6, shaft_r=2.2, height=44.0)
    g["building"] += b; g["metal"] += t
for (x, y, h) in old:
    b, t = minaret(x, y, Z, tiers=(0.55, 0.78), base_w=4.6, shaft_r=2.0, height=h)
    g["building"] += b; g["metal"] += t

finish("masjid-an-nabawi", g, COLORS, ["metal", "green", "base", "building"], OUT,
       {"minarets": len(fahd) + len(old), "sliding_domes": len(domes), "green_dome": 1, "courtyards": 2})
