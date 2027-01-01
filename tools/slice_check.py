#!/usr/bin/env python3
"""Slice every active model's print files with PrusaSlicer (CLI) to test the gallery's print guidance.

For each catalogue model that is not on hold and has a private package:
- slices each plate of the main edition on a 180 x 180 x 180 mm bed (Bambu A1 mini class) and each large file on a
  220 x 220 x 250 mm bed (Ender-3 V3 SE class), 0.4 mm nozzle, 0.2 mm first layer; records pass/fail, layers, time;
- finds horizontal colour splits (single-part colour bodies that meet at one height, or the multicolour kit plans),
  scales them to each sold size, and checks that the split falls exactly on a layer top in the sliced G-code. If not,
  it searches layer heights that do (with a 0.2 mm first layer) and reports the layer to add the filament change at.
Writes research/listings/SLICE-CHECK.md and research/listings/slice-check.json (public metadata only).
G-code stays in /tmp. Usage: python3 tools/slice_check.py [--slicer PATH] [ids...]
"""
import argparse, glob, json, os, re, subprocess
import trimesh
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ap = argparse.ArgumentParser(); ap.add_argument("--slicer", default="/workspace/slicer/squashfs-root/AppRun")
ap.add_argument("--private", default="/workspace/private-3d"); ap.add_argument("ids", nargs="*"); a = ap.parse_args()
models = json.load(open(os.path.join(ROOT, "site/data/models.json")))
KITS = json.load(open(os.path.join(ROOT, "research/listings/multicolor-kits.json")))
BEDS = {"main": (180, 180, 180, "180 × 180 × 180 mm (A1 mini class)"), "large": (220, 220, 250, "220 × 220 × 250 mm (Ender-3 V3 SE class)")}
VERSION = subprocess.run([a.slicer, "--help"], capture_output=True, text=True).stdout.splitlines()[0].split(" based")[0]

def slice_file(path, bed, layer=0.2, tag="", first=0.2):
    x, y, z, _ = bed; out = f"/tmp/slice-{os.path.basename(path)}{tag}.gcode"
    if os.path.exists(out): os.remove(out)
    r = subprocess.run([a.slicer, "--export-gcode", "--bed-shape", f"0x0,{x}x0,{x}x{y},0x{y}", "--max-print-height", str(z),
                        "--center", f"{x / 2},{y / 2}", "--layer-height", str(layer), "--first-layer-height", str(first),
                        "--nozzle-diameter", "0.4", "--filament-diameter", "1.75", "--skirts", "0", "-o", out, path],
                       capture_output=True, text=True, timeout=280)
    if r.returncode or not os.path.exists(out):
        return {"ok": False, "error": (r.stderr + r.stdout).strip().splitlines()[-1][:160] if (r.stderr + r.stdout).strip() else f"exit {r.returncode}"}
    g = open(out).read()
    zs = [float(v) for v in re.findall(r"^;Z:([\d.]+)", g, re.M)]
    # the CLI slices objects that overhang the bed without complaint: check the extruding moves ourselves
    xy = [(float(mx), float(my)) for mx, my in re.findall(r"^G1 X(-?[\d.]+) Y(-?[\d.]+) E[\d.]+", g, re.M)]
    if not xy or min(p[0] for p in xy) < -0.5 or max(p[0] for p in xy) > x + 0.5 or min(p[1] for p in xy) < -0.5 or max(p[1] for p in xy) > y + 0.5 or (zs and max(zs) > z + 0.01):
        return {"ok": False, "error": "toolpath leaves the bed or build height"}
    t = re.search(r"estimated printing time \(normal mode\) = (.+)", g)
    return {"ok": True, "layers": len(zs), "zs": zs, "time": t.group(1).strip() if t else "?", "max_z": max(zs) if zs else 0}

def pause_plan(split, zs, lh):
    """Split falls on a layer top? Return (ok, first layer number in the new colour, its top Z)."""
    tops = [round(v, 3) for v in zs]
    ok = any(abs(t - split) < 0.011 for t in tops)
    nxt = next((n for n, t in enumerate(tops, 1) if t > split + 0.011), None)
    return ok, nxt, (tops[nxt - 1] if nxt else None)

def good_layers(split):
    """(first layer, layer height) pairs whose layer tops include the split, most common settings first."""
    out = []
    for lh in (0.2, 0.16, 0.15, 0.12, 0.24, 0.25, 0.28, 0.1):
        for fl in (0.2, 0.25, 0.3):
            k = (split - fl) / lh
            if split >= fl and abs(k - round(k)) < 0.02: out.append((fl, lh))
    return out

def horizontal_split(i, scale):
    """Height where a two-colour single-part model changes colour, if its colour bodies meet at one plane."""
    gen = os.path.join(a.private, i, "gen"); rep = json.load(open(os.path.join(gen, "generator-report.json")))
    if i in KITS and "model" in KITS[i]:
        zs = [c["z_mm"] for c in KITS[i]["model"] if "z_mm" in c]
        if any(c["kind"] == "inlay" for c in KITS[i]["model"]): return None
        return [round(z * scale, 3) for z in sorted(zs)] or None
    if i in KITS: return None          # kits follow their per-part colour plan (kit_colour_changes)
    cols = list(rep.get("colors", {}))
    if len(cols) < 2 or not all(os.path.exists(os.path.join(gen, f"{i}-{c}.stl")) for c in cols): return None
    bs = sorted((trimesh.load(os.path.join(gen, f"{i}-{c}.stl")).bounds[:, 2] for c in cols), key=lambda z: (z[0], z[1]))
    z0 = bs[0][0]; splits = []
    for lo, hi in zip(bs, bs[1:]):
        # stacked colours: the upper body starts at the lower body's top, or is seated up to 1 mm into it (hidden)
        if not (lo[1] - 1.0 <= hi[0] <= lo[1] + 0.01) or hi[1] <= lo[1]: return None
        splits.append(round((lo[1] - z0) * scale, 3))
    return splits


results = {}
for m in models:
    i = m["id"]
    if (a.ids and i not in a.ids) or m["multicolor"]["status"] == "on-hold": continue
    pkg = os.path.join(a.private, i, "package"); md = os.path.join(ROOT, "research/listings/marketplace", i + ".md")
    if not os.path.isdir(pkg) or not os.path.exists(md):
        results[i] = {"skipped": "no private package built by tools/make_descriptions.py (owner-built files)"}; continue
    text = open(md).read()
    plates = re.findall(r"^\| Plate \d+ \| (\S+) \|", text, re.M)
    jobs = []
    if plates: jobs = [("main", p) for p in plates]
    else:
        for size, kind in (("main-170", "main"), ("native", "main"), ("large-210", "large"), ("large-x1.4", "large")):
            f = f"{i}-{size}.stl"
            if os.path.exists(os.path.join(pkg, f)): jobs.append((kind, f))
    rep = json.load(open(os.path.join(a.private, i, "gen", "generator-report.json")))
    entry = {"files": []}
    for kind, f in jobs:
        s = slice_file(os.path.join(pkg, f), BEDS[kind]); row = {"file": f, "bed": BEDS[kind][3], **{k: v for k, v in s.items() if k != "zs"}}
        if s["ok"]:
            scale = 1.0
            vr = [json.load(open(p)) for p in glob.glob(os.path.join(a.private, i, "v*", "report.json"))]
            size = f[len(i) + 1:-4]
            for r in sorted(vr, key=lambda r: r["version"]):
                if os.path.basename(r.get("input", "")) == f"{i}.stl" and size in r["results"]: scale = r["results"][size]["scale"]
            sp = horizontal_split(i, scale)
            if sp:
                row["colour_changes"] = []
                for z in sp:
                    ok, n, top = pause_plan(z, s["zs"], 0.2)
                    c = {"split_mm": z, "on_layer_top_at_0.2": ok, "first_new_colour_layer": n, "layer_top_mm": top}
                    row["colour_changes"].append(c)
                cc = row["colour_changes"]; row["setting"] = {"first_layer_mm": 0.2, "layer_mm": 0.2, "all_aligned": all(c["on_layer_top_at_0.2"] for c in cc),
                                                              "change_layers": [(c["first_new_colour_layer"], c["layer_top_mm"]) for c in cc]}
                if not row["setting"]["all_aligned"]:
                    common = [x for x in good_layers(cc[0]["split_mm"]) if all(x in good_layers(c["split_mm"]) for c in cc)]
                    if common:
                        fl, lh = common[0]; s2 = slice_file(os.path.join(pkg, f), BEDS[kind], layer=lh, first=fl, tag="-alt")
                        pl = [pause_plan(c["split_mm"], s2["zs"], lh) for c in cc]
                        if all(ok for ok, _, _ in pl):
                            row["setting"] = {"first_layer_mm": fl, "layer_mm": lh, "all_aligned": True, "change_layers": [(n, t) for _, n, t in pl], "time": s2.get("time")}
        entry["files"].append(row)
    if plates and i in KITS:   # per-part horizontal splits at native size (kit parts)
        entry["kit_colour_changes"] = {}
        for part, rules in KITS[i].items():
            zs_ = [r["z_mm"] for r in rules if "z_mm" in r]
            if not zs_ or any(r["kind"] == "inlay" for r in rules): continue
            f = f"{i}-{part}-native.stl"
            s = slice_file(os.path.join(pkg, f), BEDS["main"], tag="-part")
            entry["kit_colour_changes"][part] = [dict(zip(("split_mm", "on_layer_top_at_0.2", "first_new_colour_layer", "layer_top_mm"), (z, *pause_plan(z, s["zs"], 0.2)))) for z in sorted(zs_)]
    results[i] = entry
    print(i, "ok" if all(r["ok"] for r in entry["files"]) else "FAIL", flush=True)

prev = os.path.join(ROOT, "research/listings/slice-check.json")
allr = json.load(open(prev)) if os.path.exists(prev) and a.ids else {}
allr.update(results); allr = dict(sorted(allr.items()))
json.dump(allr, open(prev, "w"), indent=1, ensure_ascii=False); open(prev, "a").write("\n")
def fmt(r):
    st = r["setting"]; lay = ", ".join(f"layer {n} (Z {t:g})" for n, t in st["change_layers"])
    splits = ", ".join(f"{c['split_mm']:g}" for c in r["colour_changes"])
    if st["all_aligned"]: return f"splits {splits} mm: aligned with {st['first_layer_mm']:g} mm first layer + {st['layer_mm']:g} mm layers; change at {lay}"
    return f"splits {splits} mm: no common aligned setting; at 0.2 mm change at {lay} (one layer mixes colours)"
def fmtk(c):
    return f"split {c['split_mm']:g} mm: " + (f"aligned at 0.2 mm, change at layer {c['first_new_colour_layer']}" if c["on_layer_top_at_0.2"] else f"NOT aligned, change at layer {c['first_new_colour_layer']}")
L = ["# Slice check (PrusaSlicer CLI)", "", f"Generated by tools/slice_check.py with {VERSION}. Each file is sliced on its target bed (0.4 mm nozzle, 0.2 mm layers, 0.2 mm first layer). Colour-change rows test whether the colour split lands exactly on a layer top, and give the layer to add the filament change at. This is a slicer test, not a physical print.", "",
     "| Model | File | Bed | Result | Layers | Est. time | Colour change |", "|---|---|---|---|---|---|---|"]
for i, e in allr.items():
    if "skipped" in e: L.append(f"| {i} | - | - | skipped: {e['skipped']} | | | |"); continue
    for r in e["files"]:
        cc = fmt(r) if r.get("colour_changes") else ""
        L.append(f"| {i} | {r['file']} | {r['bed']} | {'PASS' if r['ok'] else 'FAIL: ' + r.get('error', '')} | {r.get('layers', '')} | {r.get('time', '')} | {cc} |")
    for part, cs in e.get("kit_colour_changes", {}).items():
        cc = "; ".join(fmtk(c) for c in cs)
        L.append(f"| {i} | {part} (colour files) | | | | | {cc} |")
open(os.path.join(ROOT, "research/listings/SLICE-CHECK.md"), "w").write("\n".join(L) + "\n")
