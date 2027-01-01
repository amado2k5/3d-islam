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
    ref = g.bounds.copy()
    if len(g.faces) > target:                # manifold simplify with a small tolerance keeps thin relief and lettering intact
        import manifold3d as mf
        M = mf.Manifold(mf.Mesh(vert_properties=np.asarray(g.vertices, np.float32), tri_verts=np.asarray(g.faces, np.uint32)))
        for e in (0.02, 0.05, 0.1, 0.2, 0.3):
            o = M.simplify(e).to_mesh()
            if len(o.tri_verts) and len(o.tri_verts) <= target:
                g = trimesh.Trimesh(o.vert_properties[:, :3], o.tri_verts, process=True); break
    for _ in range(6):                       # quadric passes until the budget is met (one pass can undershoot)
        if len(g.faces) <= target:
            break
        v, f = fast_simplification.simplify(np.asarray(g.vertices, np.float32), np.asarray(g.faces, np.int32), min(0.95, 1 - 0.9 * target / len(g.faces)))
        g = trimesh.Trimesh(v, f, process=True)
    eps = 0.05
    while len(g.faces) > target and eps < 2:  # fallback for meshes quadric decimation will not reduce (dense engraving)
        import manifold3d as mf
        man = mf.Manifold(mf.Mesh(vert_properties=np.asarray(g.vertices, np.float32), tri_verts=np.asarray(g.faces, np.uint32))).simplify(eps)
        o = man.to_mesh(); g = trimesh.Trimesh(o.vert_properties[:, :3], o.tri_verts, process=True); eps *= 1.6
    dev = float(np.abs(g.bounds - ref).max())
    assert dev < 1.0, f"part{i}: simplification moved the bounds by {dev:.1f} mm; raise --faces or simplify the source"
    g.visual = trimesh.visual.ColorVisuals(g, face_colors=color)
    out.add_geometry(g, geom_name=f"part{i}")
out.apply_transform(trimesh.transformations.rotation_matrix(-math.pi / 2, [1, 0, 0]))
dst = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site", "models", a.id)
os.makedirs(dst, exist_ok=True)
out.export(os.path.join(dst, "preview.glb"))
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from preview_materials import convert
convert(os.path.join(dst, "preview.glb"))          # one named material per colour body (Multicolor tab)
n = sum(len(g.faces) for g in out.geometry.values())
assert n <= 20000, f"preview has {n} faces; the rights guard allows at most 20000"
print(a.id, "preview faces:", n)
