#!/usr/bin/env python3
"""Reproducible parametric printable model of al-Azhar Mosque, Cairo (stylised).

Verified architecture used (sources in research/listings/al-azhar.md):
- The Fatimid core (970-972) is a courtyard (sahn) surrounded by keel-arched arcades, with the prayer hall on the
  south-east (qibla) side and a dome in front of the mihrab.
- The prayer hall was extended by Abd al-Rahman Katkhuda (18th century).
- Five minarets: Aqbugha (1340), Qaytbay (1469) and al-Ghuri (1510, square shaft with a distinctive double finial)
  near the western gates, and two from the Katkhuda period.
- Several madrasa domes along the north-west facade, and crenellated parapets.
Model axes: qibla at -y. Minaret positions are stylised. Scale about 1.3 mm per metre. Arches 2.8 mm, merlons 1.4 mm.
Usage: python3 tools/generators/al_azhar.py --out ~/private-3d/al-azhar/gen
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *

OUT = private_out("~/private-3d/al-azhar/gen")
COLORS = {"base": [176, 166, 146, 255], "stone": [222, 200, 160, 255], "tips": [200, 200, 204, 255]}
g = {k: [] for k in COLORS}
P = 3.0; Z = P - 0.4
W, L = 118.0, 160.0
H = 11.0
g["base"].append(blk(W + 8, L + 6, P, 0, 0, 0))
CW, CL, CY = 62.0, 54.0, 24.0
body = blk(W, L, H, 0, 0, Z)
cut = [blk(CW, CL, 30, 0, CY, Z + 1.6)]
for s in (-1, 1):
    cut += arcade(CY - CL/2 + 3, CY + CL/2 - 3, s * CW/2, Z + 1.6, 2.8, 6.6, 1.6, 0.8, 1, "x")
    cut += arcade(-CW/2 + 3, CW/2 - 3, CY + s * CL/2, Z + 1.6, 2.8, 6.6, 1.6, 0.8, 1, "y")
g["stone"].append(subtract(body, cut))
for s in (-1, 1):
    g["stone"] += merlons(-W/2 + 1, W/2 - 1, s * (L/2 - 0.7), Z + H - 0.2, 1.4)
    g["stone"] += merlons(-L/2 + 1, L/2 - 1, s * (W/2 - 0.7), Z + H - 0.2, 1.4, along="y")
# raised axial nave of the prayer hall + Fatimid mihrab dome; Katkhuda extension dome
g["stone"].append(blk(14, CY - CL/2 + L/2, H + 3.0, 0, (-L/2 + CY - CL/2) / 2, Z))
for (yy, r) in ((-L/2 + 14, 7.0), (CY - CL/2 - 30, 5.6)):
    g["stone"].append(blk(2 * r + 2, 2 * r + 2, H + 5.0, 0, yy, Z))
    g["stone"].append(ngon(r, 3.0, 8, 0, yy, Z + H + 4.8))
    g["stone"].append(dome(r, 0, yy, Z + H + 7.6, rise=1.0, sections=32, pointed=0.25))
# madrasa domes on the north-west side
for x in (-40, 40):
    g["stone"].append(blk(14, 14, H + 3.0, x, L/2 - 9, Z))
    g["stone"].append(cyl(5.6, 2.6, x, L/2 - 9, Z + H + 2.8, 32))
    g["stone"].append(dome(5.6, x, L/2 - 9, Z + H + 5.2, rise=1.0, sections=32, pointed=0.25))
# five minarets
def mamluk(x, y, h, twin=False):
    b, t = minaret(x, y, Z, tiers=(0.42, 0.66, 0.84), base_w=6.2, shaft_r=2.5, height=h)
    g["stone"].extend(b)
    if not twin:
        g["tips"].extend(t); return
    # al-Ghuri: square upper stage carrying two finial lanterns side by side
    zt = Z + h * 0.86
    g["stone"].append(blk(6.0, 3.4, 3.0, x, y, zt - 0.4))
    for dx in (-1.6, 1.6):
        g["tips"].append(cyl(1.3, 3.2, x + dx, y, zt + 2.4, 12))
        g["tips"].append(at(cone(radius=1.3, height=2.4, sections=12), x + dx, y, zt + 5.4))
mamluk(-24, L/2 - 4, 46.0)            # Qaytbay
mamluk(-10, L/2 - 4, 48.0, twin=True) # al-Ghuri (double finial)
mamluk(-W/2 + 5, 30, 40.0)            # Aqbugha
mamluk(W/2 - 5, -40, 38.0)            # Katkhuda
mamluk(-W/2 + 5, -50, 38.0)           # Katkhuda

finish("al-azhar", g, COLORS, ["tips", "base", "stone"], OUT, {"minarets": 5, "domes": 4})
