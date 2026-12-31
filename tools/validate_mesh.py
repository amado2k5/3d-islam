#!/usr/bin/env python3
"""Validate (and optionally repair/scale) an incoming mesh for FDM printing.

Usage:
  python3 tools/validate_mesh.py INPUT [--out DIR] [--name SLUG] [--target main|large|both] [--up z|y]

Accepts STL, OBJ, GLB/GLTF, 3MF, PLY (Meshy exports GLB/OBJ/STL/FBX/USDZ; use GLB, OBJ or STL).
Writes DIR/report.json and, when --out is given, repaired+scaled STL, 3MF and GLB preview.
Exit code 0 = PASS, 1 = FAIL (do not publish), 2 = could not load.
"""
import argparse, json, math, os, sys
import numpy as np, trimesh

TARGETS = {  # max X, Y, Z in mm (with margin)
    "main":  (170.0, 170.0, 170.0),   # Bambu A1 mini 180^3 is the smallest common bed
    "large": (210.0, 210.0, 240.0),   # 220 mm-class beds (Ender-3 V3 SE, K1/K1C, Neptune 4) and up
}
MIN_WALL_MM = 0.8        # 2 perimeters of a 0.4 mm nozzle
WARN_WALL_MM = 1.2
MAX_OVERHANG_DEG = 45.0
MAX_TRIS = 1_500_000     # slicers and marketplaces choke on more

def load(path, up):
    m = trimesh.load(path, force="mesh", process=False)  # keep sub-objects separate; repair() unions them
    if not isinstance(m, trimesh.Trimesh) or len(m.faces) == 0:
        raise ValueError("no triangle mesh found")
    if up == "y":   # glTF/Meshy GLB is Y-up; printers are Z-up
        m.apply_transform(trimesh.transformations.rotation_matrix(math.pi/2, [1,0,0]))
    return m

def wall_thickness(m, n=4000, seed=0):
    """Sample surface points, cast a ray inward along -normal, distance to the opposite wall."""
    rng = np.random.default_rng(seed)
    pts, fi = trimesh.sample.sample_surface(m, n, seed=int(rng.integers(1<<31)))
    normals = m.face_normals[fi]
    origins = pts - normals * 1e-3
    try:
        loc, idx_ray, _ = m.ray.intersects_location(origins, -normals, multiple_hits=False)
    except Exception:
        return None
    if len(idx_ray) == 0: return None
    d = np.linalg.norm(loc - origins[idx_ray], axis=1)
    d = d[d > 1e-3]
    if len(d) == 0: return None
    return {"p01": float(np.percentile(d, 1)), "p05": float(np.percentile(d, 5)), "median": float(np.median(d)),
            "frac_below_min": float(np.mean(d < MIN_WALL_MM)), "frac_below_warn": float(np.mean(d < WARN_WALL_MM))}

def analyse(m, scale_to=None):
    r = {}
    m = m.copy()
    if scale_to:
        s = min(t / e for t, e in zip(scale_to, m.extents))
        m.apply_scale(s); r["scale_factor"] = round(float(s), 5)
    m.apply_translation([-m.bounds[0][0] - m.extents[0]/2, -m.bounds[0][1] - m.extents[1]/2, -m.bounds[0][2]])
    edges = m.edges_sorted
    uniq, counts = np.unique(edges, axis=0, return_counts=True)
    bodies = m.split(only_watertight=False)
    zmin = [float(b.bounds[0][2]) for b in bodies]
    floating = [i for i, z in enumerate(zmin) if z > 0.2]
    # bodies that do not touch the bed but may touch another body: check bbox contact
    normals = m.face_normals; areas = m.area_faces
    down = normals[:, 2] < -math.cos(math.radians(90 - MAX_OVERHANG_DEG))
    above_bed = m.triangles_center[:, 2] > 0.3
    overhang_area = float(areas[down & above_bed].sum())
    bed_area = float(areas[(normals[:, 2] < -0.99) & ~above_bed].sum())
    r.update({
        "extents_mm": [round(float(x), 2) for x in m.extents],
        "triangles": int(len(m.faces)),
        "watertight": bool(m.is_watertight),
        "winding_consistent": bool(m.is_winding_consistent),
        "volume_cm3": round(float(m.volume)/1000, 2) if m.is_watertight else None,
        "non_manifold_edges": int((counts > 2).sum()),
        "boundary_edges": int((counts == 1).sum()),
        "degenerate_faces": int((areas < 1e-10).sum()),
        "bodies": len(bodies),
        "bodies_not_on_bed": len(floating),
        "bed_contact_area_mm2": round(bed_area, 1),
        "overhang_area_fraction": round(overhang_area / max(float(areas.sum()), 1e-9), 4),
        "wall_thickness_mm": wall_thickness(m) if m.is_watertight else None,
    })
    return m, r

def verdict(r, target):
    fails, warns = [], []
    if not r["watertight"]: fails.append("not watertight (holes/boundary edges)")
    if r["non_manifold_edges"]: fails.append(f'{r["non_manifold_edges"]} non-manifold edges')
    if not r["winding_consistent"]: fails.append("inconsistent face winding")
    if r["triangles"] > MAX_TRIS: fails.append("too many triangles; decimate")
    lim = TARGETS[target]
    if any(e > l + 0.01 for e, l in zip(r["extents_mm"], lim)): fails.append(f"exceeds {target} build volume {lim}")
    if r["bed_contact_area_mm2"] < 100: warns.append("small flat bed contact; add base or brim")
    if r["bodies"] > 1:
        msg = f'{r["bodies"]} disconnected bodies'
        if r["bodies_not_on_bed"]: msg += f', {r["bodies_not_on_bed"]} not touching the bed (check for floating parts)'
        warns.append(msg)
    w = r.get("wall_thickness_mm")
    if w:
        if w["frac_below_min"] > 0.02: fails.append(f'{w["frac_below_min"]*100:.1f}% of sampled walls < {MIN_WALL_MM} mm')
        elif w["frac_below_warn"] > 0.05: warns.append(f'{w["frac_below_warn"]*100:.1f}% of walls < {WARN_WALL_MM} mm')
    if r["overhang_area_fraction"] > 0.15: warns.append("large overhang area; supports needed")
    return ("PASS" if not fails else "FAIL"), fails, warns

def _clean(b):
    b = b.copy()
    b.merge_vertices(); b.update_faces(b.nondegenerate_faces()); b.update_faces(b.unique_faces())
    b.remove_unreferenced_vertices()
    trimesh.repair.fix_normals(b); trimesh.repair.fill_holes(b)
    return b

REPAIR_LOG = {}

def repair(m):
    """Clean each connected piece separately, then boolean-union all closed pieces into one solid."""
    import manifold3d as mf
    pieces = [_clean(b) for b in m.split(only_watertight=False)]
    mans, dropped_faces = [], 0
    for b in pieces:
        try:
            man = mf.Manifold(mf.Mesh(vert_properties=np.asarray(b.vertices, np.float32), tri_verts=np.asarray(b.faces, np.uint32)))
            if man.status() == mf.Error.NoError and not man.is_empty(): mans.append(man); continue
        except Exception: pass
        dropped_faces += len(b.faces)
    REPAIR_LOG.update({"pieces_in": len(pieces), "pieces_unioned": len(mans), "faces_dropped_unrepairable": int(dropped_faces)})
    if not mans:
        return _clean(m)
    o = mf.Manifold.batch_boolean(mans, mf.OpType.Add).to_mesh() if len(mans) > 1 else mans[0].to_mesh()
    return trimesh.Trimesh(o.vert_properties[:, :3], o.tri_verts, process=True)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("input"); ap.add_argument("--out"); ap.add_argument("--name", default=None)
    ap.add_argument("--target", default="both", choices=["main", "large", "both"]); ap.add_argument("--up", default="auto", choices=["auto", "y", "z"])
    ap.add_argument("--no-repair", action="store_true")
    a = ap.parse_args()
    up = a.up if a.up != "auto" else ("y" if a.input.lower().endswith((".glb", ".gltf")) else "z")
    name = a.name or os.path.splitext(os.path.basename(a.input))[0]
    try: raw = load(a.input, up)
    except Exception as e:
        print(json.dumps({"input": a.input, "error": str(e)})); sys.exit(2)
    _, raw_r = analyse(raw)
    report = {"input": a.input, "up_axis_assumed": up, "raw": raw_r, "results": {}}
    m = raw if a.no_repair else repair(raw)
    report["repair"] = dict(REPAIR_LOG)
    if REPAIR_LOG.get("faces_dropped_unrepairable"):
        report.setdefault("notes", []).append(f'{REPAIR_LOG["faces_dropped_unrepairable"]} faces in open, unrepairable pieces were dropped; review visually')
    ok = True
    for t in (["main", "large"] if a.target == "both" else [a.target]):
        mm, r = analyse(m, scale_to=TARGETS[t])
        v, f, w = verdict(r, t)
        report["results"][t] = {"verdict": v, "fails": f, "warnings": w, **r}
        ok &= v == "PASS"
        if a.out:
            d = os.path.join(a.out, t); os.makedirs(d, exist_ok=True)
            mm.export(os.path.join(d, f"{name}-{t}.stl")); mm.export(os.path.join(d, f"{name}-{t}.3mf"))
            g = mm.copy(); g.apply_transform(trimesh.transformations.rotation_matrix(-math.pi/2, [1,0,0]))
            g.export(os.path.join(d, f"{name}-{t}-preview.glb"))
    report["verdict"] = "PASS" if ok else "FAIL"
    report["publishable"] = False  # always requires human visual review + owner confirmation
    if a.out:
        os.makedirs(a.out, exist_ok=True)
        json.dump(report, open(os.path.join(a.out, "report.json"), "w"), indent=1)
    print(json.dumps(report, indent=1))
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
