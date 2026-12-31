# Local repair and validation (run on your Mac)

`tools/local_repair.py` repairs a Meshy export on your own computer and checks whether it will print. It writes 170 mm and 210 mm versions as STL and 3MF. It refuses to write inside any git repository, so paid files cannot end up in the public repo by accident.

## One-time setup (macOS, Python 3.10+)
```
python3 -m venv ~/3dtools && source ~/3dtools/bin/activate
pip install "trimesh>=4.4" numpy scipy rtree networkx lxml manifold3d pymeshfix fast-simplification
curl -LO https://raw.githubusercontent.com/amado2k5/3d-islam/main/tools/local_repair.py
```

## Run it
```
source ~/3dtools/bin/activate
python3 local_repair.py ~/Downloads/haram-meshy-v2.stl --id masjid-al-haram --out ~/3d-private --version meshy-v2 --base-cut 0.6
```
Outputs go to `~/3d-private/masjid-al-haram/meshy-v2/`:
- `masjid-al-haram-main-170.stl/.3mf`: fits Bambu A1 mini (180 mm) and every larger printer.
- `masjid-al-haram-large-210.stl/.3mf`: fits 220 mm-class beds and larger (max 210 × 210 × 240 mm).
- `*-thin-map.glb`: drag it into https://modelviewer.dev/editor or Bambu Studio. **Red** means walls under 0.8 mm (will not print). **Orange** means under 1.2 mm (fragile).
- `report.json`: raw and repaired topology (edges with 1, 2 or more faces, edges with exactly 4 faces, bodies, watertight), wall-thickness percentiles, thin area in mm², bed contact, verdict.

## What it does
1. **Real topology** of the STL after welding vertices: boundary edges, non-manifold edges (and how many have exactly 4 faces), separate bodies, degenerate faces.
2. **Decimates** to 400k triangles by default (`--target-faces`). Meshy's 1.5 M is more than slicers and marketplaces handle well.
3. **Repairs** each body: closed bodies pass straight through; others go through MeshFix, which fixes holes, non-manifold edges and overlaps. Debris specks are dropped. Everything is then boolean-unioned into one solid with manifold3d.
4. Optional **flat base** (`--base-cut 0.6` slices 0.6 mm off the bottom for full bed contact).
5. **Thin features**: ray-samples wall thickness. It fails if more than 1% of the surface, or more than 25 mm², is under 0.8 mm. That catches thin minarets even on a large model.
6. Scales to both sizes and writes STL + 3MF.

## Reading your current Haram study (170 × 121.5 × 60.9 mm, 1,539,736 triangles, 4 edges with 4 faces, Meshy 1.4% < 1 mm)
- The **4-face edges** are places where two parts touch along a single edge. The union step usually resolves them. If the report still lists "zero-thickness contacts", merge or thicken those parts.
- **1.4% under 1 mm** is likely the minaret tips and railings. Check the red areas in the thin map. The minarets need at least 2.5 mm diameter at 170 mm.
- **Minaret count** must be checked by eye: the current mosque has 13. Re-prompt Meshy with the count and positions (see research/mosques-2-10.md / research/references/masjid-al-haram.json).
- A **PASS is never "ready to sell"**. You still need a visual likeness check, a test print and your approval.
