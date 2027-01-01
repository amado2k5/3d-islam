#!/usr/bin/env python3
"""Reproducible parametric printable model: rehal Quran stand (original design), two cross-lap boards.

Two identical 5 mm boards, 110 x 170 mm, slot together at their centres (5.4 mm slots, half depth) to form the
classic X-shaped rehal for a small mushaf (about A6). Each board is pierced with an 8-point star panel and has a lip.
Prints flat, no supports.
Usage: python3 tools/generators/req_quran_stand.py --out ~/private-3d/req-quran-stand/gen"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *
from _pattern import *
from shapely.geometry import Polygon, Point, LineString, box as sbox
from shapely.ops import unary_union
from shapely import affinity

OUT = private_out("~/private-3d/req-quran-stand/gen")
W, L, T = 110.0, 140.0, 5.0
outline = unary_union([sbox(-W / 2, 0, W / 2, L), Point(0, L).buffer(W / 2).intersection(sbox(-W / 2, L, W / 2, L + 30))])
outline = outline.difference(Polygon([(-W / 2 - 1, -1), (-W / 2 + 12, -1), (-W / 2 - 1, 30)])).difference(Polygon([(W / 2 + 1, -1), (W / 2 - 12, -1), (W / 2 + 1, 30)]))
def board(slot_from_top):
    g = outline
    y0 = L * 0.42
    if slot_from_top: slot = sbox(-W / 2 - 1, y0 - T / 2 - 0.2, 0, y0 + T / 2 + 0.2)
    else:             slot = sbox(0, y0 - T / 2 - 0.2, W / 2 + 1, y0 + T / 2 + 0.2)
    g = g.difference(slot)
    cy = L * 0.72
    g = g.difference(unary_union([khatam(10, 0, cy)] + [khatam(4.5, 21 * math.cos(math.radians(45 * k)), cy + 21 * math.sin(math.radians(45 * k))) for k in range(8)]))
    return extrude(g, T)
a = board(True); b = board(False)
finish_pieces("req-quran-stand", {"board-a": [a], "board-b": [b]}, OUT, {"board_mm": [W, L + 30, T], "slot_mm": T + 0.4})
