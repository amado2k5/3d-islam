#!/usr/bin/env python3
"""Check every colour body of multicolour print packages independently.

For each <id>-<size>-colour-<name>.stl in ~/private-3d/<id>/package/ (read-only):
  watertight, consistent winding, positive volume, number of shells, pairwise overlap volume (manifold boolean),
  layer width (volume of colour regions narrower than 0.8 mm per 0.4 mm layer; fail if over 1 % of the body and over 20 mm3) and whether the merged bodies equal the validated single body.
Writes a public summary (no geometry) to research/listings/COLOR-BODIES.md.
Usage: python3 tools/check_color_bodies.py [--private ~/private-3d] [ids...]
"""
import argparse, glob, json, os, sys, itertools
import numpy as np, trimesh, manifold3d as mf
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
ap = argparse.ArgumentParser(); ap.add_argument("--private", default=os.path.expanduser("~/private-3d")); ap.add_argument("--size", default="main-170"); ap.add_argument("ids", nargs="*")
a = ap.parse_args(); sys.argv = sys.argv[:1]
import local_repair as lr

def _sec(m, z):
    from shapely.ops import unary_union
    sec = m.section(plane_origin=[0, 0, z], plane_normal=[0, 0, 1])
    if sec is None: return None
    p2, _ = sec.to_2D(to_2D=np.eye(4), check=False)
    g = unary_union([pg.buffer(0) for pg in p2.polygons_full])
    return None if g.is_empty else g

def layer_thin(m, whole=None, step=0.4, width=0.8):
    """Volume (mm3) of colour regions narrower than width in horizontal layers where the whole model is wide there
    (colour-specific slivers a nozzle cannot lay down; ridges and tips that are narrow in the single body too are excluded)."""
    z0, z1 = m.bounds[0][2], m.bounds[1][2]; v = 0.0
    for z in np.arange(z0 + step / 2, z1, step):
        g = _sec(m, z)
        if g is None: continue
        narrow = g.difference(g.buffer(-width / 2).buffer(width / 2))
        if whole is not None and not narrow.is_empty:
            u = _sec(whole, z)
            if u is not None: narrow = narrow.intersection(u.buffer(-width / 2).buffer(width / 2))
        v += narrow.area * step
    return v

def layer_thin_old(m, step=0.4, width=0.8):
    """Unused: plain narrow-volume per body."""
    from shapely.geometry import Polygon
    from shapely.ops import unary_union
    z0, z1 = m.bounds[0][2], m.bounds[1][2]; v = 0.0
    for z in np.arange(z0 + step / 2, z1, step):
        sec = m.section(plane_origin=[0, 0, z], plane_normal=[0, 0, 1])
        if sec is None: continue
        p2, _ = sec.to_2D(to_2D=np.eye(4), check=False)
        polys = [pg.buffer(0) for pg in p2.polygons_full]
        g = unary_union(polys)
        if g.is_empty: continue
        op = g.buffer(-width / 2).buffer(width / 2)
        v += (g.area - op.area) * step
    return v

def man(m):
    m = m.copy(); m.merge_vertices()
    return mf.Manifold(mf.Mesh(vert_properties=np.asarray(m.vertices, np.float32), tri_verts=np.asarray(m.faces, np.uint32)))

rows = []
for pkg in sorted(glob.glob(os.path.join(a.private, "*", "package"))):
    i = os.path.basename(os.path.dirname(pkg))
    if a.ids and i not in a.ids: continue
    files = sorted(glob.glob(os.path.join(pkg, f"{i}-*-colour-*.stl")))
    sizes = sorted({os.path.basename(f)[len(i) + 1:].split("-colour-")[0] for f in files})
    for size in sizes:
        if a.size != "all" and size != a.size and not (a.size == "main-170" and size == "native"): continue
        bodies = {os.path.basename(f).split("-colour-")[1][:-4]: trimesh.load(f) for f in files if f"-{size}-colour-" in f}
        issues, info = [], []
        single = os.path.join(pkg, f"{i}-{size}.stl")
        W = trimesh.load(single) if os.path.exists(single) else None
        for n, m in bodies.items():
            sh = len(m.split(only_watertight=False))
            thin_v = layer_thin(m, W)
            thin = thin_v / max(m.volume, 1e-9) * 100
            ok = m.is_watertight and m.is_winding_consistent and m.volume > 0
            info.append(f"{n}: wt={'y' if m.is_watertight else 'N'} shells={sh} vol={m.volume/1000:.1f}cm3 narrow={thin:.2f}% ({thin_v:.0f} mm3)")
            if not ok: issues.append(f"{n} not watertight/consistent")
            if thin > 1.0 and thin_v > 20.0: issues.append(f"{n} narrow {thin:.1f}% ({thin_v:.0f} mm3)")
        ms = {n: man(m) for n, m in bodies.items()}
        for (x, mx), (y, my) in itertools.combinations(ms.items(), 2):
            ov = (mx ^ my).volume()
            if ov > 1.0: issues.append(f"overlap {x}/{y} {ov:.1f} mm3")
        single = os.path.join(pkg, f"{i}-{size}.stl")
        if os.path.exists(single):
            s = trimesh.load(single); tot = sum(m.volume for m in bodies.values())
            if abs(tot - s.volume) > 0.01 * s.volume: issues.append(f"bodies {tot/1000:.1f} vs single {s.volume/1000:.1f} cm3")
        rows.append((i, size, "PASS" if not issues else "FIX", "; ".join(issues) or "-", " / ".join(info)))
        print(i, size, rows[-1][2], rows[-1][3], "|", rows[-1][4], flush=True)
out = ["# Colour-body checks (multicolour packages)", "", "tools/check_color_bodies.py: each colour body checked on its own (watertight, winding, shells, colour regions narrower than 0.8 mm per layer), plus pairwise overlap and the volume match with the single-body file. Geometry stays private.", "",
       "| Model | Size | Result | Issues | Bodies |", "|---|---|---|---|---|"] + [f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} |" for r in rows]
if not a.ids: open(os.path.join(ROOT, "research/listings/COLOR-BODIES.md"), "w").write("\n".join(out) + "\n")
