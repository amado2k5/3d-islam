#!/usr/bin/env python3
"""Reproducible parametric printable model: Moroccan pierced lantern, original design.

An octagonal lantern about 100 x 100 x 170 mm whose walls are pierced with small 8-point stars (at most 5 mm,
so the tops bridge cleanly) that cast star patterns. Two parts: the pierced body on a solid base with a 40 mm
tea-light recess, and a pointed onion-dome lid with a hanging ring and a locating lip. LED tea lights only.
Usage: python3 tools/generators/fanoos_moroccan.py --out ~/private-3d/fanoos-moroccan/gen
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *
from _pattern import *

OUT = private_out("~/private-3d/fanoos-moroccan/gen")
AP = 44.0
body = [ngon(AP + 3, 8, 8, 0, 0, 0)]
shell = subtract(ngon(AP, 104, 8, 0, 0, 7.8), [ngon(AP - 2.0, 120, 8, 0, 0, 10.0)])
holes = []
for k in range(8):
    a = 45 * k
    for row in range(7):
        for col in (-1, 0, 1):
            st = extrude(khatam(2.6, col * 10.0, 0), 8, -4)
            st.apply_transform(trimesh.transformations.rotation_matrix(math.pi / 2, [1, 0, 0]))
            holes.append(at(at(st, 0, -AP, 22 + row * 12), rz=a))   # centred on each octagon face
shell = subtract(shell, holes)
body.append(shell)
body_m = subtract(union(body), [cyl(20.5, 20, 0, 0, 4.0, 64)])
lid = [ngon(AP + 2, 3, 8), ngon(AP - 2.4, 3.0, 8, 0, 0, -2.8),
       onion_dome(AP - 2, 0, 0, 2.8, bulge=1.12, height=64, sections=8)]
ring = trimesh.creation.torus(major_radius=7, minor_radius=2.2, major_sections=48, minor_sections=16)
ring.apply_transform(trimesh.transformations.rotation_matrix(math.pi / 2, [1, 0, 0])); ring.apply_translation([0, 0, 72])
lid += [cyl(2.4, 8, 0, 0, 64), ring]
lid_m = union(lid); lid_m.apply_translation([0, 0, 2.8])
finish_pieces("fanoos-moroccan", {"body": [body_m], "lid": [lid_m]}, OUT, {"star_holes": len(holes)})
