#!/usr/bin/env python3
"""Write the gallery's short "How to print" steps (models.json print_guide) from slicer-tested data.

Sources: research/listings/slice-check.json (tools/slice_check.py) and the Print plan tables in
research/listings/marketplace/<id>.md (tools/make_descriptions.py). Only steps that were checked in the slicer are
written; models without a tested package get no print_guide. Prices, listings and other fields are left untouched.
Usage: python3 tools/make_print_guide.py
"""
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MP = os.path.join(ROOT, "site/data/models.json")
models = json.load(open(MP)); sc = json.load(open(os.path.join(ROOT, "research/listings/slice-check.json")))
SLICER = re.search(r"with (PrusaSlicer-[\d.]+)", open(os.path.join(ROOT, "research/listings/SLICE-CHECK.md")).read()).group(1).replace("-", " ")
LABEL = {"main-170": "main file", "native": "model", "large-210": "large file", "large-x1.4": "large file"}

def join(xs): return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]

def changes(row):
    st = row["setting"]; n = len(st["change_layers"])
    at = join([f"layer {l} (Z {z:g} mm)" for l, z in st["change_layers"]])
    size = row["file"].rsplit("-", 2)
    key = next((k for k in LABEL if row["file"].endswith(f"-{k}.stl")), None)
    who = LABEL.get(key, "each plate")
    lay = f"{st['layer_mm']:g} mm layers with a {st['first_layer_mm']:g} mm first layer"
    txt = f"{n + 1} colours without AMS ({who}): slice at {lay} and add a filament change at {at}"
    return txt + (". One layer mixes the two colours at each change." if not st["all_aligned"] else ".")

changed = 0
for m in models:
    i = m["id"]; e = sc.get(i)
    guide = []
    if e and "files" in e and all(r["ok"] for r in e["files"]):
        md = open(os.path.join(ROOT, "research/listings/marketplace", i + ".md")).read()
        plates = re.findall(r"^\| Plate (\d+) \| (\S+) \| (.+?) \|$", md, re.M)
        if len(plates) > 1:
            guide.append(f"Print {len(plates)} plates: " + "; ".join(f"plate {n}: {ps}" for n, _, ps in plates) + ".")
        elif plates and "," in plates[0][2]:
            guide.append(f"All parts ({plates[0][2]}) print together on one plate.")
        for r in e["files"]:
            if r.get("colour_changes") and changes(r) not in guide: guide.append(changes(r))
        beds = sorted({r["bed"] for r in e["files"]})
        guide.append(f"Slicer-tested in {SLICER}: every file slices on its bed ({'; '.join(beds)}). Not yet test-printed.")
    new = guide or None
    if m.get("print_guide") != new:
        changed += 1
        if new: m["print_guide"] = new
        else: m.pop("print_guide", None)
json.dump(models, open(MP, "w"), ensure_ascii=False, indent=1); open(MP, "a").write("\n")
print("print_guide updated for", changed, "models")
