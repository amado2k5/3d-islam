#!/usr/bin/env python3
"""Reproducible parametric printable model of the Dome of the Rock (Qubbat al-Sakhra), Jerusalem (stylised).

Verified architecture used (sources in research/listings/dome-of-the-rock.md):
- Octagonal building, each side about 20.6 m long and about 11 m high, faced in blue tiles; parapet on top.
- Four entrances with porches on the N, E, S and W faces.
- A sloped roof ring rises to a cylindrical drum (about 20 m diameter) with 16 windows (shown as 16 pilaster-framed bays).
- A gilded, slightly pointed dome about 20 m in diameter, top about 35 m above the platform, with a crescent finial.
Scale: about 2.75 mm per metre (main 170 mm across the plinth). Features: arches 4.4 mm wide with 2.4 mm piers,
cut 0.8 mm deep; parapet 1.6 mm thick; finial rod 2 mm across.
Usage: python3 tools/generators/dome_of_the_rock.py --out ~/private-3d/dome-of-the-rock/gen
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *

OUT = private_out("~/private-3d/dome-of-the-rock/gen")
COLORS = {"base": [190, 184, 170, 255], "walls": [40, 92, 160, 255], "roof": [150, 150, 150, 255], "gold": [214, 170, 60, 255]}
g = {k: [] for k in COLORS}
S = 2.75
P = 3.0; Z = P - 0.4
APO = 24.9 * S
g["base"].append(ngon(85.0 * math.cos(math.pi / 8), P, 8))                  # octagonal platform, 170 mm across corners
g["base"].append(ngon(APO + 6, 1.2, 8, z0=P - 0.2))                         # low step around the building
Z = P + 0.6
WALL_H = 11.0 * S
walls = ngon(APO, WALL_H, 8, z0=Z)
cuts = face_arches(APO, 8, Z + WALL_H * 0.45, 4.4, WALL_H * 0.42, 2.4, 0.8, 7)   # 7 upper blind arches per face
cuts += face_arches(APO, 8, Z + 3.0, 4.4, WALL_H * 0.30, 2.4, 0.8, 5)           # lower panels
g["walls"].append(subtract(walls, cuts))
g["walls"].append(ngon(APO, 2.0, 8, z0=Z + WALL_H - 0.2))                   # parapet band
# porches on N, E, S, W faces
for k in range(4):
    a = math.pi / 2 * k
    porch = blk(16.0, 7.0, WALL_H * 0.55, 0, 0, 0)
    door = arch_cutter(7.0, WALL_H * 0.42, 7.6, "y")              # cut fully through the porch
    porch = subtract(porch, [door])
    g["walls"].append(at(at(porch, rz=math.degrees(a) - 90 + 180), (APO + 3.0) * math.cos(a), (APO + 3.0) * math.sin(a), Z - 0.2))
# sloped roof ring up to the drum
DR = 10.2 * S
ROOF_Z = Z + WALL_H + 1.6
ring = revolve(np.array([(0, 0), (APO - 1.0, 0), (APO - 1.0, 0.8), (DR - 0.5, 9.0), (0, 9.0)]), sections=8)
g["roof"].append(at(ring, rz=22.5, z=ROOF_Z))
# drum with 16 window bays
DRUM_H = 8.0 * S
g["walls"].append(cyl(DR, DRUM_H, 0, 0, ROOF_Z + 8.8, 64))
# 16 window bays framed by raised pilasters (cut windows on a curved drum left knife-edge slivers)
for k in range(16):
    a = 2 * math.pi * (k + 0.5) / 16
    g["walls"].append(at(blk(1.2, 1.8, DRUM_H - 0.4, 0, 0, 0), DR * math.cos(a), DR * math.sin(a), ROOF_Z + 8.8, rz=math.degrees(a) + 90))
g["walls"].append(cyl(DR + 0.8, 1.4, 0, 0, ROOF_Z + 8.8 + DRUM_H - 1.4, 64))   # cornice band
# gilded dome + finial
DZ = ROOF_Z + 8.8 + DRUM_H - 0.2
g["gold"].append(dome(DR + 0.6, 0, 0, DZ, rise=1.05, sections=64, pointed=0.18))
TOP = DZ + (DR + 0.6) * (1.05 + 0.18)
g["gold"].append(cyl(1.0, 6.0, 0, 0, TOP - 1.0, 16))
g["gold"].append(at(trimesh.creation.icosphere(subdivisions=2, radius=1.6), 0, 0, TOP + 3.0))
g["gold"].append(cyl(1.0, 3.0, 0, 0, TOP + 4.0, 16))

finish("dome-of-the-rock", g, COLORS, ["gold", "roof", "base", "walls"], OUT,
       {"octagon_faces": 8, "porches": 4, "drum_windows": 16})
