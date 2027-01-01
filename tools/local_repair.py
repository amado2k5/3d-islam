#!/usr/bin/env python3
"""
local_repair.py: repair and validate a Meshy STL/GLB/OBJ on your own computer.

Writes 170 mm (main) and 210 mm (large) print files, STL + 3MF, plus a report and a thin-feature heat map.
Paid files stay private: the script refuses to write inside a git repository.

  python3 -m venv ~/3dtools && source ~/3dtools/bin/activate
  pip install "trimesh>=4.4" numpy scipy rtree networkx lxml manifold3d pymeshfix fast-simplification
  python3 local_repair.py ~/Downloads/haram-meshy-v2.stl --id masjid-al-haram --out ~/3d-private

Options:
  --target-faces 400000   decimate before repair (Meshy exports are often 1-2 M triangles)
  --up z|y                up axis of the input (STL from Meshy is usually z; GLB is y; default: auto)
  --base-cut 0.6          slice this many mm off the bottom to create a flat, full-contact base (0 = off)
  --min-wall 0.8          hard limit in mm (2 perimeters of a 0.4 mm nozzle); --warn-wall 1.2
  --keep-islands 0.01     drop disconnected specks smaller than this fraction of the model's diagonal (debris)
Exit code: 0 = all sizes PASS, 1 = at least one FAIL, 2 = could not load/repair.
Nothing here makes a file "ready to sell". You still need a visual check, a test print and your approval.
"""
import argparse, json, math, os, sys, time
import numpy as np
import trimesh

SIZES = {"main-170": (170.0, 170.0, 170.0), "large-210": (210.0, 210.0, 240.0)}

def log(*a): print(*a, flush=True)

def in_git(path):
    p = os.path.abspath(path)
    while True:
        if os.path.isdir(os.path.join(p, ".git")): return p
        q = os.path.dirname(p)
        if q == p: return None
        p = q

def topology(m):
    """Real topology from the merged mesh: edge->face incidence, boundaries, components."""
    mm = m.copy(); mm.merge_vertices(digits_vertex=5)
    e = np.sort(mm.edges, axis=1)
    _, counts = np.unique(e, axis=0, return_counts=True)
    comps = trimesh.graph.connected_components(mm.face_adjacency, nodes=np.arange(len(mm.faces)), min_len=1)
    return {"triangles": int(len(mm.faces)), "vertices": int(len(mm.vertices)),
            "edges_boundary(1 face)": int((counts == 1).sum()), "edges_manifold(2 faces)": int((counts == 2).sum()),
            "edges_nonmanifold(>2 faces)": int((counts > 2).sum()), "edges_with_4_faces": int((counts == 4).sum()),
            "degenerate_faces": int((mm.area_faces < 1e-12).sum()), "components": int(len(comps)),
            "watertight": bool(mm.is_watertight), "winding_consistent": bool(mm.is_winding_consistent),
            "extents": [round(float(x), 3) for x in mm.extents]}

def decimate(m, faces):
    if len(m.faces) <= faces:
        m = m.copy(); m.merge_vertices(digits_vertex=5); return m
    log(f"  decimating {len(m.faces):,} -> {faces:,} triangles")
    import fast_simplification
    m = m.copy(); m.merge_vertices(digits_vertex=5)   # STL stores every triangle separately; weld first
    v, f = fast_simplification.simplify(np.asarray(m.vertices, np.float32), np.asarray(m.faces, np.int32), target_count=faces)
    return trimesh.Trimesh(v, f, process=True)

def to_manifold(m):
    import manifold3d as mf
    man = mf.Manifold(mf.Mesh(vert_properties=np.asarray(m.vertices, np.float32), tri_verts=np.asarray(m.faces, np.uint32)))
    return man if man.status() == mf.Error.NoError and not man.is_empty() else None

def from_manifold(man):
    o = man.to_mesh(); return trimesh.Trimesh(o.vert_properties[:, :3], o.tri_verts, process=True)

def repair(m, keep_frac):
    """Per-piece MeshFix (fixes >2-face edges, holes, self-overlaps), drop debris, then boolean-union into one solid."""
    import pymeshfix, manifold3d as mf
    m = m.copy(); m.merge_vertices(digits_vertex=5)
    pieces = m.split(only_watertight=False)
    diag = float(np.linalg.norm(m.extents))
    mans, dropped, fixed, notes = [], 0, 0, []
    for i, p in enumerate(pieces):
        pd = float(np.linalg.norm(p.extents))
        if pd < keep_frac * diag:           # specks/debris only; long thin parts (minarets) are kept
            dropped += 1; notes.append(f"piece {i}: dropped as debris ({pd:.2f} mm across)"); continue
        man = to_manifold(p) if p.is_watertight else None
        if man is None:
            mf_ = pymeshfix.MeshFix(np.asarray(p.vertices, float), np.asarray(p.faces, np.int32))
            mf_.repair(joincomp=False, remove_smallest_components=False)
            q = trimesh.Trimesh(mf_.points, mf_.faces, process=True)
            if len(q.faces):
                trimesh.repair.fix_normals(q); man = to_manifold(q)
            if man is None:
                dropped += 1; notes.append(f"piece {i}: {len(p.faces)} faces, {pd:.1f} mm across: UNREPAIRABLE, dropped (check visually)"); continue
            notes.append(f"piece {i}: repaired by MeshFix ({len(p.faces)} -> {len(q.faces)} faces)")
        mans.append(man); fixed += 1
    if not mans: raise RuntimeError("no piece could be repaired into a closed solid")
    union = mf.Manifold.batch_boolean(mans, mf.OpType.Add) if len(mans) > 1 else mans[0]
    out = from_manifold(union)
    return out, {"pieces_in": len(pieces), "pieces_kept": fixed, "pieces_dropped": dropped, "notes": notes[:200]}

def orient_and_base(m, up, base_cut):
    if up == "y": m.apply_transform(trimesh.transformations.rotation_matrix(math.pi / 2, [1, 0, 0]))
    m.apply_translation([-m.bounds[0][0] - m.extents[0] / 2, -m.bounds[0][1] - m.extents[1] / 2, -m.bounds[0][2]])
    if base_cut > 0:
        import manifold3d as mf
        man = to_manifold(m)
        if man is not None:
            man = man.trim_by_plane([0, 0, 1], base_cut)
            m = from_manifold(man); m.apply_translation([0, 0, -m.bounds[0][2]])
    return m

def thickness(m, n=20000, seed=1):
    """Ray-sampled local wall thickness per sampled face (inward ray to opposite wall)."""
    pts, fi = trimesh.sample.sample_surface(m, n, seed=seed)
    nr = m.face_normals[fi]; eps = 1e-4 * float(np.linalg.norm(m.extents)); org = pts - nr * eps
    d = np.full(len(pts), np.nan)
    for s in range(0, len(pts), 500):   # small batches keep memory low on 8 GB laptops
        loc, ir, _ = m.ray.intersects_location(org[s:s + 500], -nr[s:s + 500], multiple_hits=False)
        d[s + ir] = np.linalg.norm(loc - org[s + ir], axis=1) + eps
    d[d < 2 * eps] = np.nan   # self-hits from coplanar/overlapping faces are not walls
    return fi, d

def thin_stats(d, scale, minw, warnw):
    t = d[~np.isnan(d)] * scale
    if len(t) == 0: return None
    return {"p01_mm": round(float(np.percentile(t, 1)), 3), "p05_mm": round(float(np.percentile(t, 5)), 3),
            "median_mm": round(float(np.median(t)), 3), "pct_below_min": round(100 * float(np.mean(t < minw)), 2),
            "pct_below_1mm": round(100 * float(np.mean(t < 1.0)), 2), "pct_below_warn": round(100 * float(np.mean(t < warnw)), 2)}

def heatmap(m, fi, d, scale, minw, warnw, path):
    col = np.tile(np.array([200, 200, 200, 255], np.uint8), (len(m.faces), 1))
    t = d * scale
    col[fi[t < warnw]] = [255, 170, 0, 255]; col[fi[t < minw]] = [230, 30, 30, 255]
    h = m.copy(); h.visual = trimesh.visual.ColorVisuals(h, face_colors=col)
    h.apply_transform(trimesh.transformations.rotation_matrix(-math.pi / 2, [1, 0, 0])); h.export(path)

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input"); ap.add_argument("--id", required=True); ap.add_argument("--out", required=True)
    ap.add_argument("--version", default=None); ap.add_argument("--target-faces", type=int, default=400000)
    ap.add_argument("--up", choices=["auto", "z", "y"], default="auto"); ap.add_argument("--base-cut", type=float, default=0.0)
    ap.add_argument("--min-wall", type=float, default=0.8); ap.add_argument("--warn-wall", type=float, default=1.2)
    ap.add_argument("--keep-islands", type=float, default=0.01); ap.add_argument("--samples", type=int, default=8000)
    ap.add_argument("--native", action="store_true", help="validate at the input's own size instead of 170/210 mm (flat or functional items)")
    ap.add_argument("--large-scale", type=float, default=0.0, help="with --native: also write an enlarged copy, e.g. 1.4")
    a = ap.parse_args()
    g = in_git(a.out)
    if g: sys.exit(f"REFUSING to write inside git repository {g}. Choose a private folder such as ~/3d-private.")
    ver = a.version or time.strftime("v%Y%m%d-%H%M%S")
    if not a.version:   # two runs in the same second (multi-part kits) must not overwrite each other's report
        base_ver, n = ver, 1
        while os.path.exists(os.path.join(os.path.abspath(a.out), a.id, ver)):
            n += 1; ver = f"{base_ver}-{n}"
    out = os.path.join(os.path.abspath(a.out), a.id, ver); os.makedirs(out, exist_ok=True)
    up = a.up if a.up != "auto" else ("y" if a.input.lower().endswith((".glb", ".gltf")) else "z")
    t0 = time.time()
    log(f"Loading {a.input}")
    try: raw = trimesh.load(a.input, force="mesh", process=False)
    except Exception as e: log("LOAD ERROR", e); sys.exit(2)
    rep = {"input": os.path.abspath(a.input), "id": a.id, "version": ver, "up_axis": up, "raw_topology": topology(raw)}
    log("  raw:", json.dumps(rep["raw_topology"]))
    m = decimate(raw, a.target_faces)
    try: m, rinfo = repair(m, a.keep_islands)
    except Exception as e: rep["error"] = str(e); json.dump(rep, open(os.path.join(out, "report.json"), "w"), indent=1); log("REPAIR ERROR", e); sys.exit(2)
    m = orient_and_base(m, up, a.base_cut)
    rep["repair"] = rinfo; rep["repaired_topology"] = topology(m)
    deb = [n_ for n_ in rinfo["notes"] if "debris" in n_]
    if deb: log(f"  dropped {len(deb)} debris specks (< {a.keep_islands*100:.0f}% of model size)")
    for n_ in rinfo["notes"]:
        if "UNREPAIRABLE" in n_: log("  " + n_)
    log("  repaired:", json.dumps(rep["repaired_topology"]))
    fi, d = thickness(m, a.samples)
    rep["results"] = {}; ok = True
    sizes = SIZES
    if a.native:   # functional/flat items (trays, tiles, pennants): validate at their design size, optional enlarged copy
        sizes = {"native": tuple(float(e) for e in m.extents)}
        if a.large_scale:
            sizes[f"large-x{a.large_scale:g}"] = tuple(float(e) * a.large_scale for e in m.extents)
    for name, lim in sizes.items():
        s = min(l / e for l, e in zip(lim, m.extents))
        mm = m.copy(); mm.apply_scale(s)
        th = thin_stats(d, s, a.min_wall, a.warn_wall)
        topo = rep["repaired_topology"]
        bed = float(mm.area_faces[(mm.face_normals[:, 2] < -0.99) & (mm.triangles_center[:, 2] < 0.05)].sum())
        fails, warns = [], []
        if not topo["watertight"]: fails.append("not watertight")
        if topo["edges_nonmanifold(>2 faces)"]: fails.append(f"{topo['edges_nonmanifold(>2 faces)']} zero-thickness contacts remain (parts touching only along an edge/point; thicken or merge them in Meshy/Blender)")
        if topo["components"] > 1: warns.append(f"{topo['components']} separate bodies (check for floating parts)")
        if th:
            area = float(mm.area)
            th["thin_area_below_min_mm2"] = round(area * th["pct_below_min"] / 100, 1)
            th["thin_area_below_warn_mm2"] = round(area * th["pct_below_warn"] / 100, 1)
            # area-based rule: a few thin minarets are a small % of a big model but still fail to print
            if th["pct_below_min"] > 1.0 or th["thin_area_below_min_mm2"] > 25:
                fails.append(f"{th['thin_area_below_min_mm2']} mm2 ({th['pct_below_min']}%) of surface is thinner than {a.min_wall} mm; see thin-map (red)")
            elif th["pct_below_warn"] > 5.0 or th["thin_area_below_warn_mm2"] > 100:
                warns.append(f"{th['thin_area_below_warn_mm2']} mm2 thinner than {a.warn_wall} mm; see thin-map (orange)")
        if bed < 100: warns.append(f"small flat bed contact ({bed:.0f} mm2): try --base-cut 0.6 or a brim")
        if any(e > l + 0.01 for e, l in zip(mm.extents, lim)): fails.append("exceeds build volume")
        v = "PASS" if not fails else "FAIL"; ok &= v == "PASS"
        base = os.path.join(out, f"{a.id}-{name}")
        mm.export(base + ".stl"); mm.export(base + ".3mf")
        heatmap(mm, fi, d, s, a.min_wall, a.warn_wall, base + "-thin-map.glb")
        rep["results"][name] = {"verdict": v, "fails": fails, "warnings": warns, "scale": round(s, 5),
            "extents_mm": [round(float(x), 2) for x in mm.extents], "triangles": int(len(mm.faces)),
            "volume_cm3": round(float(mm.volume) / 1000, 2), "bed_contact_mm2": round(bed, 1), "wall_thickness": th,
            "files": [base + ".stl", base + ".3mf", base + "-thin-map.glb"]}
        log(f"  {name}: {v} extents={rep['results'][name]['extents_mm']} walls={th} fails={fails} warnings={warns}")
    rep["verdict"] = "PASS" if ok else "FAIL"; rep["publishable"] = False; rep["seconds"] = round(time.time() - t0, 1)
    rep["note"] = "Red/orange in *-thin-map.glb = walls below min/warn thickness. Fix in Meshy (thicker minarets, solid railings) or by scaling up. Minaret count and likeness need a visual check."
    json.dump(rep, open(os.path.join(out, "report.json"), "w"), indent=1)
    log(f"\nVERDICT {rep['verdict']}  ->  {out}")
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
