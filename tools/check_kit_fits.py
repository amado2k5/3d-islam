#!/usr/bin/env python3
"""Virtual assembly check for multipart kits: places the validated native parts from the private package in their
assembled positions and measures the overlap volume between every pair (must be ~0, i.e. the parts fit together
without interference). Reads ~/private-3d/<id>/package/<id>-<part>-native.stl (read-only). Prints a summary.
Usage: python3 tools/check_kit_fits.py [--private ~/private-3d]
"""
import argparse, itertools, math, os
import numpy as np, trimesh, manifold3d as mf
ap = argparse.ArgumentParser(); ap.add_argument("--private", default=os.path.expanduser("~/private-3d")); a = ap.parse_args()

def part(i, p):
    m = trimesh.load(os.path.join(a.private, i, "package", f"{i}-{p}-native.stl")); return m
def centre_xy(m, cx, cy):
    """Validated files are centred on their bounding box; (cx, cy) is that box's centre in the design frame."""
    m = m.copy(); m.apply_translation([cx, cy, 0]); return m
def T(m, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    m = m.copy()
    for ang, ax in ((rx, [1, 0, 0]), (ry, [0, 1, 0]), (rz, [0, 0, 1])):
        if ang: m.apply_transform(trimesh.transformations.rotation_matrix(math.radians(ang), ax))
    m.apply_translation([x, y, z]); return m
def man(m):
    m = m.copy(); m.merge_vertices()
    return mf.Manifold(mf.Mesh(vert_properties=np.asarray(m.vertices, np.float32), tri_verts=np.asarray(m.faces, np.uint32)))
def check(name, parts, probes=()):
    worst = 0.0; lines = []
    for (x, mx), (y, my) in itertools.combinations(parts.items(), 2):
        v = (man(mx) ^ man(my)).volume(); worst = max(worst, v)
        if v > 0.05: lines.append(f"  OVERLAP {x}/{y}: {v:.2f} mm3")
    for label, mesh, pts in probes:
        d = trimesh.proximity.signed_distance(mesh, np.asarray(pts, float))
        lines.append(f"  gap {label}: {np.round(-d, 2).tolist()} mm")
    print(f"{name}: {'OK' if worst <= 0.05 else 'INTERFERENCE'} (max overlap {worst:.2f} mm3)"); [print(l) for l in lines]
    return worst <= 0.05

ok = []
# astrolabe: alidade (flipped) on the back, mater, plate (keyed), rete, pin through all
i = "inv-astrolabe"
mater = centre_xy(part(i, "mater"), 0, 7.75); plate = T(centre_xy(part(i, "plate"), 0, 0.9), z=3.0)
rete = T(centre_xy(part(i, "rete"), 0, 0), z=5.6 + 0.05)
ali = T(centre_xy(part(i, "alidade"), 0, 0), rx=180, z=-0.05)
pin = T(centre_xy(part(i, "pin"), 0, 0), z=-2.4 - 2.0 - 0.1)
ok.append(check(i, {"mater": mater, "plate": plate, "rete": rete, "alidade": ali, "pin": pin}))
# Ibn Firnas: glider stood up with its tab in the stand slot
i = "inv-ibn-firnas"
st = T(centre_xy(part(i, "stand"), 0, 0), rz=90)
gl = part(i, "glider"); e = gl.extents
gl = centre_xy(gl, 0, -40 + e[1] / 2)                 # design frame: tab spans y -40..-26
gl = T(gl, y=40, rx=90)                               # tab now points down from z=0, plate thickness along -y
gl = T(gl, y=1.5, z=21.0 + 0.05)                     # centre the 3 mm plate in the 3.4 mm slot, tab on the slot floor
ok.append(check(i, {"stand": st, "glider": gl}, probes=[("slot faces to tab", st, [[0, 1.5 + 0.2, 26], [0, -1.5 - 0.2, 26]])]))
# qibla dial: bezel ring around the hub, on the dial base
i = "inv-qibla-compass"
dial = centre_xy(part(i, "dial"), 0, 0); bez = T(centre_xy(part(i, "bezel"), 0, 4.0), z=5.0 + 0.05)
ok.append(check(i, {"dial": dial, "bezel": bez}))
# fanoos lids on their collars
for i, lip in (("fanoos-classic", 106.6), ("fanoos-moroccan", None)):
    body = part(i, "body"); lid = part(i, "lid")
    z = lip if lip else body.extents[2] - 2.8
    ok.append(check(i, {"body": body, "lid": T(lid, z=z + 0.05)}))
# rehal: the two boards cross-lapped at their slots
i = "req-quran-stand"
A = part(i, "board-a"); B = part(i, "board-b")
ys = 140 * 0.42 - 85.0                                 # slot centre relative to the board's bounding-box centre
A = T(centre_xy(A, 0, -ys), z=-2.5); B = T(centre_xy(B, 0, -ys), z=-2.5)   # slot at the origin, board centred on z=0
A = T(A, rx=45); B = T(B, rx=-45)                     # X seen from the side: both boards pivot about the shared slot line (x axis), 90 deg apart
ok.append(check(i, {"board-a": A, "board-b": B}))
print("ALL OK" if all(ok) else "SOME KITS NEED FIXES")
