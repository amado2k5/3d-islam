#!/usr/bin/env python3
"""Reproducible parametric printable model: Ramadan and Eid bunting pennants (original designs, set of 4).

Four pennants, each 70 x 90 x 2.5 mm, with two 3 mm string holes and a raised (1.2 mm) motif: crescent,
8-point star, lantern and mosque silhouettes. Two plates of two (146 x 90 mm each) plus single-piece files; two colours (swap at 2.5 mm).
Usage: python3 tools/generators/zeena_bunting.py --out ~/private-3d/zeena-bunting/gen
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *
from _pattern import *

OUT = private_out("~/private-3d/zeena-bunting/gen")
COLORS = {"flag": [30, 90, 120, 255], "motif": [240, 210, 120, 255]}
flag = Polygon([(-35, 45), (35, 45), (35, -20), (0, -45), (-35, -20)])
holes = unary_union([Point(-24, 38).buffer(1.5, 32), Point(24, 38).buffer(1.5, 32)])
flag = flag.difference(holes)
lantern = unary_union([sbox(-9, -14, 9, 10), Polygon([(-9, 10), (9, 10), (0, 20)]), sbox(-5, -18, 5, -14), Point(0, 22).buffer(2.2, 32)]).difference(sbox(-5, -8, 5, 5))
mosque = unary_union([sbox(-20, -16, 20, -2), Point(0, -2).buffer(11, 64).intersection(sbox(-11, -2, 11, 20)), sbox(-20, -16, -16, 16), sbox(16, -16, 20, 16),
                      Polygon([(-20, 16), (-16, 16), (-18, 21)]), Polygon([(16, 16), (20, 16), (18, 21)])]).difference(Point(0, -10).buffer(3.5, 32).union(sbox(-3.5, -16, 3.5, -10)))
motifs = [crescent(18, 15, 8, 2, 4, rot=30), khatam(17, 0, 4), lantern, mosque]
pieces, gflag, gmot = [], [], []
for i, mo in enumerate(motifs):
    dx = (i % 2 - 0.5) * 76 + (i // 2) * 1000   # two plates of two (146 x 90 mm each); plate 2 is exported separately
    f = extrude(affinity.translate(flag, dx, 0), 2.5)
    mm = extrude(affinity.translate(mo.intersection(flag.buffer(-3)), dx, 0), 1.4, 2.3)
    gflag.append(f); gmot.append(mm); pieces.append(union([f, mm]))
import json as _j
plate = trimesh.util.concatenate(pieces[:2]); plate.export(os.path.join(OUT, "zeena-bunting.stl"))
p2 = trimesh.util.concatenate(pieces[2:]); p2.apply_translation([-1000, 0, 0]); p2.export(os.path.join(OUT, "zeena-bunting-plate2.stl"))
for i, p in enumerate(pieces): p.export(os.path.join(OUT, f"zeena-bunting-piece{i + 1}.stl"))
mot_b = union(gmot[:2]); flag_b = subtract(union(gflag[:2]), [mot_b])   # disjoint colour bodies
for key, m in (("flag", flag_b), ("motif", mot_b)):
    m.visual = trimesh.visual.ColorVisuals(m, face_colors=COLORS[key]); m.export(os.path.join(OUT, f"zeena-bunting-{key}.stl"))
mot2 = union(gmot[2:]); flag2 = subtract(union(gflag[2:]), [mot2])
for key, m in (("flag", flag2), ("motif", mot2)):
    m = m.copy(); m.apply_translation([-1000, 0, 0]); m.visual = trimesh.visual.ColorVisuals(m, face_colors=COLORS[key]); m.export(os.path.join(OUT, f"zeena-bunting-plate2-{key}.stl"))
rep = {"pieces": 4, "extra_plates": ["plate2"], "plate_labels": {"plate1": "crescent and star pennants", "plate2": "lantern and mosque pennants"}, "all_watertight": all(p.is_watertight for p in pieces), "extents_mm": [round(float(v), 2) for v in plate.extents], "colors": COLORS}
_j.dump(rep, open(os.path.join(OUT, "generator-report.json"), "w"), indent=1); print(_j.dumps(rep)); assert rep["all_watertight"]
