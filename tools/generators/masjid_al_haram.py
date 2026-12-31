#!/usr/bin/env python3
"""Reproducible parametric, printable fallback model of Masjid al-Haram (stylised, not to scale).

Exports a 4-colour 3MF, per-colour STLs, a merged STL and a coloured GLB preview
in two sizes (deterministic: same code -> same mesh):
Requires: pip install trimesh numpy shapely manifold3d lxml networkx
Usage: python3 tools/generators/masjid_al_haram.py --out ~/private-3d/masjid-al-haram/fallback
Min printed feature at main size: finial rod 1.8 mm dia, shaft 4.2 mm, balconies 1.2 mm thick.
 main (fits 180 mm beds such as the Bambu A1 mini) and large (fits 220 mm+ beds).
"""
import math, json, os, sys
import numpy as np, trimesh
from trimesh.creation import box, cylinder, icosphere, annulus, cone

import argparse, subprocess
ap = argparse.ArgumentParser(description=__doc__)
ap.add_argument("--out", default=os.path.expanduser("~/private-3d/masjid-al-haram/fallback"),
                help="output dir; must be OUTSIDE any git repo (sale files stay private)")
args = ap.parse_args()
OUT = os.path.abspath(args.out)
_p = OUT
while not os.path.exists(_p): _p = os.path.dirname(_p)
if subprocess.run(["git", "-C", _p, "rev-parse"], capture_output=True).returncode == 0:
    sys.exit(f"refusing to write sale files inside a git repo: {OUT}")
COLORS = {"base": [120,122,128,255], "building": [236,232,222,255], "kaaba": [18,18,20,255], "gold": [216,178,92,255]}
parts = {k: [] for k in COLORS}

def at(m, x=0, y=0, z=0, rz=0):
    if rz: m.apply_transform(trimesh.transformations.rotation_matrix(math.radians(rz), [0,0,1]))
    m.apply_translation([x, y, z]); return m

def ring(r_in, r_out, h, z, sections=96):
    return at(annulus(r_min=r_in, r_max=r_out, height=h, sections=sections), z=z + h/2)

def sector(r_in, r_out, a0, a1, h, z, n=48):
    """Solid annular sector (extruded), angles in degrees, 0 = east, 90 = north."""
    a = np.radians(np.linspace(a0, a1, n))
    outer = np.c_[r_out*np.cos(a), r_out*np.sin(a)]; inner = np.c_[r_in*np.cos(a), r_in*np.sin(a)][::-1]
    from shapely.geometry import Polygon
    return at(trimesh.creation.extrude_polygon(Polygon(np.vstack([outer, inner])), h), z=z)

BASE_H = 3.0
# Plinth with chamfered look (two steps)
parts["base"] += [at(box([165,165,2.0]), z=1.0), at(box([161,161,1.0]), z=2.5)]
Z0 = BASE_H - 0.4  # sink features into the plinth so the union is one connected solid
# Mataf floor (white marble) and Kaaba
parts["building"].append(at(cylinder(radius=22, height=0.6, sections=96), z=Z0+0.3))
parts["kaaba"].append(at(box([9.0, 7.6, 10.5]), z=Z0+0.6+5.25, rz=0))
parts["gold"].append(at(box([9.4, 8.0, 1.4]), z=Z0+0.6+7.4))          # hizam band
parts["gold"].append(at(box([1.2, 0.5, 3.2]), x=-1.5, y=-3.9, z=Z0+0.6+3.8))  # door
# Hijr Ismail low semicircular wall (north-west side of Kaaba)
hijr = sector(6.0, 7.4, 90, 270, 1.6, Z0+0.6); hijr.apply_translation([-4.5+0, 0, 0])
hijr.apply_transform(trimesh.transformations.rotation_matrix(math.radians(-90), [0,0,1]))
parts["building"].append(hijr)
# Ottoman/Abbasid arcade ring with small domes
parts["building"].append(ring(22, 26, 4.5, Z0))
for i in range(32):
    a = 2*math.pi*i/32; r = 24
    d = icosphere(subdivisions=2, radius=1.7); d = d.slice_plane([0,0,0],[0,0,1], cap=True)
    parts["base"].append(at(d, r*math.cos(a), r*math.sin(a), Z0+4.5))
# Multi-level mataf expansion ring
parts["building"].append(ring(26, 34, 7.0, Z0))
# King Fahd / first Saudi expansion: outer ring, taller
parts["building"].append(ring(34, 50, 9.5, Z0))
# Mas'a gallery (Safa-Marwa) along the east side
parts["building"].append(at(box([9, 70, 10.5]), x=55, y=0, z=Z0+5.25))
# King Fahd wing (west)
parts["building"].append(at(box([18, 44, 9.5]), x=-57, y=-4, z=Z0+4.75))
# King Abdullah expansion: large northern fan
parts["building"].append(sector(50, 76, 25, 155, 12.0, Z0))
parts["building"].append(sector(50, 60, 155, 200, 11.0, Z0))
# Roof domes on the northern fan
for a_deg in range(40, 150, 22):
    a = math.radians(a_deg); r = 63
    d = icosphere(subdivisions=2, radius=3.2).slice_plane([0,0,0],[0,0,1], cap=True)
    parts["base"].append(at(d, r*math.cos(a), r*math.sin(a), Z0+12.0))

def minaret(x, y, base_z):
    """Stylised Saudi-era minaret: square base, octagonal shaft, two balconies, gold finial."""
    out = {"building": [], "gold": []}
    out["building"].append(at(box([5,5,10]), x, y, base_z+5))
    out["building"].append(at(cylinder(radius=2.1, height=22, sections=8), x, y, base_z+10+11))
    for hz in (18, 28):
        out["building"].append(at(cylinder(radius=2.8, height=1.2, sections=16), x, y, base_z+hz))
    out["building"].append(at(cylinder(radius=1.6, height=4, sections=8), x, y, base_z+32+2))
    out["gold"].append(at(cone(radius=1.6, height=3.5, sections=16), x, y, base_z+35.6))  # overlap cap by 0.4 mm
    out["gold"].append(at(cylinder(radius=0.9, height=2.6, sections=12), x, y, base_z+37.4+1.3))  # sunk into the cone
    return out

# 13 minarets (current count), positioned around gates; positions are stylised
mins = [(-36,-36),(-30,-42),            # King Abdulaziz Gate (south-west) pair
        (-66,14),(-66,-22),             # King Fahd Gate (west) pair
        (-44,40),(-36,47),              # Umrah Gate pair (north-west)
        (-6,77),(6,77),                 # King Abdullah Gate pair (north)
        (40,64),(48,57),                # Al-Fath / north-east pair
        (60,38),                        # Safa (east) single
        (68,10),(68,-22)]               # Mas'a end pair
for (x,y) in mins:
    m = minaret(x, y, Z0)
    for k,v in m.items(): parts[k] += v

def merge(meshes):
    import manifold3d as mf
    acc = None
    for m in meshes:
        m = m.copy(); m.merge_vertices(); m.fix_normals()
        man = mf.Manifold(mf.Mesh(vert_properties=np.asarray(m.vertices, dtype=np.float32), tri_verts=np.asarray(m.faces, dtype=np.uint32)))
        acc = man if acc is None else acc + man
    o = acc.to_mesh()
    return trimesh.Trimesh(vertices=o.vert_properties[:, :3], faces=o.tri_verts, process=True)

groups = {k: merge(v) for k, v in parts.items()}
# Make colour groups disjoint so the 3MF has no overlapping volumes (priority: kaaba > gold > base > building)
import manifold3d as mf
def to_man(m): return mf.Manifold(mf.Mesh(vert_properties=np.asarray(m.vertices, dtype=np.float32), tri_verts=np.asarray(m.faces, dtype=np.uint32)))
def from_man(x):
    o = x.to_mesh(); return trimesh.Trimesh(vertices=o.vert_properties[:, :3], faces=o.tri_verts, process=True)
order = ["kaaba", "gold", "base", "building"]
taken = None; final = {}
for k in order:
    m = to_man(groups[k])
    if taken is not None: m = m - taken
    final[k] = from_man(m); taken = to_man(groups[k]) if taken is None else taken + to_man(groups[k])
whole = from_man(taken)

def export(scale, tag):
    d = os.path.join(OUT, tag); os.makedirs(d, exist_ok=True)
    S = trimesh.transformations.scale_matrix(scale)
    scene = trimesh.Scene()
    for k, m in final.items():
        mm = m.copy(); mm.apply_transform(S)
        mm.visual = trimesh.visual.ColorVisuals(mm, face_colors=COLORS[k])
        mm.export(os.path.join(d, f"masjid-al-haram-{tag}-{k}.stl"))
        scene.add_geometry(mm, node_name=k, geom_name=k)
    w = whole.copy(); w.apply_transform(S); w.export(os.path.join(d, f"masjid-al-haram-{tag}.stl"))
    scene.export(os.path.join(d, f"masjid-al-haram-{tag}.3mf"))
    # GLB preview: Y-up for viewers
    g = scene.copy(); g.apply_transform(trimesh.transformations.rotation_matrix(-math.pi/2, [1,0,0]))
    g.export(os.path.join(d, f"masjid-al-haram-{tag}-preview.glb"))
    return {"dir": d, "extents_mm": [round(float(x),2) for x in w.extents], "watertight": bool(w.is_watertight), "volume_cm3": round(float(w.volume)/1000, 1), "triangles": int(len(w.faces))}

info = {"main": export(1.0, "main"), "large": export(1.2, "large")}
info["minarets"] = len(mins)
assert len(mins) == 13 and all(v["watertight"] for k, v in info.items() if k != "minarets")
open(os.path.join(OUT, "report.json"), "w").write(json.dumps(info, indent=1))
print(json.dumps(info, indent=1))
