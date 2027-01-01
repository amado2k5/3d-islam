#!/usr/bin/env python3
"""Reproducible parametric printable model: mosque shadow-light lamp (original design).

A 100 mm octagonal shade (2 mm wall, open top and bottom) that sits over an LED tea light. Four mosque silhouettes (dome,
arched door, two minarets) and a band of stars are cut through the wall, so the light throws a skyline onto the
walls. Use an LED tea light only.
Usage: python3 tools/generators/req_mosque_shadow.py --out ~/private-3d/req-mosque-shadow/gen"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *
from _pattern import *
from shapely.geometry import Polygon, Point, LineString, box as sbox
from shapely.ops import unary_union
from shapely import affinity

OUT = private_out("~/private-3d/req-mosque-shadow/gen")
R, H = 50.0, 125.0
shell = subtract(ngon(R, H, 8), [ngon(R - 2.0, H + 2, 8, 0, 0, -1)])
sil = unary_union([sbox(-14, 0, 14, 18), Point(0, 18).buffer(11).intersection(sbox(-11, 18, 11, 30)),
                   Polygon([(-1.5, 28.5), (1.5, 28.5), (0, 35)]), sbox(-22, 0, -18, 38), sbox(18, 0, 22, 38),
                   Polygon([(-22, 38), (-18, 38), (-20, 44)]), Polygon([(18, 38), (22, 38), (20, 44)])])
door = unary_union([sbox(-3.5, 0, 3.5, 7), Point(0, 7).buffer(3.5)])
sil = affinity.scale(sil.difference(door.buffer(0)).buffer(0), 0.8, 0.8, origin=(0, 0))
cuts = []
for k in range(4):
    m = extrude(sil, 12, -6)
    m.apply_transform(trimesh.transformations.rotation_matrix(math.pi / 2, [1, 0, 0]))
    cuts.append(at(at(m, 0, -R, 30), rz=90 * k))
    s2 = extrude(khatam(6.0), 12, -6)
    s2.apply_transform(trimesh.transformations.rotation_matrix(math.pi / 2, [1, 0, 0]))
    cuts.append(at(at(s2, 0, -R, 50), rz=90 * k + 45))
for k in range(0):
    m = extrude(khatam(3.2), 12, -6)
    m.apply_transform(trimesh.transformations.rotation_matrix(math.pi / 2, [1, 0, 0]))
    cuts.append(at(at(m, 0, -R, 88 + (8 if k % 2 else 0)), rz=30 * k + 15))
shell = subtract(shell, cuts)
base_ring = subtract(ngon(R + 1.5, 4, 8), [ngon(R - 2.0, 6, 8, 0, 0, -1)])
top_ring = subtract(ngon(R + 1.5, 4, 8, 0, 0, H - 4), [ngon(R - 2.0, 6, 8, 0, 0, H - 5)])
finish("req-mosque-shadow", {"lamp": [shell, base_ring, top_ring]}, {"lamp": [236, 226, 200, 255]}, ["lamp"], OUT,
       {"silhouettes": 4, "stars": 4, "led_tealight_only": True})
