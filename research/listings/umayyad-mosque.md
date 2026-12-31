# Umayyad Mosque, Damascus: parametric printable edition (listing notes, DRAFT)

Generator: tools/generators/umayyad_mosque.py. Check with tools/local_repair.py. Website preview: tools/make_preview.py (low detail, preview only). Sale files are private.

## Validation (local_repair.py, run 2026-12-31)
| Size | Extents (mm) | Under 0.8 mm | Verdict |
|---|---|---|---|
| main 170 | 170 × 109.3 × 81.4 | 0 % | PASS |
| large 210 | 210 × 135.1 × 100.6 | 0 % | PASS |
Single body; passed first time.

## Description (truthful)
- The prayer hall with three gabled aisles and the higher transept, with its gabled courtyard facade.
- The Dome of the Eagle on an octagonal drum.
- Courtyard arcades.
- The Dome of the Treasury, shown on a solid pedestal because its columns are too thin to print at this scale.
- Three minarets: of the Bride, of Jesus and of Qaytbay.
Stylised and simplified, not survey-accurate. Damaged areas restored since 2011 are shown in their pre-war form.

## Print settings (recommended starting point)
0.4 mm nozzle, 0.16 mm layers, 3 walls, 10–15 % gyroid infill, PLA. No supports are expected. Check the slicer's overhang preview.

## Price and marketplace notes
Same as research/listings/masjid-al-haram.md: Cults3D, Thangs and MyMiniFactory $3.99; Printables $5.00; MakerWorld and Thingiverse free teaser or skip; Creality Cloud to check.

## Sources
- Architecture: Wikipedia "Umayyad Mosque"; Archnet.
- Visual references: CSC 0190 (2009, CC BY 2.0), rooftop view with the three minarets (2006, CC BY 2.0), arcade and minaret (2009, CC BY 2.0).

## QA checklist
- [ ] generator-report: minarets 3, dome_of_the_eagle 1, bodies 1
- [ ] PASS at both sizes; test print; after publishing, run tools/add_listing.py ... --check
