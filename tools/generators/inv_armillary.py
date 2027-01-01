#!/usr/bin/env python3
"""Reproducible parametric printable model: armillary sphere (stylised, one piece).

After the armillary spheres used at Islamic observatories (Maragha, Samarkand): a fixed meridian ring and horizon
ring on a stand, with equator and ecliptic rings and a central earth. 3 mm rings. Print upright with tree supports.
Usage: python3 tools/generators/inv_armillary.py --out ~/private-3d/inv-armillary/gen"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *
from _pattern import *
from shapely.geometry import Polygon, Point, LineString, box as sbox
from shapely.ops import unary_union
from shapely import affinity

OUT = private_out("~/private-3d/inv-armillary/gen")
Z = 70.0
def ring(r, w, rot):
    t = trimesh.creation.annulus(r_min=r - w, r_max=r, height=3.0, sections=128)
    for ax, ang in rot: t.apply_transform(trimesh.transformations.rotation_matrix(math.radians(ang), ax))
    t.apply_translation([0, 0, Z]); return t
rings = [ring(50, 3.5, [([1, 0, 0], 90)]), ring(50, 3.5, []), ring(50, 3.5, [([0, 1, 0], 90 - 21.4)]),
         ring(50, 3.5, [([0, 1, 0], 90 - 21.4 - 23.44)]), ring(50, 3.5, [([1, 0, 0], 90), ([0, 0, 1], 90)])]
axis = at(trimesh.creation.cylinder(radius=1.6, height=98, sections=16, transform=trimesh.transformations.rotation_matrix(math.radians(90 - 21.4), [0, 1, 0])), 0, 0, Z)
earth = at(trimesh.creation.icosphere(subdivisions=3, radius=8), 0, 0, Z)
stand = [cyl(34, 4, 0, 0, 0, 64), frustum(14, 5, 8, 0, 0, 4, 48), cyl(5, Z - 50 - 12 + 2.5, 0, 0, 12, 32)]
finish("inv-armillary", {"rings": rings + [axis, earth], "stand": stand}, {"rings": [214, 170, 60, 255], "stand": [90, 60, 40, 255]},
       ["rings", "stand"], OUT, {"latitude_deg": 21.4, "supports": "tree supports"})
