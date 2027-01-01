#!/usr/bin/env python3
"""True multicolour editions for models whose generators are single-colour (the 'planned' palettes).

Each validated part (gen/<id>-<part>.stl or gen/<id>.stl) is split into disjoint colour bodies by simple, printable
rules in the part's own frame (z measured from the part's bottom, x/y from its bounding-box centre):
  ("z>", h) / ("z<", h) / ("band", h0, h1): horizontal colour-change planes;
  ("poly", shapely_geom, z0): a vertical prism over a 2D region above z0 (e.g. a raised star or a frame);
  "rest": whatever is left.
Whole parts can also take one colour ("rest" only). Checks per part: every body watertight, bodies pairwise disjoint,
union volume equals the part (so shapes and kit fits are unchanged), and no colour-only sliver narrower than 0.8 mm in
any 0.4 mm layer. Outputs stay private: ~/private-3d/<id>/mc/ (per-part per-colour STLs and a 3MF per part).
Then updates the website preview (named material per colour) and the catalogue's multicolour palette, keeping the
status 'in-preparation'. Writes research/listings/MULTICOLOR-KITS.md.
Usage: python3 tools/make_multicolor_kits.py [--private ~/private-3d] [ids...]
"""
import argparse, json, math, os, subprocess, sys
import numpy as np, trimesh, manifold3d as mf
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools", "generators")); sys.path.insert(0, os.path.join(ROOT, "tools"))
ap = argparse.ArgumentParser(); ap.add_argument("--private", default="/workspace/private-3d"); ap.add_argument("ids", nargs="*")
a = ap.parse_args(); argv = sys.argv; sys.argv = sys.argv[:1]
from _pattern import khatam
from shapely.geometry import box as sbox, Point
import check_color_bodies as ccb
sys.argv = argv

F = {  # filament palette: name -> (hex, filament)
 "gold": ("#d6b25c", "PLA Silk Gold"), "brass": ("#c4964f", "PLA Silk Brass"), "bronze": ("#b07a3c", "PLA Silk Bronze"),
 "blue-glass": ("#2f7fb8", "PLA Translucent Blue"), "red": ("#b8322f", "PLA Matte Red"), "black": ("#1d1d1f", "PLA Matte Black"),
 "ivory": ("#efe6cf", "PLA Matte Ivory"), "natural": ("#efe6cf", "PLA Translucent Natural"), "teal": ("#1f6f8b", "PLA Matte Teal"),
 "walnut": ("#8a5a34", "PLA Wood-fill Walnut"), "light-wood": ("#c49a6c", "PLA Wood-fill Light"), "green": ("#3c6e5a", "PLA Matte Green"),
 "sand": ("#e8dcc0", "PLA Matte Sand"), "ruby-glass": ("#b8322f", "PLA Translucent Red")}
LABEL = {}
def K(r, x=0, y=0): return khatam(r, x, y)
SPEC = {
 "fanoos-classic": {"body": [("gold", ("z<", 13.6)), ("gold", ("z>", 105.4)), ("blue-glass", "rest")],
                    "lid": [("gold", ("z>", 46.0)), ("red", "rest")]},
 "fanoos-moroccan": {"body": [("black", ("z<", 7.8)), ("bronze", "rest")],
                     "lid": [("gold", ("z>", 68.0)), ("black", ("z<", 5.8)), ("bronze", "rest")]},
 "fanoos-mini-set": {"hex": [("gold", ("z<", 4.8)), ("gold", ("z>", 28.8)), ("ruby-glass", "rest")],
                     "octa": [("gold", ("z<", 3.8)), ("gold", ("z>", 29.6)), ("ruby-glass", "rest")],
                     "onion": [("gold", ("z<", 3.8)), ("gold", ("z>", 25.6)), ("ruby-glass", "rest")],
                     "cyl": [("gold", ("z<", 3.8)), ("gold", ("z>", 31.6)), ("ruby-glass", "rest")]},
 "inv-astrolabe": {"mater": [("brass", "rest")], "plate": [("black", ("z>", 2.0)), ("ivory", "rest")],
                   "rete": [("gold", "rest")], "alidade": [("brass", "rest")], "pin": [("brass", "rest")]},
 "inv-ibn-firnas": {"glider": [("walnut", ("z>", 3.0)), ("ivory", "rest")], "stand": [("black", "rest")]},
 "inv-qibla-compass": {"dial": [("black", ("z>", 9.0)), ("ivory", "rest")], "bezel": [("black", ("z>", 3.6)), ("gold", "rest")]},
 "inv-jazari-pump": {"base": [("walnut", "rest")], "wheel": [("brass", "rest")], "pin": [("brass", "rest")], "rod-a": [("brass", "rest")], "rod-b": [("brass", "rest")]},
 "req-quran-stand": {"board-a": [("walnut", "rest")], "board-b": [("light-wood", "rest")]},
 "arabesque-alhambra-panel": {"model": [("teal", ("z>", 4.0)), ("sand", "rest")]},
 "arabesque-rosette-lamp": {"model": [("gold", ("z<", 5.0)), ("gold", ("z>", 125.0)), ("natural", "rest")]},
 "req-mosque-shadow": {"model": [("black", ("z<", 4.0)), ("black", ("z>", 121.0)), ("natural", "rest")]},
 "arabesque-mashrabiya": {"model": [("gold", ("poly", sbox(-80.5, -80.5, 80.5, 80.5).difference(sbox(-72, -72, 72, 72)), -1)), ("walnut", "rest")]},
 "tray-dates": {"model": [("gold", ("poly", K(34).buffer(0.3).difference(K(34).buffer(-2.7)), 2.2)), ("walnut", "rest")]},
 "tray-moroccan": {"model": [("teal", ("z>", 4.6)), ("brass", "rest")]},
 "tray-crescent": {"model": [("ivory", ("apoly", K(10.3, -56, 0), 2.2)), ("gold", "rest")]},
 "req-tasbih": {"model": [("gold", ("poly", K(16.3), 3.0)), ("green", "rest")]},
}

# Per-item names and regions for the gallery (checked against the split bodies' heights and volumes).
LBL = {
 ("fanoos-classic", "gold"): ("Gold frame", "body: base band and top band; lid: finial"),
 ("fanoos-classic", "blue-glass"): ("Blue walls", "body: walls around the open arched windows, between the gold bands"),
 ("fanoos-classic", "red"): ("Red roof", "lid: the roof"),
 ("fanoos-moroccan", "black"): ("Black base rings", "body: bottom ring; lid: bottom rim"),
 ("fanoos-moroccan", "bronze"): ("Bronze pierced walls", "body and lid: pierced walls between the black rings"),
 ("fanoos-moroccan", "gold"): ("Gold finial", "lid: finial"),
 ("fanoos-mini-set", "gold"): ("Gold rims and caps", "all four lanterns: base rim and top cap"),
 ("fanoos-mini-set", "ruby-glass"): ("Ruby glass walls", "all four lanterns: walls between the rims"),
 ("inv-astrolabe", "brass"): ("Brass mater, alidade and pin", "mater, alidade and pin (whole parts)"),
 ("inv-astrolabe", "black"): ("Black engraved lines", "plate: raised projection lines (top 0.6 mm)"),
 ("inv-astrolabe", "ivory"): ("Ivory plate", "plate: the disc under the lines"),
 ("inv-astrolabe", "gold"): ("Gold rete", "rete (whole part)"),
 ("inv-ibn-firnas", "walnut"): ("Walnut ribs", "glider: raised ribs (top 1 mm)"),
 ("inv-ibn-firnas", "ivory"): ("Ivory wing", "glider: wing and body under the ribs"),
 ("inv-ibn-firnas", "black"): ("Black stand", "stand (whole part)"),
 ("inv-qibla-compass", "black"): ("Black markings", "dial: raised markings (top 0.8 mm); bezel: raised top (top 1 mm)"),
 ("inv-qibla-compass", "ivory"): ("Ivory dial", "dial: the disc under the markings"),
 ("inv-qibla-compass", "gold"): ("Gold bezel", "bezel: ring under its raised top"),
 ("inv-jazari-pump", "walnut"): ("Walnut base", "base (whole part)"),
 ("inv-jazari-pump", "brass"): ("Brass mechanism", "wheel, pin and both rods (whole parts)"),
 ("req-quran-stand", "walnut"): ("Walnut board A", "board A (whole part)"),
 ("req-quran-stand", "light-wood"): ("Light wood board B", "board B (whole part)"),
 ("arabesque-alhambra-panel", "teal"): ("Teal raised pattern", "raised pattern above 4 mm"),
 ("arabesque-alhambra-panel", "sand"): ("Sand backing plate", "backing plate up to 4 mm"),
 ("arabesque-rosette-lamp", "gold"): ("Gold base and top rings", "bottom 5 mm and top 5 mm"),
 ("arabesque-rosette-lamp", "natural"): ("Glowing shade", "pierced shade between the rings"),
 ("req-mosque-shadow", "black"): ("Black base and top rings", "bottom 4 mm and top 4 mm"),
 ("req-mosque-shadow", "natural"): ("Glowing shade", "shade with the mosque silhouette between the rings"),
 ("arabesque-mashrabiya", "gold"): ("Gold frame", "outer frame (8.5 mm wide, full height)"),
 ("arabesque-mashrabiya", "walnut"): ("Walnut lattice", "lattice inside the frame"),
 ("tray-dates", "gold"): ("Gold star outline", "8-point star outline (3 mm band above the floor)"),
 ("tray-dates", "walnut"): ("Walnut tray", "floor, walls and the rest"),
 ("tray-moroccan", "teal"): ("Teal upper tray", "everything above 4.6 mm"),
 ("tray-moroccan", "brass"): ("Brass base", "floor and base up to 4.6 mm"),
 ("tray-crescent", "ivory"): ("Ivory star", "raised 8-point star on the floor"),
 ("tray-crescent", "gold"): ("Gold tray", "floor, walls and rim"),
 ("req-tasbih", "gold"): ("Gold star", "raised star in the centre (above 3 mm)"),
 ("req-tasbih", "green"): ("Green dish", "dish and rim"),
}
def how(rule):
    if rule == "rest": return {"kind": "rest"}
    if rule[0] == "z<": return {"kind": "below", "z_mm": rule[1]}
    if rule[0] == "z>": return {"kind": "above", "z_mm": rule[1]}
    return {"kind": "inlay"}          # vertical prism: needs a multi-material printer (AMS/MMU/toolchanger)

def man(m):
    m = m.copy(); m.merge_vertices(); return mf.Manifold(mf.Mesh(vert_properties=np.asarray(m.vertices, np.float32), tri_verts=np.asarray(m.faces, np.uint32)))
def tm(x):
    o = x.to_mesh(); return trimesh.Trimesh(o.vert_properties[:, :3], o.tri_verts, process=True)
def cutter(rule, b):
    lo, hi = b[0] - 5, b[1] + 5; cx, cy = (b[0][0] + b[1][0]) / 2, (b[0][1] + b[1][1]) / 2; z0 = b[0][2]
    if rule[0] == "z>": return mf.Manifold.cube([hi[0] - lo[0], hi[1] - lo[1], hi[2] - z0 - rule[1]]).translate([lo[0], lo[1], z0 + rule[1]])
    if rule[0] == "z<": return mf.Manifold.cube([hi[0] - lo[0], hi[1] - lo[1], rule[1] + 5]).translate([lo[0], lo[1], z0 - 5])
    if rule[0] in ("poly", "apoly"):   # poly: centred on the part's bbox; apoly: generator coordinates
        from _pattern import extrude
        from shapely import affinity
        g = affinity.translate(rule[1], cx, cy) if rule[0] == "poly" else rule[1]
        return man(extrude(g, hi[2] - z0 - rule[2] + 5, z0 + rule[2]))
    raise ValueError(rule)

rows, report = [], {}
PLAN_P = os.path.join(ROOT, "research/listings/multicolor-kits.json")
plan = json.load(open(PLAN_P)) if os.path.exists(PLAN_P) else {}
models = json.load(open(os.path.join(ROOT, "site/data/models.json")))
for i, spec in SPEC.items():
    if a.ids and i not in a.ids: continue
    gen = os.path.join(a.private, i, "gen"); out = os.path.join(a.private, i, "mc"); os.makedirs(out, exist_ok=True)
    issues, colours_used, per_colour = [], [], {}
    for part, rules in spec.items():
        src = os.path.join(gen, f"{i}-{part}.stl") if part != "model" else os.path.join(gen, f"{i}.stl")
        P = trimesh.load(src); PM = man(P); left = PM; bodies = {}
        for col, rule in rules:
            piece = left if rule == "rest" else (left ^ cutter(rule, P.bounds))
            left = left - piece if rule != "rest" else mf.Manifold()
            if piece.volume() > 1e-6:
                bodies[col] = (bodies[col] + piece) if col in bodies else piece
            else:
                issues.append(f"{part}/{col} rule {rule if rule == 'rest' else rule[0]} selects nothing")
        sc = trimesh.Scene()
        for col, bm in bodies.items():
            mesh = tm(bm)
            name = f"{i}-{part}-colour-{col}.stl" if part != "model" else f"{i}-colour-{col}.stl"
            mesh.export(os.path.join(out, name))
            if not mesh.is_watertight: issues.append(f"{part}/{col} not watertight")
            nv = ccb.layer_thin(mesh, P)
            if nv > 20 and nv > 0.01 * mesh.volume: issues.append(f"{part}/{col} narrow {nv:.0f} mm3")
            mesh.visual = trimesh.visual.ColorVisuals(mesh, face_colors=[int(F[col][0][k:k + 2], 16) for k in (1, 3, 5)] + [255])
            sc.add_geometry(mesh, node_name=col, geom_name=col)
            per_colour.setdefault(col, []).append(mesh)
            if col not in colours_used: colours_used.append(col)
        sc.export(os.path.join(out, f"{i}-{part}-colour.3mf" if part != "model" else f"{i}-colour.3mf"))
        import itertools
        for (c1, m1), (c2, m2) in itertools.combinations(bodies.items(), 2):
            if (m1 ^ m2).volume() > 0.05: issues.append(f"{part}: {c1}/{c2} overlap")
        tot = sum(b.volume() for b in bodies.values())
        if abs(tot - PM.volume()) > 0.002 * PM.volume(): issues.append(f"{part}: bodies {tot:.0f} vs part {PM.volume():.0f} mm3")
    # preview source: one STL per colour in the generator's layout
    pv = os.path.join(a.private, i, "mcpreview"); os.makedirs(pv, exist_ok=True)
    cols = {}
    for n, col in enumerate(colours_used):
        trimesh.util.concatenate(per_colour[col]).export(os.path.join(pv, f"{i}-{col}.stl"))
        cols[col] = [int(F[col][0][k:k + 2], 16) for k in (1, 3, 5)] + [255]
    json.dump({"colors": cols}, open(os.path.join(pv, "generator-report.json"), "w"))
    if not issues:
        r = subprocess.run([sys.executable, os.path.join(ROOT, "tools/make_preview.py"), i, pv], capture_output=True, text=True)
        if r.returncode: issues.append("preview failed: " + r.stderr[-200:])
    ok = not issues
    if ok:
        for m in models:
            if m["id"] == i:
                m["multicolor"].update(geometry="real", status="in-preparation",
                    parts=[{"name": LBL[(i, c)][0], "material": f"part{n}", "color": F[c][0], "filament": F[c][1],
                            "regions": LBL[(i, c)][1]} for n, c in enumerate(colours_used)])
        plan[i] = {p: [dict(colour=c, filament=F[c][1], **how(rl)) for c, rl in rules] for p, rules in spec.items()}
    rows.append(f"| {i} | {len(spec)} | {', '.join(F[c][1] for c in colours_used)} | {'PASS' if ok else 'FIX: ' + '; '.join(issues)} |")
    print(rows[-1], flush=True)
json.dump(models, open(os.path.join(ROOT, "site/data/models.json"), "w"), ensure_ascii=False, indent=1)
open(os.path.join(ROOT, "site/data/models.json"), "a").write("\n")
json.dump(plan, open(PLAN_P, "w"), indent=1, sort_keys=True); open(PLAN_P, "a").write("\n")
if not a.ids:
    open(os.path.join(ROOT, "research/listings/MULTICOLOR-KITS.md"), "w").write("\n".join([
        "# Multicolour editions for the former 'planned palette' models", "",
        "tools/make_multicolor_kits.py splits each validated part into disjoint colour bodies (horizontal colour-change planes or vertical prisms over a 2D region). Checks per part: every body watertight, no overlap, bodies exactly rebuild the part (so shapes and kit fits are unchanged), and no colour-only sliver narrower than 0.8 mm per 0.4 mm layer. Files stay private (private-3d/<id>/mc/). Status stays 'in preparation' until the owner publishes.", "",
        "| Model | Parts | Filaments | Result |", "|---|---|---|---|"] + rows) + "\n")
