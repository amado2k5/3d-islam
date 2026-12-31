# Great Mosque of Samarra and the Malwiya: parametric printable edition (listing notes, DRAFT)

Generator: tools/generators/great_mosque_samarra.py. Check with tools/local_repair.py. Website preview: tools/make_preview.py (low detail, preview only). Sale files are private.

## Validation (local_repair.py, run 2026-12-31)
| Size | Extents (mm) | Under 0.8 mm | Verdict |
|---|---|---|---|
| main 170 | 95.4 × 170 × 44.8 | 0 % | PASS |
| large 210 | 117.8 × 210 × 55.4 | 0 % | PASS |
Single body; passed first time.

## Description (truthful)
- The surviving brick enclosure with its 44 semicircular towers. The interior is open ground, as today.
- The Malwiya minaret: a square base and a conical tower wound by five anticlockwise ramp turns, topped by a pavilion.
Stylised and simplified, not survey-accurate. The minaret is enlarged 1.4× relative to the enclosure, and its distance from the north wall is shortened, so the ramp prints and the model fits 170 mm. Say this in the listing.

## Print settings (recommended starting point)
0.4 mm nozzle, 0.16 mm layers, 3 walls, 10–15 % gyroid infill, PLA. No supports are expected. Check the slicer's overhang preview.

## Price and marketplace notes
Same as research/listings/masjid-al-haram.md: Cults3D, Thangs and MyMiniFactory $3.99; Printables $5.00; MakerWorld and Thingiverse free teaser or skip; Creality Cloud to check.

## Sources
- Architecture: Wikipedia "Great Mosque of Samarra"; UNESCO WHC 276.
- Visual references: Chris Hoare, late 1970s, CC BY 2.0; 2017 and 2022 minaret photos, CC BY-SA 4.0; wall view, 2012, CC BY-SA 4.0.

## QA checklist
- [ ] generator-report: towers 44, ramp_turns 5, bodies 1
- [ ] PASS at both sizes; test print; after publishing, run tools/add_listing.py ... --check
