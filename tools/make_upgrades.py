#!/usr/bin/env python3
"""Separate colour add-on parts for sold lanterns and lamps. They fit the parts buyers already have, so no bundle has
to be replaced.

- fanoos-classic: six window inserts ("glass"), each a plug that fits the arched window from inside with 0.2 mm
  clearance, plus a 3 mm flange that rests on the inner wall. Print flange-down in translucent filament.
- fanoos-moroccan: a translucent octagonal liner sleeve that drops into the pierced body (0.4 mm clearance) and stops
  below the lid's locating lip.
- arabesque-rosette-lamp, req-mosque-shadow: two rim caps each. A band slips over the existing 5 mm / 4 mm rim with
  0.2 mm clearance, and an end lip covers the wall edge. Print lip-down in silk gold or black.

Virtual fit check against the sold part (the validated generator output in private-3d/<id>/gen): each add-on must
not overlap the part, must sit within the stated clearance, and must pass through its install opening. Output stays
private: private-3d/<id>/upgrade/ (one STL per add-on plus a plate). Check the files with local_repair.py --native and
tools/slice_check.py-style slicing (done by --slice). Writes research/listings/UPGRADES.md (public summary).
Usage: python3 tools/make_upgrades.py [--private /workspace/private-3d] [--slice]
"""
import argparse, json, math, os, subprocess, sys
import numpy as np, trimesh, manifold3d as mf
from shapely.geometry import Point, box as sbox
from shapely.ops import unary_union
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools", "generators"))
ap = argparse.ArgumentParser(); ap.add_argument("--private", default="/workspace/private-3d"); ap.add_argument("--slice", action="store_true")
ap.add_argument("--slicer", default="/workspace/slicer/squashfs-root/AppRun"); a = ap.parse_args()
argv = sys.argv; sys.argv = sys.argv[:1]
from _lib import ngon, subtract, union, at
from _pattern import extrude
sys.argv = argv

def M(m):
    m = m.copy(); m.merge_vertices(); return mf.Manifold(mf.Mesh(vert_properties=np.asarray(m.vertices, np.float32), tri_verts=np.asarray(m.faces, np.uint32)))
def centred(path):
    """Sold part in its design frame: generator pieces are exported with their bounding box at the origin."""
    m = trimesh.load(path); b = m.bounds; m.apply_translation([-(b[0][0] + b[1][0]) / 2, -(b[0][1] + b[1][1]) / 2, -b[0][2]]); return m
def min_gap(part, addon, rest_axis, plane, samples=6000):
    """Smallest clearance between the add-on's side faces and the part. Faces normal to rest_axis are the intended
    resting contacts (flange on the wall, liner on the floor, lip on the shade end) and are skipped."""
    pts, fi = trimesh.sample.sample_surface(addon, samples, seed=1)
    ax = np.asarray(rest_axis, float)
    side = (np.abs(addon.face_normals[fi] @ ax) < 0.9) & (np.abs(pts @ ax - plane) > 0.3)   # and not the edges on the contact plane
    d = trimesh.proximity.ProximityQuery(part).signed_distance(pts[side])   # positive = inside the part
    return float(-d.max())

def window_profile(grow):
    """Arched window outline in the face plane (x across, z up): arch_cutter(22, 62) from z = 22, grown by 'grow'.
    The sold window's head is a 20-sided polygon, so shrunk outlines use its inscribed circle (clearance holds at every facet)."""
    w, h, z0 = 22.0, 62.0, 22.0; r = w / 2
    rh = r * math.cos(math.pi / 20) if grow < 0 else r
    g = unary_union([sbox(-r, z0, r, z0 + h - r), Point(0, z0 + h - r).buffer(rh, 64)])
    return g.buffer(grow, join_style=1) if grow else g
def face_slab(poly, y0, y1):
    """Extrude an (x, z) outline between y0 and y1 (y0 < y1)."""
    m = extrude(poly, y1 - y0, 0)                      # along +z in (x, y) -> remap (x, z_face) -> (x, y)
    m.apply_transform(trimesh.transformations.rotation_matrix(math.pi / 2, [1, 0, 0]))   # local y -> world z, local z -> world -y
    m.apply_translation([0, y1, 0]); return m

rows, report = [], {}
def out_dir(i):
    d = os.path.join(a.private, i, "upgrade"); os.makedirs(d, exist_ok=True); return d

# --- classic fanoos window inserts -------------------------------------------------------------------------------
AP = 38.0; WALL = 2.0
body = centred(os.path.join(a.private, "fanoos-classic/gen/fanoos-classic-body.stl"))
plug = face_slab(window_profile(-0.2), -AP + 0.2, -AP + WALL)        # from 0.2 mm inside the outer face to the inner face
flange = face_slab(window_profile(3.0), -AP + WALL + 0.0, -AP + WALL + 1.2)
ins = union([plug, flange])
ins_fit = at(ins.copy(), rz=30)                                             # window k = 0 sits on the face at 300 degrees
ok_overlap = (M(body) ^ M(ins_fit)).volume()
gap = min_gap(body, ins_fit, [math.cos(math.radians(300)), math.sin(math.radians(300)), 0], AP - WALL)
# install path: the insert (28 x 68 mm) must pass the top opening (hexagon, 72 mm across flats)
flat = ins.copy(); flat.apply_transform(trimesh.transformations.rotation_matrix(-math.pi / 2, [1, 0, 0]))
flat.apply_translation(-flat.bounds[0]); ext = sorted(flat.extents)
fits_opening = ext[1] <= 2 * (AP - WALL) - 1
issues = []
if ok_overlap > 0.5: issues.append(f"overlaps the body by {ok_overlap:.1f} mm3")
if not (0.1 <= gap <= 0.35): issues.append(f"nearest gap {gap:.2f} mm")
if not fits_opening: issues.append("does not pass the top opening")
d = out_dir("fanoos-classic"); flat.export(os.path.join(d, "fanoos-classic-window-insert.stl"))
pl = []
for k in range(6):
    q = flat.copy(); q.apply_translation([(k % 3) * (flat.extents[0] + 5), (k // 3) * (flat.extents[1] + 5), 0]); pl.append(q)
trimesh.util.concatenate(pl).export(os.path.join(d, "fanoos-classic-window-inserts-x6.stl"))
rows.append(("fanoos-classic", "window insert x6", "PLA Translucent Blue (or any translucent)", f"{ext[2]:.0f} × {ext[1]:.0f} × {ext[0]:.1f} mm each",
             f"plug 0.2 mm clearance in the window, flange on the inner wall (nearest gap {gap:.2f} mm); fits through the top opening", issues))
report["fanoos-classic"] = ["fanoos-classic-window-inserts-x6.stl"]

# --- Moroccan fanoos liner ---------------------------------------------------------------------------------------
AP2 = 44.0
body2 = centred(os.path.join(a.private, "fanoos-moroccan/gen/fanoos-moroccan-body.stl"))
top = body2.bounds[1][2]
liner_h = round(top - 10.0 - 3.5, 1)
liner = subtract(ngon(AP2 - 2.0 - 0.4, liner_h, 8, 0, 0, 10.0), [ngon(AP2 - 2.0 - 0.4 - 1.2, liner_h + 2, 8, 0, 0, 9.0)])
ov = (M(body2) ^ M(liner)).volume(); gap2 = min_gap(body2, liner, [0, 0, 1], 10.0)
issues = []
if ov > 0.5: issues.append(f"overlaps the body by {ov:.1f} mm3")
if not (0.3 <= gap2 <= 0.45): issues.append(f"nearest gap {gap2:.2f} mm")
if liner.bounds[1][2] > top - 2.8 - 0.3: issues.append("reaches the lid lip")
d = out_dir("fanoos-moroccan"); l2 = liner.copy(); l2.apply_translation([0, 0, -l2.bounds[0][2]]); l2.export(os.path.join(d, "fanoos-moroccan-liner.stl"))
rows.append(("fanoos-moroccan", "liner sleeve", "PLA Translucent Natural or Amber", f"{l2.extents[0]:.1f} × {l2.extents[1]:.1f} × {l2.extents[2]:.1f} mm",
             f"0.4 mm clearance inside the pierced walls (nearest gap {gap2:.2f} mm); stops {top - liner.bounds[1][2]:.1f} mm below the rim, under the lid lip", issues))
report["fanoos-moroccan"] = ["fanoos-moroccan-liner.stl"]

# --- lamp rim caps -----------------------------------------------------------------------------------------------
for i, apo, rim_out, rim_h in (("arabesque-rosette-lamp", 46.0, 47.5, 5.0), ("req-mosque-shadow", 50.0, 51.5, 4.0)):
    shade = centred(os.path.join(a.private, i, "gen", f"{i}.stl"))
    H = shade.bounds[1][2]
    cap = union([subtract(ngon(rim_out + 2.0, rim_h + 1.2, 8, 0, 0, -1.2), [ngon(rim_out + 0.2, rim_h + 1, 8, 0, 0, 0.0)]),
                 subtract(ngon(rim_out + 2.0, 1.2, 8, 0, 0, -1.2), [ngon(apo - 2.0 + 0.5, 3, 8, 0, 0, -2)])])
    top_cap = cap.copy(); top_cap.apply_transform(trimesh.transformations.rotation_matrix(math.pi, [1, 0, 0])); top_cap.apply_translation([0, 0, H])
    issues = []
    for c, pz in ((cap, 0.0), (top_cap, H)):
        ov = (M(shade) ^ M(c)).volume(); g = min_gap(shade, c, [0, 0, 1], pz)
        if ov > 0.5: issues.append(f"overlaps the shade by {ov:.1f} mm3")
        if not (0.1 <= g <= 0.3): issues.append(f"nearest gap {g:.2f} mm")
    light = apo - 2.0 + 0.5
    d = out_dir(i); c2 = cap.copy(); c2.apply_translation([0, 0, 1.2]); c2.export(os.path.join(d, f"{i}-rim-cap.stl"))
    rows.append((i, "rim cap (print 2)", "PLA Silk Gold" if "rosette" in i else "PLA Matte Black", f"{c2.extents[0]:.1f} × {c2.extents[1]:.1f} × {c2.extents[2]:.1f} mm each",
                 f"band slips over the {rim_h:g} mm rim with 0.2 mm clearance; end lip leaves the {2 * light:.0f} mm opening clear", issues))
    report[i] = [f"{i}-rim-cap.stl"]

# --- validation and slicing --------------------------------------------------------------------------------------
res = {}
for i, files in report.items():
    for f in files:
        p = os.path.join(a.private, i, "upgrade", f)
        r = subprocess.run([sys.executable, os.path.join(ROOT, "tools/local_repair.py"), p, "--id", i + "-upgrade", "--out", os.path.join(a.private, i, "upgrade", "checks"), "--up", "z", "--native"],
                           capture_output=True, text=True, timeout=280)
        v = "PASS" if " native: PASS" in r.stdout else "FAIL"
        sl = ""
        if a.slice:
            g = f"/tmp/upgrade-{f}.gcode"
            s = subprocess.run([a.slicer, "--export-gcode", "--bed-shape", "0x0,180x0,180x180,0x180", "--max-print-height", "180", "--center", "90,90",
                                "--layer-height", "0.2", "--first-layer-height", "0.2", "--nozzle-diameter", "0.4", "--filament-diameter", "1.75", "--skirts", "0", "-o", g, p],
                               capture_output=True, text=True, timeout=280)
            import re
            gc = open(g).read() if s.returncode == 0 and os.path.exists(g) else ""
            t = re.search(r"estimated printing time \(normal mode\) = (.+)", gc)
            xy = [(float(mx), float(my)) for mx, my in re.findall(r"^G1 X(-?[\d.]+) Y(-?[\d.]+) E[\d.]+", gc, re.M)]
            inside = bool(xy) and all(-0.5 <= u <= 180.5 and -0.5 <= w <= 180.5 for u, w in xy)
            sl = (f"sliced on a 180 mm bed, about {t.group(1).strip()}" if inside else "FAIL: toolpath leaves the 180 mm bed") if t else "SLICE FAILED"
        res[f] = (v, sl)
L = ["# Colour add-on parts for sold lanterns and lamps (in preparation, private files)", "",
     "Generated by tools/make_upgrades.py. Each add-on fits the part buyers already have (virtual fit check against the validated sold part), so existing bundles stay correct and nothing needs replacing. They can be offered as a free or paid add-on file. Digital and slicer checks only; not test-printed.", "",
     "| Model | Add-on | Filament | Size | Fit | Mesh check | Slicer |", "|---|---|---|---|---|---|---|"]
for i, name, fil, size, fit, issues in rows:
    f = report[i][0]; v, sl = res.get(f, ("-", ""))
    L.append(f"| {i} | {name} | {fil} | {size} | {fit if not issues else 'FIX: ' + '; '.join(issues)} | {v} | {sl} |")
L += ["", "## Fitting", "- Window inserts: from inside the body, push each plug into its window until the flange meets the wall, then fix it with a dot of clear glue or a strip of clear tape on the flange (the 0.2 mm slip fit does not hold on its own).",
      "- Liner: lower it into the body through the top before the lid goes on; it stands on the floor around the tea-light recess.",
      "- Rim caps: press one cap over each rim, lip on the outside end. If a cap is loose, add a drop of glue; if tight, sand the rim lightly.",
      "", "Files: private-3d/<id>/upgrade/ (not in git). Existing bundles are unchanged."]
open(os.path.join(ROOT, "research/listings/UPGRADES.md"), "w").write("\n".join(L) + "\n")
print("\n".join(L[-len(rows):]))
