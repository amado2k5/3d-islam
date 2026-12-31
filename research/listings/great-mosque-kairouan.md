# Great Mosque of Kairouan (Mosque of Uqba): parametric printable edition (listing notes, DRAFT)

Generator: tools/generators/great_mosque_kairouan.py. Check with tools/local_repair.py. Website preview: tools/make_preview.py (low detail, preview only). Sale files are private.

## Validation (local_repair.py, run 2026-12-31)
| Size | Extents (mm) | Under 0.8 mm | Verdict |
|---|---|---|---|
| main 170 | 107.5 × 170 × 43.1 | 0 % | PASS |
| large 210 | 132.8 × 210 × 53.2 | 0 % | PASS |
Single body. Fixes made on the way: the portico arches reached within 0.3 mm of the roof; a dome sat flush on a drum with a different facet count.

## Description (truthful)
- Massive buttressed enclosure with merlons.
- Arcaded courtyard porticoes.
- The raised prayer hall with its axial nave and two ribbed domes, over the mihrab and at the nave entrance.
- The three-stage square minaret crowned by a small dome.
Stylised and simplified, not survey-accurate.

## Print settings (recommended starting point)
0.4 mm nozzle, 0.16 mm layers, 3 walls, 10–15 % gyroid infill, PLA. No supports are expected. Check the slicer's overhang preview.

## Price and marketplace notes
Same as research/listings/masjid-al-haram.md: Cults3D, Thangs and MyMiniFactory $3.99; Printables $5.00; MakerWorld and Thingiverse free teaser or skip; Creality Cloud to check.

## Sources
- Architecture: Wikipedia "Great Mosque of Kairouan"; Archnet; UNESCO WHC 499.
- Visual references (research/references/great-mosque-kairouan.json): Habib M'henni 2018, CC BY 4.0 (5 views); 2012, CC BY 2.0; public-domain 3D layout drawing.

## QA checklist
- [ ] generator-report: domes 3, minaret_stages 3, bodies 1
- [ ] PASS at both sizes; test print; after publishing, run tools/add_listing.py ... --check
