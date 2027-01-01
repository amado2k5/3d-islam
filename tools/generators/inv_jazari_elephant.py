#!/usr/bin/env python3
"""Reproducible parametric printable model: al-Jazari elephant clock (stylised static display).

After the water clock described by al-Jazari (1206): an elephant carrying a tower (howdah) with a mahout, arched
openings, a dome and a bird finial on top. The internal water mechanism is not modelled. Stylised and simplified.
Usage: python3 tools/generators/inv_jazari_elephant.py --out ~/private-3d/inv-jazari-elephant/gen"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *
from _pattern import *
from shapely.geometry import Polygon, Point, LineString, box as sbox
from shapely.ops import unary_union
from shapely import affinity

OUT = private_out("~/private-3d/inv-jazari-elephant/gen")
def ell(rx, ry, rz, x, y, z):
    s = trimesh.creation.icosphere(subdivisions=3, radius=1.0); s.apply_scale([rx, ry, rz]); s.apply_translation([x, y, z]); return s
grey, gold, red = [], [], []
grey += [blk(70, 44, 3, 0, 0, 0)]                                          # plinth
grey += [cyl(6, 26, x, y, 3, 24) for x in (-18, 18) for y in (-10, 10)]       # legs
grey += [ell(30, 16, 15, 0, 0, 36), ell(11, 10, 11, -30, 0, 42)]               # body and head
trunk = [ell(3.5, 3.5, 3.5, -38 - 1.5 * i, 0, 38 - 4.2 * i) for i in range(7)]
grey += trunk + [cyl(4, 9, -46, 0, 3, 20)]                                    # trunk touching plinth for support
grey += [ell(1.5, 8, 7, -27, s * 9, 46) for s in (-1, 1)]                      # ears
red += [blk(40, 30, 4, 4, 0, 49), blk(34, 26, 24, 4, 0, 53)]                   # howdah
gold += [dome(12, 4, 0, 76.5, rise=1.0, sections=32), cyl(1.6, 6, 4, 0, 88, 16), ell(3, 2, 2.5, 4, 0, 96)]
gold += [blk(6, 6, 10, -26, 0, 50), ell(3, 3, 3, -26, 0, 62.5)]                   # mahout
howdah_cuts = [at(arch_cutter(8, 14, 40, "x"), 4, 0, 56), at(arch_cutter(8, 14, 40, "y"), 4, 0, 56)]
red = [subtract(union(red), howdah_cuts), blk(30, 22, 24, 4, 0, 53)]        # keep a solid core behind the blind arches
finish("inv-jazari-elephant", {"grey": grey, "red": red, "gold": gold},
       {"grey": [150, 150, 155, 255], "red": [160, 40, 40, 255], "gold": [214, 170, 60, 255]}, ["gold", "red", "grey"], OUT,
       {"stylised": True})
