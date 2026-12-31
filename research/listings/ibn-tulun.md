# Mosque of Ibn Tulun, Cairo: parametric printable edition (listing notes, DRAFT)

Generator: tools/generators/ibn_tulun.py. Check with tools/local_repair.py. Website preview: tools/make_preview.py (low detail, preview only). Sale files are private.

## Validation (local_repair.py, run 2026-12-31)
| Size | Extents (mm) | Under 0.8 mm | Verdict |
|---|---|---|---|
| main 170 | 170 × 170 × 42.2 | 0.01 % (8.1 mm²) | PASS |
| large 210 | 210 × 210 × 52.1 | 0 % | PASS |
Single body; passes the limit (1 % and 25 mm²). The sample is at a junction of the spiral stair. Check it in the slicer preview.

## Description (truthful)
- The square mosque with its arcaded courtyard and crested walls.
- The outer ziyada enclosure.
- The domed central fountain.
- The minaret: square lower stage, a cylindrical stage with an external spiral stair, and an octagonal top with a small dome, linked by a bridge.
Stylised and simplified, not survey-accurate.

## Print settings (recommended starting point)
0.4 mm nozzle, 0.16 mm layers, 3 walls, 10–15 % gyroid infill, PLA. No supports are expected. Check the slicer's overhang preview.

## Price and marketplace notes
Same as research/listings/masjid-al-haram.md: Cults3D, Thangs and MyMiniFactory $3.99; Printables $5.00; MakerWorld and Thingiverse free teaser or skip; Creality Cloud to check.

## Sources
- Architecture: Wikipedia "Mosque of Ibn Tulun"; Archnet.
- Visual references: Ibn Tulun Mosque, Cairo 1/11/14/104 (2026, public domain); Gaspa 2006, CC BY 2.0.

## QA checklist
- [ ] generator-report: fountain 1, bodies 1
- [ ] PASS at both sizes; test print; after publishing, run tools/add_listing.py ... --check
