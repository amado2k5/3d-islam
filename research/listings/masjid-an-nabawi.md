# Al-Masjid an-Nabawi: parametric printable edition (listing notes, DRAFT)

Generator: tools/generators/masjid_an_nabawi.py. Validate with tools/local_repair.py. Sale files are private.

## Validation (local_repair.py, run 2026-12-31)
| Size | Extents (mm) | Walls under 0.8 mm | Under 1.2 mm | Verdict |
|---|---|---|---|---|
| main 170 | 114 × 170 × 47.5 | 0 % | 0.2 % (107.9 mm², minaret balcony edges) | PASS |
| large 210 | 140.8 × 210 × 58.7 | 0 % | 0 % | PASS |
Single watertight body, 38,030 triangles, 0 non-manifold edges.
First run: FAIL (0.06 %, from a 0.2 mm lip under the minaret caps). Fixed with a 1.2 mm collar.

## Title
Al-Masjid an-Nabawi, Madinah: Green Dome, 10 minarets, 27 sliding domes. Printable, 4-colour, no supports.

## Description
A stylised, printable tribute to the Prophet's Mosque:
- the Green Dome over the Prophet's chamber at the south-east of the old block, with a gold finial, and the silver dome near the mihrab;
- the two open courtyards of the Ottoman and first Saudi block;
- the King Fahd expansion wrapping the old block on the west, north and east, with arcaded facades and its 27 sliding domes on square bases;
- all 10 minarets: six of the Fahd era (four at the corners and two at the King Fahd Gate) and four older ones.
Vertical scale is raised ×1.5 for the roofs so the details read. Minaret and dome positions are stylised.

## Files
| File | Size | Fits |
|---|---|---|
| main 3MF + STL | 114 × 170 × 47.5 mm | 180 mm beds (A1 mini) and up |
| large 3MF + STL | 140.8 × 210 × 58.7 mm | 220 mm+ beds (A1, P1S, X1C, K1C, MK4, Core One) |
Colours: base grey, building cream, Green Dome green, finials gold.

## Print settings
- Layer height 0.16 mm (0.12 mm for crisper finials). Nozzle 0.4 mm. 3 walls, 5 top / 4 bottom layers, 10–15 % gyroid infill.
- No supports: domes sit on flat roofs, balconies overhang 0.8 mm over a corbel step, and minaret collars are 1.2 mm thick.
- PLA or PLA+. An optional 3 mm brim helps.
- Single colour: print the merged STL. Multi-colour (AMS/MMU/CFS): use the 3MF, whose colour bodies do not overlap.

## Price and marketplace notes (research/market-terms.md)
Cults3D, Thangs and MyMiniFactory: $3.99. Printables: $5.00 (store minimum). MakerWorld: memberships only, so offer it free or skip. Thingiverse: free only (teaser or skip). Creality Cloud: fees unpublished; check at login.

## Licence
Personal printing only. No redistribution or resale of the files. See MODELS-LICENSE.md.
Listing images must be our own renders or print photos. Never upload the reference photos.

## Architecture sources (facts only; no imagery reproduced)
- 27 sliding domes on 18 m square bases: Arab News (2025), "Domes of Prophet's Mosque unite Islamic artistry and modern engineering".
- Six Fahd-era minarets about 104 m tall, 10 in total: Wikipedia "Prophet's Mosque"; Arab News archive "Expansions of Two Holy Harams".
- Visual reference: "Al-Masjid An-Nabawi (Bird's Eye View).jpg", Konevi, 2018, CC0, Wikimedia Commons.

## QA checklist
- [ ] generator-report.json: minarets 10, sliding_domes 27, green_dome 1, courtyards 2, bodies 1
- [ ] local_repair verdict PASS at both sizes
- [ ] test print of the main size checked before listing
