# Great Mosque of Xi'an: parametric printable edition (listing notes, DRAFT)

Generator: tools/generators/xian_great_mosque.py. Check with tools/local_repair.py. Website preview: tools/make_preview.py. Sale files are private.

## Validation (local_repair.py, 2027-01-01)
| Size | Extents (mm) | Under 0.8 mm | Verdict |
|---|---|---|---|
| main 170 | 170 × 60 × 33.2 | 0 % | PASS |
| large 210 | 210 × 74.1 × 41 | 0 % | PASS |
Single watertight body. Fixed on the way: a 0.4 mm roof lip on the pavilion.

## Description (truthful)
- The long walled compound with four courtyards and gate halls.
- The wooden pailou archway.
- The octagonal two-storey Shengxin Lou (the minaret pavilion) with stacked roofs.
- The prayer hall at the west end under hipped glazed-tile roofs.
Stylised and simplified, not survey-accurate. The length is compressed about 0.6× so the compound fits 170 mm. Say this in the listing.

## Print settings
0.4 mm nozzle, 0.16 mm layers, 3 walls, 10–15 % gyroid infill, PLA. No supports are expected. Use a brim for tall minarets.

## Price and marketplace notes
Same as research/listings/masjid-al-haram.md.

## Sources
- Architecture: Wikipedia "Great Mosque of Xi'an".
- Visual references: 2025 CC0 minaret pavilion and others in research/picks-11-30.json.

## QA checklist
- [ ] generator-report: courtyards 4, pavilion_storeys 2, bodies 1
- [ ] test print; after publishing, run tools/add_listing.py <id> <store> <url>
