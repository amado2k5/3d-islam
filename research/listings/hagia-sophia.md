# Hagia Sophia (Ayasofya), Istanbul: parametric printable edition (listing notes, DRAFT)

Generator: tools/generators/hagia_sophia.py (Ottoman helpers in _lib.py). Check with tools/local_repair.py. Website preview: tools/make_preview.py. Sale files are private.

## Validation (local_repair.py, 2027-01-01)
| Size | Extents (mm) | Under 0.8 mm | Verdict |
|---|---|---|---|
| main 170 | 156 × 170 × 100.2 | 0 % | PASS |
| large 210 | 192.8 × 210 × 123.8 | 0 % | PASS |
Single watertight body. Fixes made on the way: loose window ribs became floating slivers, so they were replaced with a facet band; the half-domes only touched the drum tangentially, so they were moved 1 mm inward; a lip under the minaret transitions was removed.

## Description (truthful)
- The buttressed body and the central square bay.
- The main dome on a raised drum ringed by 20 buttresses, which suggest the window drum (the 40 windows are not cut). The dome springs at about 40 m to scale, so it stands clear of the hall.
- Two half-domes on the east-west axis.
- Four Ottoman pencil minarets with one to three balconies (stylised alike).
Stylised and simplified, not survey-accurate. The building is a mosque again (since 2020) and a World Heritage site; keep titles neutral.

Preview update (2027-01-01): terracotta wall colour, a higher dome and drum buttresses, so the preview reads clearly. Revalidated PASS at 170 and 210 mm.

## Print settings
0.4 mm nozzle, 0.12–0.16 mm layers (minarets are tall and slender, so print slowly and use a brim), 3 walls, 10–15 % gyroid infill, PLA. No supports are expected.

## Price and marketplace notes
Same as research/listings/masjid-al-haram.md.

## Sources
- Architecture: Wikipedia "Hagia Sophia"; UNESCO WHC 356.
- Visual references: "Hagia Sophia from Northwest, 2024.jpg" (CC0) and others in research/meshy-next-batch.md.

## QA checklist
- [ ] generator-report: minarets 4, half_domes 2, bodies 1
- [ ] test print; after publishing, run tools/add_listing.py <id> <store> <url>
