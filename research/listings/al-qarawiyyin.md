# Qarawiyyin Mosque, Fez: parametric printable edition (listing notes, DRAFT)

Generator: tools/generators/al_qarawiyyin.py. Check with tools/local_repair.py. Website preview: tools/make_preview.py. Sale files are private.

## Validation (local_repair.py, 2027-01-01)
| Size | Extents (mm) | Under 0.8 mm | Verdict |
|---|---|---|---|
| main 170 | 170 × 139.9 × 54.3 | 0 % | PASS |
| large 210 | 210 × 172.8 × 67.1 | 0 % | PASS |
Single watertight body; passed first time.

## Description (truthful)
- The hypostyle hall under green-tiled gabled roofs.
- The elongated courtyard with its two Saadian pavilions.
- The whitewashed square minaret with a lantern and small dome.
The outline is simplified to a rectangle; the real mosque is hemmed in by the medina.
Stylised and simplified, not survey-accurate.

## Print settings
0.4 mm nozzle, 0.16 mm layers, 3 walls, 10–15 % gyroid infill, PLA. No supports are expected. Check the slicer's overhang preview.

## Price and marketplace notes
Same as research/listings/masjid-al-haram.md: Cults3D, Thangs and MyMiniFactory $3.99; Printables $5.00; MakerWorld and Thingiverse free teaser or skip; Creality Cloud to check.

## Sources
- Architecture: Wikipedia "Al-Qarawiyyin Mosque"; Archnet.
- Visual references: public-domain 2019 courtyard photo and others in research/picks-11-30.json.

## QA checklist
- [ ] generator-report: hall_roofs 10, pavilions 2, bodies 1
- [ ] test print; after publishing, run tools/add_listing.py <id> <store> <url> --check
