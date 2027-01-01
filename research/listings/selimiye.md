# Selimiye Mosque, Edirne: parametric printable edition (listing notes, DRAFT)

Generator: tools/generators/selimiye.py (Ottoman helpers in _lib.py). Check with tools/local_repair.py. Website preview: tools/make_preview.py. Sale files are private.

## Validation (local_repair.py, 2027-01-01)
| Size | Extents (mm) | Under 0.8 mm | Verdict |
|---|---|---|---|
| main 170 | 109.9 × 170 × 104.8 | 0 % | PASS |
| large 210 | 135.8 × 210 × 129.5 | 0 % | PASS |
Single watertight body. Fixes made on the way: a 0.3 mm dome lip over the drum; minaret cap tips.

## Description (truthful)
- The single great dome on an octagon with eight buttress turrets.
- Four very tall corner minarets with three balconies each.
- The forecourt with domed porticoes.
Stylised and simplified, not survey-accurate.

## Print settings
0.4 mm nozzle, 0.12–0.16 mm layers (minarets are tall and slender, so print slowly and use a brim), 3 walls, 10–15 % gyroid infill, PLA. No supports are expected.

## Price and marketplace notes
Same as research/listings/masjid-al-haram.md.

## Sources
- Architecture: Wikipedia "Selimiye Mosque"; UNESCO WHC 1366.
- Visual references: 2015 CC0 primary and others in research/meshy-next-batch.md.

## QA checklist
- [ ] generator-report: minarets 4, balconies 12, turrets 8, bodies 1
- [ ] test print; after publishing, run tools/add_listing.py <id> <store> <url>
