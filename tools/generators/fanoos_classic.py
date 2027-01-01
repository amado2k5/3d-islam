#!/usr/bin/env python3
"""Reproducible parametric printable model: Classic Egyptian fanoos (Ramadan lantern), original design.

A hexagonal Ramadan lantern about 90 x 90 x 170 mm in two printable parts:
- body: a stepped hexagonal base, a hollow hexagonal chamber (2.0 mm walls) with a pointed-arch window in each face
  (arch tops at 45 degrees, so no supports), and a 40 mm recess for an LED tea light;
- lid: a hexagonal pyramid roof with a collar, finial and hanging ring that drops onto the body with a locating lip.
Use an LED tea light only (no open flame).
Usage: python3 tools/generators/fanoos_classic.py --out ~/private-3d/fanoos-classic/gen
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *
from _pattern import *

OUT = private_out("~/private-3d/fanoos-classic/gen")
AP = 38.0                     # apothem of the hexagonal chamber
def hexp(ap, h, z0=0.0): return ngon(ap, h, 6, 0, 0, z0)
body = [hexp(AP * 1.25, 1.5, 0), hexp(AP * 1.17, 4, 1.5), hexp(AP * 1.09, 4.3, 5.5), hexp(AP + 2, 4, 9.8)]
shell = subtract(hexp(AP, 92, 13.6), [hexp(AP - 2.0, 100, 16.0)])
wins = []
for k in range(6):
    a = 60 * k
    c = at(arch_cutter(22, 62, 8, "y"), 0, 0, 0)
    c = union([c, at(cone(radius=11 * math.sqrt(2), height=11, sections=4), 0, 0, 62 - 11 + 0.0, rz=45) if False else c])
    wins.append(at(at(c, 0, -AP, 0), rz=a + 90 - 90, z=22))
    wins[-1] = at(at(arch_cutter(22, 62, 8, "y"), 0, -AP, 22), rz=a + 30)   # centred on each hexagon face, not on a corner
shell = subtract(shell, wins)
body.append(shell)
body.append(subtract(hexp(AP + 2.5, 4, 105.4), [hexp(AP - 2.0, 10, 105.0)]))      # top collar the lid sits on
cav = [cyl(20.5, 20, 0, 0, 6.0, 64)]                                                  # tea-light recess from the top
body_m = subtract(union(body), cav)
lid = [hexp(AP + 2.5, 3, 0), hexp(AP - 2.4, 3.0, -2.8),                                # locating lip inside the collar
       at(cone(radius=(AP + 2.5) / math.cos(math.pi / 6), height=44, sections=6), 0, 0, 2.8, rz=30),
       cyl(3.0, 10, 0, 0, 40), at(trimesh.creation.icosphere(subdivisions=2, radius=5), 0, 0, 52)]
ring = trimesh.creation.torus(major_radius=8, minor_radius=2.2, major_sections=48, minor_sections=16)
ring.apply_transform(trimesh.transformations.rotation_matrix(math.pi / 2, [1, 0, 0])); ring.apply_translation([0, 0, 63])
lid.append(ring)
lid_m = union(lid); lid_m.apply_translation([0, 0, 2.8])
finish_pieces("fanoos-classic", {"body": [body_m], "lid": [lid_m]}, OUT, {"windows": 6, "tealight_recess_mm": 41})
