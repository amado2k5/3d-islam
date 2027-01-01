#!/usr/bin/env python3
"""Reproducible parametric printable model: celestial globe on a stand (stylised).

After the brass celestial globes of the Islamic world (e.g. 11th-13th c.): an 80 mm globe with raised equator,
ecliptic (23.44 deg) and colure bands and bright stars as raised dots at approximate J2000 positions, on a stand
with a half meridian ring. Print with tree supports under the globe.
Usage: python3 tools/generators/inv_celestial_globe.py --out ~/private-3d/inv-celestial-globe/gen"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *
from _pattern import *
from shapely.geometry import Polygon, Point, LineString, box as sbox
from shapely.ops import unary_union
from shapely import affinity

OUT = private_out("~/private-3d/inv-celestial-globe/gen")
R = 40.0; Z = 62.0
STARS = [(101.3, -16.7), (95.99, -52.7), (213.9, 19.2), (279.2, 38.8), (79.2, 46.0), (78.6, -8.2), (114.8, 5.2),
         (88.8, 7.4), (297.7, 8.9), (68.98, 16.5), (201.3, -11.2), (247.4, -26.4), (116.3, 28.0), (344.4, -29.6),
         (310.4, 45.3), (152.1, 12.0), (186.6, -63.1), (191.9, -59.7), (37.95, 89.3), (219.9, -60.8)]
def band(tilt_axis, ang):
    t = trimesh.creation.torus(major_radius=R, minor_radius=1.2, major_sections=96, minor_sections=10)
    if ang: t.apply_transform(trimesh.transformations.rotation_matrix(math.radians(ang), tilt_axis))
    return t
globe = [trimesh.creation.icosphere(subdivisions=4, radius=R), band([1, 0, 0], 0), band([1, 0, 0], 23.44), band([1, 0, 0], 90), band([0, 1, 0], 90)]
for ra, de in STARS:
    a, d = math.radians(ra), math.radians(de)
    s = trimesh.creation.icosphere(subdivisions=1, radius=1.6)
    s.apply_translation([R * math.cos(d) * math.cos(a), R * math.cos(d) * math.sin(a), R * math.sin(d)])
    globe.append(s)
g = union(globe); g.apply_translation([0, 0, Z])
stand = [cyl(30, 4, 0, 0, 0, 64), frustum(14, 6, 10, 0, 0, 4, 48), cyl(6, Z - R - 12, 0, 0, 14, 32), frustum(6, 10, 4, 0, 0, Z - R - 2.5, 32)]
ring = trimesh.creation.torus(major_radius=R + 4, minor_radius=1.8, major_sections=96, minor_sections=12)
ring.apply_transform(trimesh.transformations.rotation_matrix(math.pi / 2, [1, 0, 0])); ring.apply_translation([0, 0, Z])
ring = subtract(ring, [blk(200, 200, 100, 0, 0, Z + 2)])
finish("inv-celestial-globe", {"globe": [g], "stand": stand + [ring]}, {"globe": [40, 60, 120, 255], "stand": [214, 170, 60, 255]},
       ["stand", "globe"], OUT, {"stars": len(STARS), "supports": "tree supports under the globe"})
