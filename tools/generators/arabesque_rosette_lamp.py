#!/usr/bin/env python3
"""Reproducible parametric printable model: 8-point star rosette lamp shade (original design).

An octagonal shade (2 mm walls, open top and bottom) that sits over an LED tea light. Each face has a central
8-point star rosette ringed by eight smaller stars, pierced through. 100 x 100 x 130 mm.
Use an LED tea light only.
Usage: python3 tools/generators/arabesque_rosette_lamp.py --out ~/private-3d/arabesque-rosette-lamp/gen"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *
from _pattern import *
from shapely.geometry import Polygon, Point, LineString, box as sbox
from shapely.ops import unary_union
from shapely import affinity

OUT = private_out("~/private-3d/arabesque-rosette-lamp/gen")
AP = 46.0; H = 130.0
shell = subtract(ngon(AP, H, 8), [ngon(AP - 2.0, H + 2, 8, 0, 0, -1)])
rim = [subtract(ngon(AP + 1.5, 5, 8), [ngon(AP - 2.0, 7, 8, 0, 0, -1)]),
       subtract(ngon(AP + 1.5, 5, 8, 0, 0, H - 5), [ngon(AP - 2.0, 7, 8, 0, 0, H - 6)])]
face = unary_union([khatam(9.0).difference(khatam(9.0).buffer(-1.6)).union(khatam(3.2))] +
                   [khatam(2.4, 14.5 * math.cos(math.radians(45 * k + 22.5)), 14.5 * math.sin(math.radians(45 * k + 22.5))) for k in range(8)])
spokes = unary_union([affinity.rotate(sbox(-1.2, 0, 1.2, 10), 45 * k + 22.5, origin=(0, 0)) for k in range(8)])
cut_geom = khatam(9.0).difference(khatam(3.2).buffer(1.6)).difference(spokes).union(unary_union(
    [khatam(2.4, 14.5 * math.cos(math.radians(45 * k + 22.5)), 14.5 * math.sin(math.radians(45 * k + 22.5))) for k in range(8)]))
cuts = []
for k in range(8):
    for zc in (38.0, 92.0):
        st = extrude(cut_geom, 8, -4)
        st.apply_transform(trimesh.transformations.rotation_matrix(math.pi / 2, [1, 0, 0]))
        cuts.append(at(at(st, 0, -AP, zc), rz=45 * k))
shell = subtract(shell, cuts)
# rosette cores are separate islands after cutting: tie each to the wall with 4 spokes kept (cut only ring gap)
finish("arabesque-rosette-lamp", {"shade": [shell, *rim]}, {"shade": [236, 226, 200, 255]}, ["shade"], OUT,
       {"faces": 8, "rosettes": 16, "led_tealight_only": True})
