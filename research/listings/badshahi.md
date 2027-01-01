# Badshahi Mosque, Lahore: parametric printable edition (listing notes, DRAFT)

Generator: tools/generators/badshahi.py. Check with tools/local_repair.py. Website preview: tools/make_preview.py. Sale files are private.

## Validation (local_repair.py, 2027-01-01)
| Size | Extents (mm) | Under 0.8 mm | Verdict |
|---|---|---|---|
| main 170 | 170 × 140.4 × 54.5 | 0 % | PASS |
| large 210 | 210 × 173.4 × 67.3 | 0 % | PASS |
Single watertight body. Fixed on the way: a tangential contact between the portal and the drum (a non-manifold edge).

## Description (truthful)
- The vast arcaded courtyard and the east gateway with steps.
- The red sandstone prayer hall with a central iwan and three white marble onion domes.
- Four tall octagonal corner minarets with solid kiosks, and four smaller minarets at the hall corners.
Stylised and simplified, not survey-accurate. Open kiosks (chhatris) are solid for printability.

## Print settings
0.4 mm nozzle, 0.16 mm layers, 3 walls, 10–15 % gyroid infill, PLA. No supports are expected. Use a brim for tall minarets.

## Price and marketplace notes
Same as research/listings/masjid-al-haram.md.

## Sources
- Architecture: Wikipedia "Badshahi Mosque"; Archnet.
- Visual references: 2024 CC BY 4.0 primary and others in research/meshy-next-batch.md.

## QA checklist
- [ ] generator-report: domes 3, corner_minarets 4, hall_minarets 4, bodies 1
- [ ] test print; after publishing, run tools/add_listing.py <id> <store> <url>
