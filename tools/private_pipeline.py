#!/usr/bin/env python3
"""Private intake for incoming model files (Meshy GLB/OBJ/STL/FBX->GLB). Sale files never touch the public repo.

Usage:
  python3 tools/private_pipeline.py <id> <input-file> [--version v1] [--private-dir DIR] [--stage-preview]

Writes everything to PRIVATE_DIR/<id>/<version>/ (default $PRIVATE_3D_DIR or /workspace/private-3d), which must be
outside any git work tree:
  source/      original upload + sha256
  print/       repaired, scaled STL/3MF/GLB for main (<=170 mm) and large (<=210x210x240 mm) + report.json
  sale/        <id>-<version>-print-files.zip (only if validation PASSES): STL+3MF, README, personal-use license
  public/      decimated, low-detail preview.glb + poster.webp (safe to show on the website)
  summary.json
--stage-preview copies ONLY public/preview.glb and poster.webp into site/models/<id>/ (still needs owner approval to commit).
Nothing is ever published or listed automatically.
"""
import argparse, hashlib, json, os, shutil, subprocess, sys, zipfile, math, datetime
import numpy as np, trimesh

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PREVIEW_FACES = 8000   # deliberately low detail: fine for an on-screen preview, poor for printing

def inside_git(path):
    p = os.path.abspath(path)
    while True:
        if os.path.exists(os.path.join(p, ".git")): return p
        q = os.path.dirname(p)
        if q == p: return None
        p = q

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()

def decimate(mesh, faces):
    if len(mesh.faces) <= faces: return mesh.copy()
    try:
        return mesh.simplify_quadric_decimation(face_count=faces)
    except TypeError:
        return mesh.simplify_quadric_decimation(faces)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("id"); ap.add_argument("input")
    ap.add_argument("--version", default=None)
    ap.add_argument("--private-dir", default=os.environ.get("PRIVATE_3D_DIR", "/workspace/private-3d"))
    ap.add_argument("--stage-preview", action="store_true")
    a = ap.parse_args()
    pd = os.path.abspath(a.private_dir)
    repo = inside_git(pd)
    if repo:
        sys.exit(f"REFUSING: private dir {pd} is inside git work tree {repo}. Use a directory outside the repo.")
    ver = a.version or os.path.splitext(os.path.basename(a.input))[0]
    base = os.path.join(pd, a.id, ver)
    for d in ("source", "print", "sale", "public"): os.makedirs(os.path.join(base, d), exist_ok=True)
    src = os.path.join(base, "source", os.path.basename(a.input))
    if os.path.abspath(a.input) != src: shutil.copy2(a.input, src)
    digest = sha256(src)

    # 1. validate + repair + scale (main and large)
    r = subprocess.run([sys.executable, os.path.join(ROOT, "tools/validate_mesh.py"), src, "--out", os.path.join(base, "print"), "--name", a.id],
                       capture_output=True, text=True)
    rep_path = os.path.join(base, "print", "report.json")
    report = json.load(open(rep_path)) if os.path.exists(rep_path) else {"verdict": "LOAD ERROR", "stdout": r.stdout[-2000:], "stderr": r.stderr[-2000:]}
    verdict = report.get("verdict")

    # 2. sale package (only on PASS)
    sale_zip = None
    if verdict == "PASS":
        refs = os.path.join(ROOT, "research/references", f"{a.id}.json")
        credits = []
        if os.path.exists(refs):
            credits = [v.get("attribution") for v in json.load(open(refs)).get("views", [])[:5] if v.get("attribution")]
        readme = "\n".join([
            f"{a.id} – 3d.islam.museum print files ({ver})", "",
            "main/  : fits 180 mm beds (Bambu A1 mini and larger), max 170 mm",
            "large/ : fits 220 mm-class beds and larger, max 210 x 210 x 240 mm", "",
            "Suggested: PLA, 0.4 mm nozzle, 0.16-0.2 mm layers, 3 walls, 15% infill, supports only if your slicer flags islands.",
            "Multi-colour: open the .3mf; assign up to 4 filaments to the named objects.", "",
            "Reference photo credits (used as references only):"] + [" - " + c for c in credits] + ["",
            "Licence: personal, non-commercial printing only. No redistribution or resale of the files. See LICENSE.txt."])
        lic = ("Copyright (c) Ahmed Abdel Aal / islam.museum. All rights reserved.\n"
               "You may print this model for personal, non-commercial use. You may not share, upload, resell or redistribute "
               "the files, or sell prints, without written permission.\n")
        sale_zip = os.path.join(base, "sale", f"{a.id}-{ver}-print-files.zip")
        with zipfile.ZipFile(sale_zip, "w", zipfile.ZIP_DEFLATED) as z:
            for t in ("main", "large"):
                for ext in ("stl", "3mf"):
                    p = os.path.join(base, "print", t, f"{a.id}-{t}.{ext}")
                    if os.path.exists(p): z.write(p, f"{t}/{os.path.basename(p)}")
            z.writestr("README.txt", readme); z.writestr("LICENSE.txt", lic)

    # 3. public low-detail preview (from the repaired main mesh if available, else the raw upload)
    mesh_path = os.path.join(base, "print", "main", f"{a.id}-main.stl")
    m = trimesh.load(mesh_path if os.path.exists(mesh_path) else src, force="mesh")
    pv = decimate(m, PREVIEW_FACES)
    pv.visual = trimesh.visual.ColorVisuals(pv, face_colors=[226, 220, 205, 255])
    if os.path.exists(mesh_path):  # Z-up print mesh -> Y-up glTF
        pv.apply_transform(trimesh.transformations.rotation_matrix(-math.pi / 2, [1, 0, 0]))
    pub = os.path.join(base, "public"); glb = os.path.join(pub, "preview.glb")
    pv.export(glb)
    # poster
    tmp = os.path.join(base, "_render"); os.makedirs(os.path.join(tmp, "m"), exist_ok=True); os.makedirs(os.path.join(tmp, "data"), exist_ok=True); os.makedirs(os.path.join(tmp, "vendor"), exist_ok=True)
    shutil.copy(os.path.join(ROOT, "site/vendor/model-viewer.min.js"), os.path.join(tmp, "vendor"))
    shutil.copy(glb, os.path.join(tmp, "m/p.glb"))
    json.dump([{"id": "p", "preview": "m/p.glb", "poster": "m/poster.webp"}], open(os.path.join(tmp, "data/models.json"), "w"))
    subprocess.run([sys.executable, os.path.join(ROOT, "tools/render_posters.py"), tmp], capture_output=True)
    if os.path.exists(os.path.join(tmp, "m/poster.webp")): shutil.copy(os.path.join(tmp, "m/poster.webp"), os.path.join(pub, "poster.webp"))
    shutil.rmtree(tmp, ignore_errors=True)

    staged = False
    if a.stage_preview:
        dst = os.path.join(ROOT, "site/models", a.id); os.makedirs(dst, exist_ok=True)
        shutil.copy(glb, os.path.join(dst, "preview.glb"))
        if os.path.exists(os.path.join(pub, "poster.webp")): shutil.copy(os.path.join(pub, "poster.webp"), os.path.join(dst, "poster.webp"))
        staged = True

    summary = {"id": a.id, "version": ver, "when": datetime.datetime.utcnow().isoformat() + "Z", "source": src, "sha256": digest,
               "verdict": verdict, "publishable": False, "sale_zip": sale_zip, "public_preview": glb,
               "public_preview_faces": int(len(pv.faces)), "staged_to_site": staged,
               "results": {t: {k: v.get(k) for k in ("verdict", "fails", "warnings", "extents_mm", "bodies", "triangles")} for t, v in report.get("results", {}).items()},
               "repair": report.get("repair"), "next": "Visual review of public/poster.webp, then owner approval before staging/committing preview or listing."}
    json.dump(summary, open(os.path.join(base, "summary.json"), "w"), indent=1)
    print(json.dumps(summary, indent=1))
    sys.exit(0 if verdict == "PASS" else 1)

if __name__ == "__main__":
    main()
