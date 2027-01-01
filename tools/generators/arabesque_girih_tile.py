#!/usr/bin/env python3
"""Reproducible parametric printable model: Girih tile set (the five classical girih shapes).

The five girih tiles used in medieval Islamic architecture (decagon, pentagon, bowtie, rhombus and elongated hexagon),
all with the same 30 mm edge so they tessellate. Each is a 4 mm plate with the classic strapwork lines raised
1.2 mm (1.6 mm wide). The lines cross every edge at its midpoint at 54 / 72 degrees, so patterns continue across tiles.
All five print flat on one plate.
Usage: python3 tools/generators/arabesque_girih_tile.py --out ~/private-3d/arabesque-girih-tile/gen
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *
from _pattern import *

OUT = private_out("~/private-3d/arabesque-girih-tile/gen")
COLORS = {"tile": [230, 222, 200, 255], "strap": [40, 120, 150, 255]}
E = 30.0
def poly_from_angles(angles):
    pts, x, y, a = [(0.0, 0.0)], 0.0, 0.0, 0.0
    for t in angles[:-1]:
        x += E * math.cos(math.radians(a)); y += E * math.sin(math.radians(a)); pts.append((x, y)); a += 180 - t
    p = Polygon(pts).buffer(-0.5, join_style=1, quad_segs=4).buffer(0.5, join_style=1, quad_segs=4).simplify(0.01); c = p.centroid   # 0.5 mm corner radius: no knife-edge tips
    return affinity.translate(p, -c.x, -c.y)
shapes = {
    "decagon": poly_from_angles([144] * 10),
    "pentagon": poly_from_angles([108] * 5),
    "rhombus": poly_from_angles([72, 108, 72, 108]),
    "bowtie": poly_from_angles([72, 72, 216, 72, 72, 216]),
    "hexagon": poly_from_angles([72, 144, 144, 72, 144, 144]),
}
def strap(p):
    """Girih lines: from each edge midpoint, two lines at +/-54 degrees to the edge, clipped to the tile."""
    cs = list(p.exterior.coords)[:-1]
    n = len(cs); segs = []
    if not p.exterior.is_ccw: cs = cs[::-1]
    for i in range(n):
        (x1, y1), (x2, y2) = cs[i], cs[(i + 1) % n]
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        ea = math.atan2(y2 - y1, x2 - x1)
        for d in (54, 180 - 54):
            a = ea + math.radians(d)
            from shapely.geometry import LineString
            segs.append(LineString([(mx, my), (mx + 60 * math.cos(a), my + 60 * math.sin(a))]))
    lines = unary_union([s.intersection(p) for s in segs])
    return lines.buffer(0.9, cap_style=2, join_style=2).intersection(p.buffer(-1.0)).buffer(-0.7, quad_segs=4).buffer(0.7, quad_segs=4).simplify(0.02)   # opening removes slivers < 1.4 mm
layout = {"decagon": (-45, 30), "pentagon": (38, 45), "rhombus": (40, -8), "bowtie": (-40, -45), "hexagon": (25, -48)}
g = {"tile": [], "strap": []}
for k, p in shapes.items():
    x, y = layout[k]
    pp = affinity.translate(p, x, y)
    g["tile"].append(extrude(pp, 4.0))
    g["strap"].append(extrude(affinity.translate(strap(p), x, y), 1.4, 3.8))
# the five tiles are separate pieces on one plate: export them as one multi-body plate, validated per piece
import json as _j
pieces = []
for k in shapes:
    x, y = layout[k]
    pieces.append(union([extrude(affinity.translate(shapes[k], x, y), 4.0), extrude(affinity.translate(strap(shapes[k]), x, y), 1.4, 3.8)]))
plate = trimesh.util.concatenate(pieces)
plate.export(os.path.join(OUT, "arabesque-girih-tile.stl"))
scene = trimesh.Scene()
for i, m in enumerate(pieces):
    m.export(os.path.join(OUT, f"arabesque-girih-tile-piece{i + 1}.stl"))
bodies = {"strap": union(g["strap"])}
bodies["tile"] = subtract(union(g["tile"]), [bodies["strap"]])     # colour bodies must not overlap (strap sinks 0.2 mm into the tile)
for key in ("tile", "strap"):
    m = bodies[key]; m.visual = trimesh.visual.ColorVisuals(m, face_colors=COLORS[key])
    m.export(os.path.join(OUT, f"arabesque-girih-tile-{key}.stl"))
rep = {"pieces": len(pieces), "all_watertight": all(p.is_watertight for p in pieces), "extents_mm": [round(float(v), 2) for v in plate.extents], "colors": COLORS}
_j.dump(rep, open(os.path.join(OUT, "generator-report.json"), "w"), indent=1); print(_j.dumps(rep))
assert rep["all_watertight"]
