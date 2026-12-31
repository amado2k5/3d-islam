# Meshy runbook (owner drives Chrome; Claude validates)

## 1. Generate (meshy.ai, in Chrome)
1. **Image to 3D**. Use multi-image if your plan has it, otherwise single image.
2. Upload the reference(s) listed in `research/references/<id>.json`. Start with the `primary` role. Download the original via its `original_url`, and crop out sky, cranes and the clock tower if you can.
3. Paste the prompt / negative prompt from `research/mosques.json` (or batch2 file). Short versions for Masjid al-Haram are below.
4. Settings: Topology **Triangle**, polycount **high**, symmetry **off** (mosques are not symmetric), texture optional (printing ignores texture; colour comes from the 3MF split).
5. Generate 2-4 variants. Download the best as **GLB** (preferred) or **STL/OBJ**.

## 2. Relay to Claude
Put files in `incoming/<id>/` (git-ignored) in this repo/sandbox, or attach them in chat. Name them `<id>-meshy-v1.glb`, etc.

## 2b. Private intake (no file picker needed)
- **On your Mac:** `tools/local_repair.py` (see docs/LOCAL_REPAIR.md). It writes 170 and 210 mm STL+3MF to a private folder such as ~/3d-private and refuses to write inside a git repo.
- **In the sandbox** (if a file reaches it): `python3 tools/private_pipeline.py <id> <file>` writes to /workspace/private-3d (outside git). The sale zip is built only on PASS, plus a low-detail public preview.
- `tools/check_repo_rights.py` (pre-commit hook via `tools/install_hooks.sh`) blocks STL/3MF/OBJ/ZIP and high-poly GLBs from the public repo.

## 3. Validate (Claude runs)
```
tools/intake.sh masjid-al-haram incoming/masjid-al-haram/masjid-al-haram-meshy-v1.glb
```
- Repairs (merge vertices, fix normals, fill holes, manifold rebuild), orients Z-up, scales to **main <=170 mm** and **large <=210x210x240 mm**.
- Checks: watertight, manifold, winding, single body / floating parts, wall thickness (ray sampling; <0.8 mm fails), overhangs, bed contact, triangle count.
- Writes `build/<id>/<version>/report.json`, repaired STL/3MF/GLB and a poster render.
- **PASS does not mean publish.** A human still has to review the poster and the GLB (shape fidelity: correct minaret count, no melted domes, no text garbage), and ideally do a test print. Then the owner confirms.

## 4. List (owner, after confirmation)
Price $3.99. Printables $5.00 (platform minimum). MakerWorld free or members-only. Thingiverse free teaser. See research/pricing.md. Put the listing URLs into `site/data/models.json` → `listings`. The gallery shows "Available" only for real https links.

## Masjid al-Haram: short prompt (under 600 characters)
> Architectural scale model of Masjid al-Haram, Mecca, current form: black Kaaba with gold band at the centre of a round white marble courtyard; ring of small grey domes on the old arcade; multi-level white galleries around it; large white halls with rows of arches; 13 tall slender white minarets with balconies and gold crescent tips; flat square base. Solid, watertight, no floating parts, thick walls, crisp edges, printable.

Negative: people, crowds, cranes, scaffolding, clock tower, hotels, skyscrapers, cars, trees, text, thin wires, floating parts.
