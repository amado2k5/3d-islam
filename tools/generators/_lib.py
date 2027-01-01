"""Shared helpers for islam.museum parametric mosque generators (reproducible, printable).

Every generator builds colour groups from primitives, unions them with manifold3d into
disjoint, watertight bodies and exports a merged STL, per-colour STLs and a 3MF to a private
directory outside any git repo. Then run tools/local_repair.py on the merged STL to make and
validate the 170 mm and 210 mm print files.
"""
import argparse, json, math, os, subprocess, sys
import numpy as np, trimesh
import manifold3d as mf
from trimesh.creation import box, cylinder, cone, revolve

def at(m, x=0.0, y=0.0, z=0.0, rz=0.0):
    if rz:
        m.apply_transform(trimesh.transformations.rotation_matrix(math.radians(rz), [0, 0, 1]))
    m.apply_translation([x, y, z])
    return m

def blk(sx, sy, sz, x=0.0, y=0.0, z0=0.0):
    """Box sitting on z0."""
    return at(box([sx, sy, sz]), x, y, z0 + sz / 2)

def cyl(r, h, x=0.0, y=0.0, z0=0.0, sections=32):
    return at(cylinder(radius=r, height=h, sections=sections), x, y, z0 + h / 2)

def dome(r, x=0.0, y=0.0, z0=0.0, rise=1.0, drum=0.0, sections=32, pointed=0.0):
    """Dome on an optional drum, made by revolving a profile; pointed>0 adds an ogee-like tip."""
    n = 14
    pts = [(0.0, 0.0), (r, 0.0), (r, drum)]
    for i in range(1, n):
        t = (math.pi / 2) * i / n
        pts.append((r * math.cos(t), drum + r * rise * math.sin(t) + pointed * r * (i / n) ** 4))
    pts.append((0.0, drum + r * rise + pointed * r))
    return at(revolve(np.array(pts), sections=sections), x, y, z0)

def arch_cutter(w, h, depth, along="y"):
    """Prism for a round-headed blind arch; opening width w, total height h, cut depth."""
    r = w / 2
    body = blk(w, depth, h - r, 0, 0, 0)
    head = at(cylinder(radius=r, height=depth, sections=20), 0, 0, 0)
    head.apply_transform(trimesh.transformations.rotation_matrix(math.pi / 2, [1, 0, 0]))
    head.apply_translation([0, 0, h - r])
    m = union([body, head])
    if along == "x":
        m = at(m, rz=90)
    return m

def arcade(x0, x1, y_face, z0, w, h, pier, depth, outward, along="y"):
    """Row of blind arches cut into a wall face. along='y': face normal is +/-y at y=y_face."""
    cuts, step = [], w + pier
    n = int((x1 - x0 + pier) // step)
    start = (x0 + x1) / 2 - (n * step - pier) / 2 + w / 2
    for i in range(n):
        c = start + i * step
        if along == "y":
            cuts.append(at(arch_cutter(w, h, depth * 2, "y"), c, y_face, z0))
        else:
            cuts.append(at(arch_cutter(w, h, depth * 2, "x"), y_face, c, z0))
    return cuts

def minaret(x, y, z0, tiers, base_w, shaft_r, height, finial_r=0.9, sections=8):
    """Square base, octagonal shaft, balconies at the given fractions of height, cap cone, finial.
    Returns (body_meshes, tip_meshes). All features >= 1.2 mm at the 170 mm size."""
    body, tip = [], []
    base_h = height * 0.16
    body.append(blk(base_w, base_w, base_h, x, y, z0))
    shaft_top = height * 0.86
    body.append(cyl(shaft_r, shaft_top - base_h + 0.4, x, y, z0 + base_h - 0.4, sections))
    for f in tiers:
        hz = z0 + height * f
        body.append(cyl(shaft_r + 0.8, 1.2, x, y, hz, 16))                        # balcony slab, 0.8 mm overhang
        body.append(cyl(shaft_r + 0.4, 0.8, x, y, hz - 0.8, 16))                  # corbel step under it
    upper_r = max(shaft_r * 0.78, 1.5)
    body.append(cyl(upper_r, height * 0.06 + 0.4, x, y, z0 + shaft_top - 0.4, sections))
    cap_z = z0 + height * 0.92
    body.append(cyl(upper_r + 0.6, 1.2, x, y, cap_z - 1.0, 16))                    # collar: 1.2 mm thick, no thin lip
    tip.append(at(cone(radius=upper_r, height=height * 0.06, sections=16), x, y, cap_z + 0.1))
    tip.append(cyl(finial_r, height * 0.04 + 0.6, x, y, cap_z + height * 0.05 - 0.6, 12))
    tip.append(at(trimesh.creation.icosphere(subdivisions=2, radius=finial_r * 1.5), x, y, cap_z + height * 0.07))
    return body, tip

def to_man(m):
    m = m.copy(); m.merge_vertices()
    if m.volume < 0:
        m.invert()
    return mf.Manifold(mf.Mesh(vert_properties=np.asarray(m.vertices, dtype=np.float32),
                               tri_verts=np.asarray(m.faces, dtype=np.uint32)))

def from_man(x):
    o = x.to_mesh()
    return trimesh.Trimesh(vertices=o.vert_properties[:, :3], faces=o.tri_verts, process=True)

def union(meshes):
    return from_man(mf.Manifold.batch_boolean([to_man(m) for m in meshes], mf.OpType.Add))

def subtract(mesh, cutters):
    if not cutters:
        return mesh
    return from_man(to_man(mesh) - mf.Manifold.batch_boolean([to_man(c) for c in cutters], mf.OpType.Add))

def private_out(default):
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.expanduser(default),
                    help="output dir; must be OUTSIDE any git repo (sale files stay private)")
    out = os.path.abspath(ap.parse_args().out)
    p = out
    while not os.path.exists(p):
        p = os.path.dirname(p)
    if subprocess.run(["git", "-C", p, "rev-parse"], capture_output=True).returncode == 0:
        sys.exit(f"refusing to write sale files inside a git repo: {out}")
    os.makedirs(out, exist_ok=True)
    return out

def _bad_edges(m):
    m = m.copy(); m.merge_vertices()
    e, c = np.unique(m.edges_sorted, axis=0, return_counts=True)
    return m.vertices[e[c != 2]]

def _thin(m, s):
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    argv, sys.argv = sys.argv, sys.argv[:1]
    import local_repair as lr
    sys.argv = argv
    ms = m.copy(); ms.apply_scale(s)
    if len(ms.faces) == 0: return 0.0, 0.0
    fi, d = lr.thickness(ms, 4000)[:2]
    frac = float((d < 0.8).mean()) if len(d) else 0.0
    return frac * 100, frac * float(ms.area)

def fix_color_bodies(final, whole, taken, main=170.0, grow_mm=1.2, weld_mm=0.3):
    """Make each colour body printable on its own (checked at the 170 mm main scale):
    - sealed cavities filled in the whole are added to the largest body (colour volumes then equal the single body);
    - shells that touch only along an edge (non-manifold) are welded with a small same-colour bridge taken from neighbours.
    The union of the bodies is unchanged, so the merged single-body file and its validation stay valid."""
    s = main / float(max(whole.extents)); log = []
    W = to_man(whole)
    big = max(final, key=lambda k: final[k].volume)
    gap = W - taken
    if gap.volume() > 1e-6:
        final[big] = from_man(to_man(final[big]) + gap); log.append(f"cavity fill -> {big}")
    def take(k, add):
        add = add ^ W
        final[k] = from_man(to_man(final[k]) + add)
        for j in final:
            if j != k: final[j] = from_man(to_man(final[j]) - add)
    for _ in range(3):
        todo = [(k, _bad_edges(final[k])) for k in final]
        todo = [(k, b) for k, b in todo if len(b)]
        if not todo: break
        for k, b in todo:
            r = weld_mm / s
            caps = [trimesh.creation.cylinder(radius=r, segment=[p0, p1], sections=8) for p0, p1 in b.reshape(-1, 2, 3) if np.linalg.norm(p1 - p0) > 1e-6]
            caps += [at(trimesh.creation.icosphere(subdivisions=1, radius=r * 1.2), *p) for p in b.reshape(-1, 3)]
            take(k, mf.Manifold.batch_boolean([to_man(c) for c in caps], mf.OpType.Add))
            log.append(f"weld {k}: {len(b) // 2} edges")
    left = [k for k in final if len(_bad_edges(final[k]))]
    if left: log.append("STILL NON-MANIFOLD: " + ",".join(left))
    return final, log

def finish(name, groups, colors, order, out, facts):
    """groups: {colour: [meshes]} (cutters already applied). order: priority for disjoint colours."""
    merged = {k: union(v) for k, v in groups.items() if v}
    taken, final = None, {}
    for k in order:
        m = to_man(merged[k])
        if taken is not None:
            m = m - taken
        final[k] = from_man(m)
        taken = to_man(merged[k]) if taken is None else taken + to_man(merged[k])
    whole = from_man(taken)
    # sealed cavities (e.g. an arch recess closed off by a portal in front of it) appear as inverted inner shells;
    # fill them so the print body is solid
    shells = whole.split(only_watertight=False)
    cavities = [s for s in shells if s.volume < 0]
    if cavities:
        whole = max(shells, key=lambda s: s.volume)
    facts = dict(facts, filled_cavities=len(cavities))
    final, cfix = fix_color_bodies(final, whole, taken)
    facts = dict(facts, color_body_fixes=cfix)
    p = os.path.join(out, f"{name}.stl"); data = trimesh.exchange.stl.export_stl(whole)
    if not (os.path.exists(p) and open(p, "rb").read() == data):   # keep the validated file untouched when unchanged
        open(p, "wb").write(data)
    scene = trimesh.Scene()
    for k, m in final.items():
        m.visual = trimesh.visual.ColorVisuals(m, face_colors=colors[k])
        m.export(os.path.join(out, f"{name}-{k}.stl"))
        scene.add_geometry(m, node_name=k, geom_name=k)
    scene.export(os.path.join(out, f"{name}.3mf"))
    rep = dict(facts, extents_mm=[round(float(v), 2) for v in whole.extents], watertight=bool(whole.is_watertight),
               bodies=len(whole.split(only_watertight=False)), triangles=int(len(whole.faces)),
               volume_cm3=round(float(whole.volume) / 1000, 1), colors={k: colors[k] for k in final})
    json.dump(rep, open(os.path.join(out, "generator-report.json"), "w"), indent=1)
    print(json.dumps(rep, indent=1))
    assert rep["watertight"] and rep["bodies"] == 1, "generator output must be one watertight body"
    return rep

def gable(sx, sy, h, x=0.0, y=0.0, z0=0.0):
    """Gabled roof prism, ridge along y from y to y+sy, base width sx, ridge height h above z0."""
    from shapely.geometry import Polygon
    tri = trimesh.creation.extrude_polygon(Polygon([(-sx / 2, 0), (sx / 2, 0), (0, h)]), sy)
    tri.apply_transform(trimesh.transformations.rotation_matrix(math.pi / 2, [1, 0, 0]))
    return at(tri, x, y + sy, z0)

def ngon(apothem, h, n, x=0.0, y=0.0, z0=0.0):
    """Regular n-gon prism with flat faces normal to the axes (for n = 8: faces at 0, 45, 90 ... deg)."""
    r = apothem / math.cos(math.pi / n)
    m = cylinder(radius=r, height=h, sections=n)
    return at(m, x, y, z0 + h / 2, rz=180.0 / n)

def face_arches(apothem, n, z0, w, h, pier, depth, count):
    """Blind arch cutters on every face of a regular n-gon prism (centered at origin)."""
    cuts = []
    for k in range(n):
        a = 2 * math.pi * k / n
        step = w + pier
        for i in range(count):
            off = (i - (count - 1) / 2) * step
            c = at(arch_cutter(w, h, depth * 2, "y"), off, 0, 0)
            c = at(c, rz=math.degrees(a) - 90)
            cuts.append(at(c, apothem * math.cos(a), apothem * math.sin(a), z0))
    return cuts

def helix_ramp(r_bottom, r_top, z0, height, turns, width, thick, x=0.0, y=0.0, seg_per_turn=48, ccw=True):
    """Helical ramp of box segments wound round a tapering core (Malwiya-style). Segments overlap
    so the union is one solid; 'width' sticks out from the core surface, 'thick' is vertical."""
    n = int(turns * seg_per_turn); out = []
    for i in range(n):
        t = (i + 0.5) / n
        a = (1 if ccw else -1) * 2 * math.pi * turns * t
        r = r_bottom + (r_top - r_bottom) * t
        seg_len = 2 * math.pi * (r + width / 2) / seg_per_turn * 1.35
        b = blk(width + 1.0, seg_len, thick, 0, 0, 0)       # +1.0 mm sunk into the core
        b = at(b, rz=math.degrees(a))
        out.append(at(b, x + (r + width / 2 - 0.5) * math.cos(a), y + (r + width / 2 - 0.5) * math.sin(a), z0 + height * t - thick / 2))
    return out

def frustum(r0, r1, h, x=0.0, y=0.0, z0=0.0, sections=48):
    return at(revolve(np.array([(0, 0), (r0, 0), (r1, h), (0, h)]), sections=sections), x, y, z0)

def merlons(x0, x1, y, z0, size=1.6, along="x"):
    """Row of square merlons (size^3) every 2*size along a wall top."""
    out, n = [], int((x1 - x0) // (2 * size))
    for i in range(n):
        c = x0 + size + i * 2 * size
        out.append(blk(size, size, size, c, y, z0) if along == "x" else blk(size, size, size, y, c, z0))
    return out

def ottoman_minaret(x, y, z0, height, balconies, shaft_r=2.4, base_w=6.0, sections=12):
    """Ottoman 'pencil' minaret: square base, polygonal shaft, balconies (slab 1.2 mm over a corbel step),
    short upper shaft, 1.2 mm collar, tall conical cap, finial. Returns (body, tips)."""
    body, tips = [], []
    bh = height * 0.10
    body.append(blk(base_w, base_w, bh, x, y, z0))
    body.append(frustum(base_w * 0.5, shaft_r + 0.3, height * 0.04, x, y, z0 + bh - 0.2, sections))   # transition
    top = height * 0.80
    body.append(cyl(shaft_r, top - bh, x, y, z0 + bh, sections))
    for f in balconies:
        hz = z0 + height * f
        body.append(cyl(shaft_r + 0.4, 0.8, x, y, hz - 0.8, 16))
        body.append(cyl(shaft_r + 0.9, 1.2, x, y, hz, 16))
    ur = max(shaft_r * 0.8, 1.6)
    body.append(cyl(ur, height * 0.05, x, y, z0 + top - 0.3, sections))
    cz = z0 + top + height * 0.05 - 0.5
    body.append(cyl(ur + 0.5, 1.2, x, y, cz, 16))
    tips.append(at(cone(radius=ur + 0.5, height=height * 0.14, sections=16), x, y, cz + 1.0))
    tips.append(cyl(0.9, height * 0.03 + height * 0.14 * 0.45, x, y, cz + 1.0 + height * 0.14 * 0.55, 12))   # rod covers the slender cone tip
    tips.append(at(trimesh.creation.icosphere(subdivisions=2, radius=1.2), x, y, cz + height * 0.17 + 0.6))
    return body, tips

def half_dome(r, x, y, z0, facing_deg, rise=1.0, sections=48):
    """Half dome whose open (flat) side faces away from facing_deg; the curved side points to facing_deg."""
    d = dome(r, 0, 0, 0, rise=rise, sections=sections)
    n = [math.cos(math.radians(facing_deg)), math.sin(math.radians(facing_deg)), 0]
    d = d.slice_plane([0, 0, 0], n, cap=True)
    return at(d, x, y, z0)

def onion_dome(r, x=0.0, y=0.0, z0=0.0, bulge=1.18, height=None, sections=32, neck=0.0):
    """Bulbous (onion) dome: base radius r, widest r*bulge at about 35 % of its height, pointed top.
    The bulge overhang stays within about 20 degrees of vertical, so it prints without supports."""
    h = height or 2.1 * r
    pts = [(0.0, 0.0), (r, 0.0)]
    if neck:
        pts.append((r, neck))
    prof = [(0.12, 1.06), (0.35, bulge), (0.55, 1.0), (0.72, 0.72), (0.86, 0.38), (0.95, 0.14), (1.0, 0.0)]
    for t, k in prof:
        pts.append((r * k if k > 0 else 0.0, neck + h * t))
    return at(revolve(np.array(pts), sections=sections), x, y, z0)

def pishtaq(w, d, h, x, y, z0, rz=0.0, arch_w=None, arch_h=None, recess=2.4):
    """Iwan portal: a block w wide, d deep and h high with a tall pointed-looking arched recess on its
    front face (-y before rotation). Returns the mesh."""
    aw, ah = arch_w or w * 0.55, arch_h or h * 0.72
    body = blk(w, d, h, 0, 0, 0)
    cut = at(arch_cutter(aw, ah, recess * 2, "y"), 0, -d / 2, 0.0)
    cut2 = at(blk(aw * 0.5, recess * 2, ah * 0.12, 0, 0, 0), 0, -d / 2, ah - aw * 0.5 + aw * 0.5 * 0.85)   # raise the crown: pointed look
    return at(at(subtract(body, [cut, cut2]), rz=rz), x, y, z0)

def chhatri(x, y, z0, r=2.6, h=3.0, sections=8):
    """Solid Mughal kiosk: octagonal block, overhanging eave slab (0.6 mm), small dome + finial."""
    out = [cyl(r, h, x, y, z0, sections), cyl(r + 0.6, 1.0, x, y, z0 + h - 0.2, sections),
           dome(r, x, y, z0 + h + 0.6, rise=1.0, sections=16, pointed=0.3),
           cyl(0.8, 2.4, x, y, z0 + h + 0.6 + r * 1.3 - 0.6, 12)]
    return out

def hip_roof(sx, sy, h, x=0.0, y=0.0, z0=0.0, eave=0.8, slab=1.2):
    """Chinese-style hipped roof: a 1.2 mm eave slab overhanging 0.8 mm, then a hipped pyramid/ridge.
    Overhang 0.8 mm only, so it prints without supports."""
    out = [blk(sx + 2 * eave, sy + 2 * eave, slab, x, y, z0)]
    r = min(sx, sy) / 2 + eave
    ridge = max(sx, sy) - min(sx, sy)
    # square plan: one pyramid; oblong plan: two pyramids joined along the ridge
    out.append(at(cone(radius=r * math.sqrt(2), height=h, sections=4), x, y, z0 + slab - 0.2, rz=45)
               if ridge < 1 else at(union([at(cone(radius=r * math.sqrt(2), height=h, sections=4), -ridge / 2 if sx >= sy else 0, 0 if sx >= sy else -ridge / 2, 0, rz=45),
                                             at(cone(radius=r * math.sqrt(2), height=h, sections=4), ridge / 2 if sx >= sy else 0, 0 if sx >= sy else ridge / 2, 0, rz=45)]), x, y, z0 + slab - 0.2))
    return out

def finish_pieces(name, pieces, out, facts, color=(214, 178, 92, 255), gap=6.0, plate_max=170.0, relief_z=None,
                  relief_color=(214, 170, 60, 255), base_color=(240, 236, 225, 255)):
    """Multi-part kits: union each piece's meshes into one watertight solid, lay the pieces out in a row
    (wrapping to stay within plate_max), export the plate STL (validate with local_repair.py --native), one STL
    per piece and a report. pieces: {piece_name: [meshes]}."""
    solids = {k: union(v) for k, v in pieces.items()}
    x = y = row_h = 0.0; placed = []
    for k, m in solids.items():
        m = m.copy(); b = m.bounds
        m.apply_translation([-b[0][0], -b[0][1], -b[0][2]])
        w, d = m.extents[0], m.extents[1]
        if x > 0 and x + w > plate_max:
            x, y, row_h = 0.0, y + row_h + gap, 0.0
        m.apply_translation([x, y, 0]); x += w + gap; row_h = max(row_h, d)
        placed.append((k, m))
    for k, m in placed:
        m.export(os.path.join(out, f"{name}-{k}.stl"))
    plate = trimesh.util.concatenate([m for _, m in placed])
    plate.apply_translation(-plate.bounds.mean(axis=0) * [1, 1, 0])
    plate.export(os.path.join(out, f"{name}.stl"))    # check each piece with local_repair.py --native when the plate exceeds the bed
    facts = dict(facts, plate_fits_170=bool(max(plate.extents[:2]) <= plate_max))
    colors = {"part": list(color)}
    if relief_z is None:
        plate.visual = trimesh.visual.ColorVisuals(plate, face_colors=list(color))
        plate.export(os.path.join(out, f"{name}-part.stl"))
    else:   # preview colours only: everything above relief_z (raised text/details) in the relief colour
        parts = [m for _, m in placed]
        b = trimesh.util.concatenate(parts).bounds; big = b[1] - b[0] + 10; cx, cy = (b[0][:2] + b[1][:2]) / 2
        top = blk(big[0], big[1], 100, cx, cy, relief_z)
        low = blk(big[0], big[1], relief_z + 1, cx, cy, -1)
        colors = {"base": list(base_color), "relief": list(relief_color)}
        for k, cut in (("base", low), ("relief", top)):
            g = trimesh.util.concatenate([from_man(to_man(p) ^ to_man(cut)) for p in parts])
            g.apply_translation([-cx, -cy, 0])
            g.export(os.path.join(out, f"{name}-{k}.stl"))
    rep = dict(facts, pieces={k: [round(float(v), 1) for v in m.extents] for k, m in placed},
               all_watertight=all(m.is_watertight for _, m in placed), extents_mm=[round(float(v), 1) for v in plate.extents],
               colors=colors)
    json.dump(rep, open(os.path.join(out, "generator-report.json"), "w"), indent=1)
    print(json.dumps(rep))
    assert rep["all_watertight"], "every piece must be watertight"
    return rep
