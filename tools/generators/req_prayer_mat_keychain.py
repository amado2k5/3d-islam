#!/usr/bin/env python3
"""Reproducible parametric printable model: Islamic keychains pack (original designs).

Four 45 mm keychains, 3 mm thick with 1 mm raised details (colour change at 3 mm) and a 4 mm ring hole: a mini
prayer mat with a mihrab arch, a crescent and star, an 8-point khatam star and a lantern.
Usage: python3 tools/generators/req_prayer_mat_keychain.py --out ~/private-3d/req-prayer-mat-keychain/gen"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *
from _pattern import *
from shapely.geometry import Polygon, Point, LineString, box as sbox
from shapely.ops import unary_union
from shapely import affinity

OUT = private_out("~/private-3d/req-prayer-mat-keychain/gen")
def tag(outline, relief, hole_xy):
    hole = Point(*hole_xy).buffer(2.0, resolution=24)
    lug = Point(*hole_xy).buffer(4.5)
    body = unary_union([outline, lug]).difference(hole)
    return union([extrude(body, 3.0), extrude(relief.difference(hole.buffer(1.5)), 1.0, 3.0)])
mat = sbox(-15, -22, 15, 22)
arch = unary_union([sbox(-8, -14, 8, 6), Point(0, 6).buffer(8).intersection(sbox(-8, 6, 8, 16))])
mat_rel = unary_union([mat.difference(mat.buffer(-2.0)), arch.difference(arch.buffer(-1.6)), khatam(3.0, 0, -4)])
C0 = crescent(20, 16.5, 7.5).buffer(-1.2).buffer(1.2)
cres = C0.union(khatam(6, 9, 4))
cres_rel = C0.difference(C0.buffer(-1.6)).buffer(-0.5).buffer(0.5).union(khatam(3.5, 9, 4))
k8 = khatam(21)
k8_rel = k8.difference(k8.buffer(-1.6)).union(khatam(7))
lan = unary_union([sbox(-10, -14, 10, 10), Polygon([(-12, 10), (12, 10), (0, 24)]), sbox(-12, -18, 12, -14)])
lan_rel = unary_union([lan.difference(lan.buffer(-1.6)), arch.intersection(sbox(-6, -12, 6, 8)).difference(arch.intersection(sbox(-6, -12, 6, 8)).buffer(-1.4))])
p = {"mat": [tag(mat, mat_rel, (0, 25))], "crescent": [tag(cres, cres_rel, (0, 22))],
     "star": [tag(k8, k8_rel, (0, 24))], "lantern": [tag(lan, lan_rel, (0, 27))]}
finish_pieces("req-prayer-mat-keychain", p, OUT, {"keychains": 4, "colour_change_mm": 3.0}, relief_z=3.0)
