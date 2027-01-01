#!/usr/bin/env python3
"""Reproducible parametric printable model: al-Jazari twin-cylinder crank pump (simplified moving model).

Based on the double-acting pump described by al-Jazari (Book of Knowledge of Ingenious Mechanical Devices, 1206):
a wheel turned the crank that drove two opposed pistons. This kit is a simplified demonstrator: a base with two
cylinders and an axle post, a crank wheel that turns on a printed pin, and two piston rods that slide in the
cylinders when the wheel turns (the linkage is loose, not a working water pump).
Usage: python3 tools/generators/inv_jazari_pump.py --out ~/private-3d/inv-jazari-pump/gen"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *
from _pattern import *
from shapely.geometry import Polygon, Point, LineString, box as sbox
from shapely.ops import unary_union
from shapely import affinity

OUT = private_out("~/private-3d/inv-jazari-pump/gen")
base = union([blk(150, 50, 4, 0, 0, 0), blk(14, 14, 36, 0, 0, 4)])
base = subtract(base, [at(trimesh.creation.cylinder(radius=2.7, height=30, sections=24, transform=trimesh.transformations.rotation_matrix(math.pi / 2, [1, 0, 0])), 0, 0, 32)])
def tube(x):
    t = trimesh.creation.cylinder(radius=8, height=36, sections=48, transform=trimesh.transformations.rotation_matrix(math.pi / 2, [0, 1, 0]))
    h = trimesh.creation.cylinder(radius=3.4, height=40, sections=24, transform=trimesh.transformations.rotation_matrix(math.pi / 2, [0, 1, 0]))
    return subtract(union([at(t, x, 0, 12), blk(30, 14, 6, x, 0, 4)]), [at(h, x, 0, 12)])
base = union([base, tube(-50), tube(50)])
wheel = subtract(union([cyl(22, 5, 0, 0, 0, 96), cyl(4, 8, 14, 0, 5, 32)] + [blk(3, 44, 5, 0, 0, 0)]), [cyl(2.65, 20, 0, 0, -1, 32)])   # 5.3 mm bore on the 4.7 mm pin: 0.6 mm running clearance
pin = union([cyl(5, 2, 0, 0, 0, 32), cyl(2.35, 24, 0, 0, 2, 32)])
def rod():
    bar = extrude(unary_union([sbox(0, -2.2, 60, 2.2), Point(60, 0).buffer(7.2)]).difference(Point(60, 0).buffer(4.4)), 4.0)
    return union([bar, at(trimesh.creation.cylinder(radius=2.6, height=4, sections=24), 0, 0, 2) if False else bar])
finish_pieces("inv-jazari-pump", {"base": [base], "wheel": [wheel], "pin": [pin], "rod-a": [rod()], "rod-b": [rod()]}, OUT,
              {"pieces": 5, "moving": "wheel turns; rods slide"})
