# Quba Mosque: parametric printable edition (listing notes, DRAFT)

Generator: tools/generators/quba_mosque.py. Validate with tools/local_repair.py. Sale files are private.

## Validation (local_repair.py, run 2026-12-31)
| Size | Extents (mm) | Walls under 0.8 mm | Under 1.2 mm | Verdict |
|---|---|---|---|---|
| main 170 | 110 × 170 × 63.4 | 0.01 % (5.9 mm²) | 0.1 % | PASS (limit: 1 % and 25 mm²) |
| large 210 | 135.9 × 210 × 78.3 | 0.01 % (9.1 mm²) | 0.01 % | PASS |
Single watertight body, 0 non-manifold edges.
First run: FAIL. Window cuts on the dome drums left slivers, so they were replaced with a moulded band, and the minaret cap lip was fixed.
The small remaining thin area is sampled at the junction where a dome meets the parapet. Check it in the slicer preview.

## Title
Quba Mosque, Madinah: the first mosque in Islam. 56 domes, 4 minarets. Printable, no supports.

## Description
A stylised, printable model of Quba Mosque as rebuilt by Abdel-Wahed El-Wakil in 1986:
- a raised prayer hall on an arcaded ground storey, around an open courtyard;
- six large domes over the qibla hall;
- two-bay porticoes on the east and west and a one-bay portico on the north, plus the women's area, giving 56 domes in all;
- a crenellated white parapet;
- four corner minarets with square bases, octagonal shafts, round upper stages and silver caps.

## Files
| File | Size | Fits |
|---|---|---|
| main 3MF + STL | 110 × 170 × 63.4 mm | 180 mm beds and up |
| large 3MF + STL | 135.9 × 210 × 78.3 mm | 220 mm+ beds |
Colours: base grey, building white, caps silver.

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

## Architecture sources (facts only)
- Plan, 6 large domes, porticoes and minaret form: Archnet "Qubbah Mosque" (site 548); Wikipedia "Quba Mosque" (4 minarets, 56 domes).
- Visual references: "Quba Mosque Full Picture (2024).jpg", Kaliper1, CC BY-SA 4.0; "Quba Mosque SA.jpg", CC BY 2.0. Both on Wikimedia Commons.
- Note: the current expansion around the mosque is changing its surroundings. The model shows the 1986 building only.

## QA checklist
- [ ] generator-report.json: minarets 4, large_domes 6, small_domes 50, bodies 1
- [ ] local_repair verdict PASS at both sizes
- [ ] test print of the main size checked before listing
