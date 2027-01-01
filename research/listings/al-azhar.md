# al-Azhar Mosque, Cairo: parametric printable edition (listing notes, DRAFT)

Generator: tools/generators/al_azhar.py. Check with tools/local_repair.py. Website preview: tools/make_preview.py. Sale files are private.

## Validation (local_repair.py, 2027-01-01)
| Size | Extents (mm) | Under 0.8 mm | Verdict |
|---|---|---|---|
| main 170 | 129 × 170 × 52.9 | 0 % | PASS |
| large 210 | 159.4 × 210 × 65.4 | 0 % | PASS |
Single watertight body; passed first time.

## Description (truthful)
- The Fatimid courtyard with keel-arched arcades.
- The raised axial nave, the mihrab dome and the Katkhuda extension dome.
- The madrasa domes.
- Five minarets, including al-Ghuri's with its distinctive double finial.
Stylised and simplified, not survey-accurate. Minaret positions are simplified.

## Print settings
0.4 mm nozzle, 0.16 mm layers, 3 walls, 10–15 % gyroid infill, PLA. No supports are expected. Check the slicer's overhang preview.

## Price and marketplace notes
Same as research/listings/masjid-al-haram.md: Cults3D, Thangs and MyMiniFactory $3.99; Printables $5.00; MakerWorld and Thingiverse free teaser or skip; Creality Cloud to check.

## Sources
- Architecture: Wikipedia "Al-Azhar Mosque"; Archnet.
- Visual references: "The Al-Azhar Mosque in Cairo 12.jpg" (2011, CC0) and others in research/picks-11-30.json.

## QA checklist
- [ ] generator-report: minarets 5, domes 4, bodies 1
- [ ] test print; after publishing, run tools/add_listing.py <id> <store> <url> --check
