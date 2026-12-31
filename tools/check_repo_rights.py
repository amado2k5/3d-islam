#!/usr/bin/env python3
"""Fail if the public repo tracks (or is about to commit) sale-grade model files.
Rules: no STL/3MF/OBJ/FBX/PLY/ZIP/BLEND anywhere; GLB only under site/models/<id>/preview.glb and at most
MAX_PREVIEW_FACES triangles; no model generator scripts in tools/.
Usage: python3 tools/check_repo_rights.py [--staged]
"""
import os, re, subprocess, sys
MAX_PREVIEW_FACES = 20000
BANNED = re.compile(r"\.(stl|3mf|obj|fbx|ply|zip|blend|step|stp|f3d|scad)$", re.I)
def files(staged):
    cmd = ["git", "diff", "--cached", "--name-only", "--diff-filter=ACMR"] if staged else ["git", "ls-files"]
    return [f for f in subprocess.check_output(cmd, text=True).splitlines() if f]
def main():
    staged = "--staged" in sys.argv
    bad = []
    for f in files(staged):
        if BANNED.search(f): bad.append(f"{f}: sale-grade/printable format not allowed in the public repo")
        elif f.lower().endswith((".glb", ".gltf")):
            if not re.fullmatch(r"site/models/[a-z0-9-]+/preview\.glb", f): bad.append(f"{f}: GLB only allowed as site/models/<id>/preview.glb")
            elif os.path.exists(f):
                try:
                    import trimesh
                    n = len(trimesh.load(f, force="mesh").faces)
                    if n > MAX_PREVIEW_FACES: bad.append(f"{f}: {n} faces > {MAX_PREVIEW_FACES} (decimate with tools/private_pipeline.py)")
                except Exception as e: bad.append(f"{f}: could not inspect ({e})")
        elif re.match(r"tools/(fallback|generate|gen)_.*\.py$", f) and not f.startswith("tools/generators/"): bad.append(f"{f}: model generator scripts belong in the private dir")
    if bad:
        print("Rights check FAILED:\n  " + "\n  ".join(bad)); sys.exit(1)
    print("Rights check passed (%d files)." % len(files(staged)))
main()
