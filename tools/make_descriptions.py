#!/usr/bin/env python3
"""Build private sale packages and public marketplace descriptions from validated outputs.

For every catalogue model that has a generator:
- collects the latest PASS local_repair result for each generator output (stale results are refused),
- assembles ~/private-3d/<id>/package/ (outside git): validated STL/3MF per size and, for multi-colour models,
  per-colour STLs and a colour 3MF scaled with the same factor,
- writes research/listings/marketplace/<id>.md (public text only: checks, dimensions, file list, settings).
Usage: python3 tools/make_descriptions.py [--private ~/private-3d] [ids...]
"""
import argparse, glob, json, os, re, shutil, sys
import trimesh

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ap = argparse.ArgumentParser(); ap.add_argument("--private", default="/workspace/private-3d"); ap.add_argument("ids", nargs="*")
a = ap.parse_args()
PRIV = os.path.abspath(a.private)
assert not PRIV.startswith(ROOT), "packages must stay outside the git repo"
models = json.load(open(os.path.join(ROOT, "site/data/models.json")))
OUTD = os.path.join(ROOT, "research/listings/marketplace"); os.makedirs(OUTD, exist_ok=True)
SIZE_LABEL = {"main-170": "main (170 mm class)", "large-210": "large (210 mm class)", "native": "native size", "large-x1.4": "large (x1.4)"}

def section(md, title):
    m = re.search(r"^## " + re.escape(title) + r".*?\n(.*?)(?=^## |\Z)", md, re.S | re.M)
    return m.group(1).strip() if m else ""

def mm(e): return " × ".join(f"{v:.1f}".rstrip("0").rstrip(".") for v in e) + " mm"

def latest_results(i):
    gen = os.path.join(PRIV, i, "gen"); best = {}
    for rp in glob.glob(os.path.join(PRIV, i, "v*", "report.json")):
        r = json.load(open(rp)); src = r.get("input", "")
        if os.path.dirname(os.path.abspath(src)) != os.path.abspath(gen) or not os.path.exists(src):
            continue
        if os.path.getmtime(src) > os.path.getmtime(rp) + 1:
            continue                                   # validated file was regenerated afterwards: stale
        k = os.path.basename(src)
        if k not in best or r["version"] > best[k][0]["version"]:
            best[k] = (r, os.path.dirname(rp))
    return best

KITS_P = os.path.join(ROOT, "research/listings/multicolor-kits.json")
KITS = json.load(open(KITS_P)) if os.path.exists(KITS_P) else {}

def colour_steps(rules, scale=1.0):
    """Describe one part's colour plan; single-nozzle printers can follow it when every split is horizontal."""
    rules = [dict(r, z_mm=round(r["z_mm"] * scale, 2)) if "z_mm" in r else r for r in rules]
    below = sorted((r for r in rules if r["kind"] == "below"), key=lambda r: r["z_mm"])
    above = sorted((r for r in rules if r["kind"] == "above"), key=lambda r: r["z_mm"])
    rest = [r for r in rules if r["kind"] == "rest"]
    if any(r["kind"] == "inlay" for r in rules):
        return "multi-material printer (AMS/MMU) needed: " + ", ".join(f"{r['filament']} ({'inlay' if r['kind'] == 'inlay' else 'rest'})" for r in rules)
    if len(rules) == 1:
        return f"{rules[0]['filament']} only"
    seq = [(0.0, r["filament"]) for r in below[:1]] + [(below[0]["z_mm"] if below else 0.0, rest[0]["filament"])] + [(r["z_mm"], r["filament"]) for r in above]
    return "start " + seq[0][1] + "".join(f"; change to {fil} at Z = {z:g} mm" for z, fil in seq[1:]) + " (or AMS/MMU)"

summary = []
for m in models:
    i = m["id"]
    if a.ids and i not in a.ids: continue
    gpy = os.path.join(ROOT, "tools/generators", i.replace("-", "_") + ".py")
    note_p = os.path.join(ROOT, "research/listings", i + ".md")
    if not os.path.exists(gpy) or not m.get("preview"):
        continue
    gen = os.path.join(PRIV, i, "gen")
    if not os.path.exists(os.path.join(gen, "generator-report.json")):
        summary.append((i, "SKIPPED", "no generator output in the private folder (e.g. an owner-built package)")); continue
    rep = json.load(open(os.path.join(gen, "generator-report.json")))
    res = latest_results(i)
    pieces = rep.get("pieces") if isinstance(rep.get("pieces"), dict) else None
    inputs = [f"{i}-{p}.stl" for p in pieces] if pieces else [f"{i}.stl"]
    extra = rep.get("extra_plates", [])          # further plates of a single-file set (e.g. bunting plate 2)
    inputs += [f"{i}-{p}.stl" for p in extra]
    missing = [f for f in inputs if f not in res]
    failing = [f for f in inputs if f in res and res[f][0]["verdict"] != "PASS"]
    if missing or failing:
        summary.append((i, "BLOCKED", f"missing={missing} failing={failing}")); continue
    pkg = os.path.join(PRIV, i, "package")
    shutil.rmtree(pkg, ignore_errors=True); os.makedirs(pkg)
    files, dims, checks = [], [], []
    colours = rep.get("colors", {})
    multicolour = (not pieces) and len(colours) > 1
    for f in inputs:
        r, vdir = res[f]
        piece = f[len(i) + 1:-4] if (pieces or f != f"{i}.stl") else ""
        stem = f"{i}-{piece}" if piece else i
        for size, rr in r["results"].items():
            stl = os.path.join(vdir, f"{i}-{size}.stl")
            name = f"{i}-{piece + '-' if piece else ''}{size}.stl"
            shutil.copy(stl, os.path.join(pkg, name)); files.append(name)
            e = trimesh.load(stl).extents
            wt = rr["wall_thickness"]
            dims.append((piece or "model", SIZE_LABEL.get(size, size), mm(e)))
            checks.append((piece or "model", SIZE_LABEL.get(size, size), wt.get("pct_below_min", 0), wt.get("p01_mm"), r["repaired_topology"]["watertight"], r["repaired_topology"]["components"]))
            if multicolour:
                s = rr["scale"]; sc = trimesh.Scene(); base = trimesh.load(os.path.join(gen, f"{stem}.stl"))
                off = None
                for cname, rgba in colours.items():
                    cm = trimesh.load(os.path.join(gen, f"{stem}-{cname}.stl")); cm.apply_scale(s)
                    if off is None:
                        b = base.copy(); b.apply_scale(s); off = -b.bounds[0] * [1, 1, 1]; off[:2] -= b.extents[:2] / 2 * 0
                    cm.apply_translation(off)
                    cn = f"{stem}-{size}-colour-{cname}.stl"; cm.export(os.path.join(pkg, cn)); files.append(cn)
                    cm.visual = trimesh.visual.ColorVisuals(cm, face_colors=rgba); sc.add_geometry(cm, node_name=cname, geom_name=cname)
                c3 = f"{stem}-{size}-colour.3mf"; sc.export(os.path.join(pkg, c3)); files.append(c3)
    plan_rows = []   # (plate label, file, [piece names])
    if extra:
        labels = rep.get("plate_labels", {})
        for n, p in enumerate([""] + extra, 1):
            fn = next(x for x in files if x.startswith(f"{i}-{p + '-' if p else ''}") and not re.search(r"colour|plated", x[len(i):]) or (p and x.startswith(f"{i}-{p}-") and "colour" not in x))
            plan_rows.append((f"Plate {n}", fn, [labels.get(p or "plate1", f"plate {n}")]))
    piece_files = [(f[len(i) + 1:].rsplit("-", 1)[0], f) for f in files] if pieces else []
    if pieces and rep.get("plate_fits_170"):
        shutil.copy(os.path.join(gen, f"{i}.stl"), os.path.join(pkg, f"{i}-all-parts-plate.stl")); files.append(f"{i}-all-parts-plate.stl")
        plan_rows.append(("Plate 1", f"{i}-all-parts-plate.stl", list(pieces)))
    elif pieces:   # shelf-pack the validated parts onto as few 170 mm plates as possible (6 mm gaps)
        parts = sorted(((pn, trimesh.load(os.path.join(pkg, f))) for pn, f in piece_files), key=lambda p: -p[1].extents[1])
        plates, cur, x, y, row = [], [], 0.0, 0.0, 0.0
        for pn, p in parts:
            w, d = p.extents[0], p.extents[1]
            if x + w > 170: x, y, row = 0.0, y + row + 6, 0.0
            if y + d > 170: plates.append(cur); cur, x, y, row = [], 0.0, 0.0, 0.0
            q = p.copy(); q.apply_translation([x - q.bounds[0][0], y - q.bounds[0][1], -q.bounds[0][2]]); cur.append((pn, q))
            x += w + 6; row = max(row, d)
        plates.append(cur)
        n_multi = 0
        for n, pl in enumerate([pl for pl in plates if pl], 1):
            if len(pl) > 1:
                n_multi += 1; name = f"{i}-printplate-{n_multi}.stl"
                trimesh.util.concatenate([q for _, q in pl]).export(os.path.join(pkg, name)); files.append(name)
            else:
                name = dict(piece_files)[pl[0][0]]
            plan_rows.append((f"Plate {n}", name, [pn for pn, _ in pl]))
    kit = KITS.get(i); kit_scales = {}
    if kit and os.path.isdir(os.path.join(PRIV, i, "mc")):
        os.makedirs(os.path.join(pkg, "multicolour"))
        mcd = os.path.join(PRIV, i, "mc")
        if pieces:     # kit parts are sold at native size: the colour files match them as they are
            for f in sorted(os.listdir(mcd)):
                shutil.copy(os.path.join(mcd, f), os.path.join(pkg, "multicolour", f)); files.append("multicolour/" + f)
        else:          # single-part models: the original-size colour files, plus copies scaled like the main/large files
            for f in sorted(os.listdir(mcd)):
                shutil.copy(os.path.join(mcd, f), os.path.join(pkg, "multicolour", f)); files.append("multicolour/" + f)
            kit_scales["original size (multicolour edition)"] = 1.0
            r, _ = res[f"{i}.stl"]; base = trimesh.load(os.path.join(gen, f"{i}.stl"))
            for size, rr in r["results"].items():
                s = rr["scale"]; b = base.copy(); b.apply_scale(s); off = -b.bounds[0]; sc = trimesh.Scene()
                for cname in dict.fromkeys(c["colour"] for c in kit["model"]):
                    cm = trimesh.load(os.path.join(mcd, f"{i}-colour-{cname}.stl")); cm.apply_scale(s); cm.apply_translation(off)
                    cn = f"{i}-{size}-colour-{cname}.stl"; cm.export(os.path.join(pkg, "multicolour", cn)); files.append("multicolour/" + cn)
                    fil = next(c["filament"] for c in kit["model"] if c["colour"] == cname)
                    hx = next(q["color"] for q in m["multicolor"]["parts"] if q["filament"] == fil)
                    cm.visual = trimesh.visual.ColorVisuals(cm, face_colors=[int(hx[k:k + 2], 16) for k in (1, 3, 5)] + [255]); sc.add_geometry(cm, node_name=cname, geom_name=cname)
                c3 = f"{i}-{size}-colour.3mf"; sc.export(os.path.join(pkg, "multicolour", c3)); files.append("multicolour/" + c3)
                kit_scales[size] = s
    note = open(note_p).read() if os.path.exists(note_p) else ""
    desc = section(note, "Description")
    prn = section(note, "Print settings")
    if pieces and any(p in pieces for p in ("pin",)):
        prn += " Print the small pin upright with a 5 mm brim (small bed contact)."
    if m["category"] != "Mosques":
        prn = prn.replace(" Use a brim for tall minarets.", "")
    worst = max(c[2] for c in checks)
    lines = [f"# {m['name']}: marketplace description (draft, not published)", "",
             f"**Title:** {m['name']} – 3D printable {'kit' if pieces else 'model'} | islam.museum", "",
             "## Description", desc, "",
             f"**Fits:** {m.get('fit', '')}", "",
             "## What is in the download"]
    lines += [f"- {f}" for f in sorted(files)]
    if multicolour:
        lines.append(f"- Colours: {', '.join(colours)} (per-colour STLs share one origin; load them together as one multi-part object, or open the colour 3MF).")
    asm = section(note, "Assembly")
    if asm: lines += ["", "## Assembly", asm]
    if plan_rows:
        lines += ["", "## Print plan", (f"{len(plan_rows)} plates" if len(plan_rows) > 1 else "One plate") + " on a 170 mm bed (fits any 180 × 180 mm printer). Print each plate once; the parts are already laid flat in their print orientation.",
                  "| Plate | File | Parts |", "|---|---|---|"]
        lines += [f"| {lbl} | {fn} | {', '.join(ps)} |" for lbl, fn, ps in plan_rows]
    if kit:
        lines += ["", "## Multicolour edition (in preparation)",
                  "Per-part colour files are in the multicolour/ folder: one STL per colour with a shared origin, plus a colour 3MF per part. They rebuild each part exactly, so fits do not change. Load a part's colour STLs together as one multi-part object (or open its 3MF) and assign the filaments below. Where only horizontal colour changes are used, a single-nozzle printer can follow the listed Z heights with a filament-change pause (check the layer in the slicer preview first).",
                  "| File | Colours |", "|---|---|"]
        if kit_scales:
            lines += [f"| {SIZE_LABEL.get(sz, sz)} | {colour_steps(kit['model'], k)} |" for sz, k in kit_scales.items()]
        else:
            lines += [f"| {p} | {colour_steps(r)} |" for p, r in kit.items()]
        lines += ["", "The multicolour edition has passed digital checks only; it has not yet been opened in a slicer by a person or test-printed."]
    lines += ["", "## Dimensions (validated files)", "| Part | Size | Extents |", "|---|---|---|"]
    lines += [f"| {p} | {s} | {d} |" for p, s, d in dims]
    lines += ["", "## Digital checks (automated, tools/local_repair.py)",
              "Each file is checked for a closed (watertight) manifold mesh with consistent winding, the body count and the bed fit, and by ray-cast wall thickness against a 0.8 mm minimum (fail if over 1 % of the surface or 25 mm² is thinner).",
              "| Part | Size | Watertight | Bodies | Surface under 0.8 mm | 1st-percentile wall |", "|---|---|---|---|---|---|"]
    lines += [f"| {p} | {s} | {'yes' if w else 'NO'} | {b} | {t} % | {q} mm |" for p, s, t, q, w, b in checks]
    lines += ["", "These are digital checks only. **No physical test print has been made yet**; print settings are recommendations.", "",
              "## Print settings", prn, "",
              "## Price", "$3.99 on Cults3D, Thangs and MyMiniFactory; $5.00 on Printables (store minimum). MakerWorld and Thingiverse do not sell individual paid models. Creality Cloud: confirm fees at sign-in. See research/pricing.md.", "",
              "## Licence and credits", "Personal use; selling prints or files is not permitted without permission. Designed by islam.museum (parametric generator). " + ("Arabic lettering uses the Amiri font (SIL Open Font License 1.1)." if "Amiri" in note else ""), ""]
    open(os.path.join(OUTD, i + ".md"), "w").write("\n".join(lines))
    summary.append((i, "OK", f"{len(files)} files, worst thin {worst} %"))
for s in summary: print(*s)
idx = ["# Marketplace descriptions (drafts)", "", "Generated by tools/make_descriptions.py from validated files. Packages stay private in ~/private-3d/<id>/package/.", "", "| Model | Status | Files |", "|---|---|---|"]
idx += [f"| [{i}]({i}.md) | {st} | {info} |" if st == "OK" else f"| {i} | {st} | {info} |" for i, st, info in summary]
if not a.ids:
    open(os.path.join(OUTD, "README.md"), "w").write("\n".join(idx) + "\n")
