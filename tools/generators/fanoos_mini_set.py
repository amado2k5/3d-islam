#!/usr/bin/env python3
"""Reproducible parametric printable model: Mini fanoos ornament set (4 designs), original.

Four solid 50 mm lantern ornaments for a Ramadan tree or garland (hexagonal, octagonal-domed, Moroccan onion and
cylindrical), each with a 4 mm hanging ring and raised window panels. All four print on one plate without supports.
Usage: python3 tools/generators/fanoos_mini_set.py --out ~/private-3d/fanoos-mini-set/gen
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *
from _pattern import *

OUT = private_out("~/private-3d/fanoos-mini-set/gen")
def ring_at(z):
    r = trimesh.creation.torus(major_radius=3.6, minor_radius=1.4, major_sections=32, minor_sections=12)
    r.apply_transform(trimesh.transformations.rotation_matrix(math.pi / 2, [1, 0, 0])); r.apply_translation([0, 0, z]); return r
def panels(n, ap, z0, h):
    return [at(at(blk(ap * 0.7, 1.6, h, 0, 0, 0), 0, -ap - 0.5, z0), rz=360 * k / n) for k in range(n)]
p = {}
p["hex"] = [ngon(10.5, 2, 6), ngon(9.8, 3, 6, 0, 0, 1.9), ngon(9, 24, 6, 0, 0, 4.8), *panels(6, 9, 9, 14), ngon(10.4, 2, 6, 0, 0, 28.8), at(cone(radius=10.4, height=11, sections=6), 0, 0, 30.6, rz=30), cyl(1.6, 5, 0, 0, 40), ring_at(47)]
p["octa"] = [ngon(10, 4, 8), ngon(9.0, 26, 8, 0, 0, 3.8), *panels(8, 9.0, 8, 16), dome(9, 0, 0, 29.6, rise=1.1, sections=16, pointed=0.3), ring_at(44.5)]
p["onion"] = [cyl(9, 4, 0, 0, 0, 32), cyl(7.5, 22, 0, 0, 3.8, 32), onion_dome(8.5, 0, 0, 25.6, bulge=1.15, height=17, sections=32), ring_at(45)]
p["cyl"] = [cyl(10, 4, 0, 0, 0, 48), cyl(8.6, 28, 0, 0, 3.8, 48), *[cyl(9.4, 1.6, 0, 0, z, 48) for z in (10, 18, 26)], cyl(10, 1.6, 0, 0, 31.6, 48), frustum(9.2, 3, 7.5, 0, 0, 33.1, 48), ring_at(43.5)]
finish_pieces("fanoos-mini-set", p, OUT, {"designs": 4})
