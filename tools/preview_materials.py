#!/usr/bin/env python3
"""Give each colour body of a website preview GLB its own named PBR material (name = geometry name, e.g. part0),
so the site's Multicolor tab can recolour bodies with model-viewer's material API. Geometry is unchanged.
Usage: python3 tools/preview_materials.py site/models/*/preview.glb
"""
import sys, numpy as np, trimesh

def convert(path):
    s = trimesh.load(path, force="scene")
    for name, g in s.geometry.items():
        if isinstance(g.visual, trimesh.visual.TextureVisuals) and getattr(g.visual.material, "name", None) == name:
            continue
        try: c = np.asarray(g.visual.vertex_colors if g.visual.kind == "vertex" else g.visual.face_colors, float).mean(axis=0)
        except Exception: c = np.array([200, 200, 200, 255.0])
        mat = trimesh.visual.material.PBRMaterial(name=name, baseColorFactor=[float(v) / 255 for v in c[:3]] + [1.0], metallicFactor=0.0, roughnessFactor=0.85)
        g.visual = trimesh.visual.TextureVisuals(material=mat)
    s.export(path)
    return list(s.geometry)

if __name__ == "__main__":
    for p in sys.argv[1:]:
        print(p, convert(p))
