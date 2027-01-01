#!/usr/bin/env python3
"""Make a low-detail, coloured, preview-only GLB for the website from a generator's colour 3MF.

  python3 tools/make_preview.py <id> ~/private-3d/<id>/gen [--faces 18000]
(reads the per-colour STLs and the colours in generator-report.json)

Writes site/models/<id>/preview.glb (Y-up, <= --faces triangles in total, far below print quality).
Paid print files never go in git; the rights guard allows only this preview path (max 20k faces).
Then run tools/render_posters.py to refresh poster.webp.
"""
import argparse, math, os
import numpy as np, trimesh, fast_simplification

ap = argparse.ArgumentParser(); ap.add_argument("id"); ap.add_argument("src"); ap.add_argument("--faces", type=int, default=18000)
a = ap.parse_args()
import json
src = os.path.expanduser(a.src)
cols = json.load(open(os.path.join(src, "generator-report.json")))["colors"]
geoms = []
for k, c in cols.items():
    g = trimesh.load(os.path.join(src, f"{a.id}-{k}.stl"))
    g.visual = trimesh.visual.ColorVisuals(g, face_colors=c)
    geoms.append(g)
total = sum(len(g.faces) for g in geoms)
# keep small colour groups intact (decimating thin minaret shafts makes them vanish); shrink only the big ones
budget, left, big = {}, a.faces, sorted(range(len(geoms)), key=lambda i: len(geoms[i].faces))
for n, i in enumerate(big):
    share = left // (len(big) - n)
    budget[i] = min(len(geoms[i].faces), share); left -= budget[i]
out = trimesh.Scene()
for i, g in enumerate(geoms):
    color = g.visual.face_colors[0]
    target = budget.get(i, len(g.faces))
    if len(g.faces) > target:
        v, f = fast_simplification.simplify(np.asarray(g.vertices, np.float32), np.asarray(g.faces, np.int32), 1 - target / len(g.faces))
        g = trimesh.Trimesh(v, f, process=True)
    g.visual = trimesh.visual.ColorVisuals(g, face_colors=color)
    out.add_geometry(g, geom_name=f"part{i}")
out.apply_transform(trimesh.transformations.rotation_matrix(-math.pi / 2, [1, 0, 0]))
dst = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site", "models", a.id)
os.makedirs(dst, exist_ok=True)
out.export(os.path.join(dst, "preview.glb"))
print(a.id, "preview faces:", sum(len(g.faces) for g in out.geometry.values()))
