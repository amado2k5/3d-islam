# Mosque-Cathedral of Córdoba: parametric printable edition (listing notes, DRAFT)

Generator: tools/generators/cordoba.py. Check with tools/local_repair.py. Website preview: tools/make_preview.py. Sale files are private.

## Validation (local_repair.py, 2027-01-01)
| Size | Extents (mm) | Under 0.8 mm | Verdict |
|---|---|---|---|
| main 170 | 130.8 × 170 × 53.1 | 0.01 % (6.4 mm²) | PASS |
| large 210 | 161.5 × 210 × 65.6 | 0.01 % (9.7 mm²) | PASS |
Single watertight body; passed first time.

## Description (truthful)
- The walled enclosure with buttresses and stepped merlons.
- The Courtyard of the Orange Trees.
- The 19 parallel gabled roofs over the hypostyle hall.
- The Renaissance cathedral rising in the middle, with its lantern dome.
- The bell tower that encases the former minaret.
Stylised and simplified, not survey-accurate. The building is a functioning cathedral and a World Heritage site. Use the neutral title "Mosque-Cathedral of Córdoba".

## Print settings
0.4 mm nozzle, 0.16 mm layers, 3 walls, 10–15 % gyroid infill, PLA. No supports are expected. Check the slicer's overhang preview.

## Price and marketplace notes
Same as research/listings/masjid-al-haram.md: Cults3D, Thangs and MyMiniFactory $3.99; Printables $5.00; MakerWorld and Thingiverse free teaser or skip; Creality Cloud to check.

## Sources
- Architecture: Wikipedia "Mosque–Cathedral of Córdoba"; UNESCO WHC 313.
- Visual reference: CEphoto 2010, CC BY-SA 3.0 (research/references/cordoba.json).

## QA checklist
- [ ] generator-report: hall_roofs 19, tower_stages 4, bodies 1
- [ ] test print; after publishing, run tools/add_listing.py <id> <store> <url> --check
