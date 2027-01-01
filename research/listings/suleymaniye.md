# Süleymaniye Mosque, Istanbul: parametric printable edition (listing notes, DRAFT)

Generator: tools/generators/suleymaniye.py (Ottoman helpers in _lib.py). Check with tools/local_repair.py. Website preview: tools/make_preview.py. Sale files are private.

## Validation (local_repair.py, 2027-01-01)
| Size | Extents (mm) | Under 0.8 mm | Verdict |
|---|---|---|---|
| main 170 | 108.7 × 170 × 109.2 | 0 % | PASS |
| large 210 | 134.3 × 210 × 135 | 0 % | PASS |
Single watertight body. Fixes made on the way: a half-dome apex touching the main dome (a non-manifold edge); portico domes overlapping the minaret bases; the slender cap tips.

## Description (truthful)
- The central dome with two half-domes and the side-aisle domes.
- The forecourt with domed porticoes.
- Four minarets: two tall ones next to the mosque with three balconies each, and two at the far corners with two each (10 balconies in total).
Stylised and simplified, not survey-accurate.

## Print settings
0.4 mm nozzle, 0.12–0.16 mm layers (minarets are tall and slender, so print slowly and use a brim), 3 walls, 10–15 % gyroid infill, PLA. No supports are expected.

## Price and marketplace notes
Same as research/listings/masjid-al-haram.md.

## Sources
- Architecture: Wikipedia "Süleymaniye Mosque"; Archnet.
- Visual references: 2022 CC0 aerial (Hunanuk) and others in research/meshy-next-batch.md.

## QA checklist
- [ ] generator-report: minarets 4, balconies 10, half_domes 2, bodies 1
- [ ] test print; after publishing, run tools/add_listing.py <id> <store> <url>
