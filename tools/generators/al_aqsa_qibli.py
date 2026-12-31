#!/usr/bin/env python3
"""Reproducible parametric printable model of the al-Qibli Mosque (al-Masjid al-Aqsa congregational mosque), Jerusalem.

Verified architecture used (sources in research/listings/al-aqsa-qibli.md):
- A rectangular hypostyle hall about 80 m long (N-S) and 55 m wide, with a raised central nave under a gabled roof
  and lower aisles on each side.
- A grey (lead-sheathed) dome on a drum over the south end, in front of the mihrab.
- A north facade with a seven-arch portico (Ayyubid/Mamluk era). The central arch is the largest, under a gable.
- The Haram's four minarets stand apart from this building, so they are not part of this model.
Scale: about 2.1 mm per metre (170 mm long). Features: portico arches 9 mm wide with 3 mm piers, cut 2 mm deep;
clerestory arches 3 mm wide; finial rod 2 mm across.
Usage: python3 tools/generators/al_aqsa_qibli.py --out ~/private-3d/al-aqsa-qibli/gen
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *

OUT = private_out("~/private-3d/al-aqsa-qibli/gen")
COLORS = {"base": [190, 184, 170, 255], "stone": [226, 214, 188, 255], "roof": [140, 144, 150, 255]}
g = {k: [] for k in COLORS}
S = 2.1
P = 3.0; Z = P - 0.4
L, W = 70 * S, 55 * S          # hall (portico adds the rest of the length)
Y0 = -85 + 1 + 12               # south wall y (portico sits north)
g["base"].append(blk(W + 8, 170, P, 0, 0, 0))
yc = Y0 + L / 2 - 6

AISLE_H, NAVE_W, NAVE_H = 9 * S, 13 * S, 13 * S
hall = blk(W, L, AISLE_H, 0, yc, Z)
cuts = arcade(yc - L / 2 + 6, yc + L / 2 - 6, -W / 2, Z + 3, 3.0, 8.0, 2.4, 0.8, -1, "x")
cuts += arcade(yc - L / 2 + 6, yc + L / 2 - 6, W / 2, Z + 3, 3.0, 8.0, 2.4, 0.8, 1, "x")
g["stone"].append(subtract(hall, cuts))
nave = blk(NAVE_W, L, NAVE_H - AISLE_H + 0.4, 0, yc, Z + AISLE_H - 0.4)
ncut = arcade(yc - L / 2 + 30, yc + L / 2 - 6, -NAVE_W / 2, Z + AISLE_H + 1.2, 3.0, 5.0, 2.4, 0.8, -1, "x")
ncut += arcade(yc - L / 2 + 30, yc + L / 2 - 6, NAVE_W / 2, Z + AISLE_H + 1.2, 3.0, 5.0, 2.4, 0.8, 1, "x")
g["stone"].append(subtract(nave, ncut))
# roofs: gabled nave, low gables over the aisles
g["roof"].append(gable(NAVE_W, L - 0.2, 7.0, 0, yc - L / 2 + 0.1, Z + NAVE_H - 0.2))
for s in (-1, 1):
    aw = (W - NAVE_W) / 2
    g["roof"].append(gable(aw, L - 0.2, 3.5, s * (NAVE_W / 2 + aw / 2), yc - L / 2 + 0.1, Z + AISLE_H - 0.2))
# dome over the south end
DY = Y0 + 12 * S
DR = 7.5 * S
g["stone"].append(blk(DR * 2 + 4, DR * 2 + 4, NAVE_H + 2.0, 0, DY, Z))
g["stone"].append(cyl(DR, 4.0 * S, 0, DY, Z + NAVE_H + 1.8, 48))
DZ = Z + NAVE_H + 1.8 + 4.0 * S - 0.2
g["roof"].append(dome(DR, 0, DY, DZ, rise=0.95, sections=48, pointed=0.1))
TOP = DZ + DR * 1.05
g["roof"].append(cyl(1.0, 5.0, 0, DY, TOP - 1.0, 16))
g["roof"].append(at(trimesh.creation.icosphere(subdivisions=2, radius=1.5), 0, DY, TOP + 3.6))
# north portico, 7 arches, central one larger under a gable
PD = 10.0
py = yc + L / 2 + PD / 2 - 0.4
porch = blk(W, PD, 8 * S, 0, py, Z)
pc = []
widths = [9.0, 9.0, 9.0, 13.0, 9.0, 9.0, 9.0]
pier = (W - sum(widths)) / 8
x = -W / 2 + pier
for w in widths:
    pc.append(at(arch_cutter(w, 8 * S * (0.8 if w > 10 else 0.68), 4.0, "y"), x + w / 2, py + PD / 2, Z))
    x += w + pier
g["stone"].append(subtract(porch, pc))
g["stone"].append(gable(19.0, 2.4, 6.0, 0, py + PD / 2 - 2.4, Z + 8 * S - 0.2))

finish("al-aqsa-qibli", g, COLORS, ["roof", "base", "stone"], OUT, {"portico_arches": 7, "domes": 1})
