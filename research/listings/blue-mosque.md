# Sultan Ahmed (Blue) Mosque, Istanbul: parametric printable edition (listing notes, DRAFT)

Generator: tools/generators/blue_mosque.py (Ottoman helpers in _lib.py). Check with tools/local_repair.py. Website preview: tools/make_preview.py. Sale files are private.

## Validation (local_repair.py, 2027-01-01)
| Size | Extents (mm) | Under 0.8 mm | Verdict |
|---|---|---|---|
| main 170 | 102.2 × 170 × 86.3 | 0 % | PASS |
| large 210 | 126.2 × 210 × 106.6 | 0 % | PASS |
Single watertight body. Fixes made on the way: non-manifold contacts between the half-domes and the main dome; lips under the half-dome supports; minarets overlapping portico domes.

## Description (truthful)
- The central dome with four half-domes and four corner domes.
- The forecourt with domed porticoes.
- Six minarets: four with three balconies at the corners of the hall, and two with two balconies at the far corners of the forecourt.
Stylised and simplified, not survey-accurate.

## Print settings
0.4 mm nozzle, 0.12–0.16 mm layers (minarets are tall and slender, so print slowly and use a brim), 3 walls, 10–15 % gyroid infill, PLA. No supports are expected.

## Price and marketplace notes
Same as research/listings/masjid-al-haram.md.

## Sources
- Architecture: Wikipedia "Sultan Ahmed Mosque".
- Visual references in research/meshy-next-batch.md (2026 CC BY 4.0 primary). Gap: no single photo shows all six minarets.

## QA checklist
- [ ] generator-report: minarets 6, half_domes 4, bodies 1
- [ ] test print; after publishing, run tools/add_listing.py <id> <store> <url>
