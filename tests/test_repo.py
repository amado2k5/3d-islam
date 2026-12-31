#!/usr/bin/env python3
"""Repo hygiene: no sale-grade files tracked, previews are low-detail, licenses present."""
import os, subprocess, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
fails = []
r = subprocess.run([sys.executable, "tools/check_repo_rights.py"], capture_output=True, text=True)
print(r.stdout.strip());  r.returncode and fails.append("rights check")
lic = open("LICENSE").read()
for s in ("EXCLUDED: 3D MODELS", "MIT License", "all rights reserved"):
    if s.lower() not in lic.lower(): fails.append("LICENSE missing: " + s)
if not os.path.exists("MODELS-LICENSE.md"): fails.append("MODELS-LICENSE.md missing")
if not os.path.exists("site/terms.html"): fails.append("site/terms.html missing")
print("%d failure(s)" % len(fails), fails); sys.exit(1 if fails else 0)
