#!/usr/bin/env python3
"""Reproducible parametric printable model: the Ka'ba with kiswah (miniature).

Proportions from published dimensions: about 13.1 m high, with sides of about 11.0 and 12.9 m. The black kiswah
has the gold band (hizam) at about two-thirds of the height. The gold door is on the north-east face, raised about
2.1 m above the ground. The marble base (shadharwan) is a low sloping plinth. 120 mm tall at the main size; three
colours: black, gold and grey. The Qur'anic calligraphy on the band is not reproduced (plain raised band).
Usage: python3 tools/generators/req_kaaba.py --out ~/private-3d/req-kaaba/gen
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *
from _pattern import *

OUT = private_out("~/private-3d/req-kaaba/gen")
S = 120.0 / 13.1
X, Y, H = 11.03 * S, 12.86 * S, 13.1 * S
g = {"base": [frustum(1.0, 1.0, 0.1) if False else blk(X + 8, Y + 8, 3.0, 0, 0, 0), blk(X + 4, Y + 4, 3.0, 0, 0, 2.8)],
     "black": [blk(X, Y, H - 5.8, 0, 0, 5.6)], "gold": []}
zb = 5.6 + (H - 5.8) * 0.66
g["gold"].append(blk(X + 1.6, Y + 1.6, 7.0, 0, 0, zb))                       # hizam band
g["gold"].append(blk(1.6, 14.0, 26.0, X / 2 + 0.6, Y / 2 - 20, 5.6 + 2.13 * S))   # door on the NE face
g["gold"].append(blk(1.2, 6.0, 8.0, X / 2 + 0.4, -Y / 2 + 14, 5.6 + 2.0))         # Black Stone corner frame (stylised)
finish("req-kaaba", g, {"base": [160, 160, 164, 255], "black": [20, 20, 22, 255], "gold": [214, 170, 60, 255]}, ["gold", "base", "black"], OUT, {"height_mm": round(H, 1)})
