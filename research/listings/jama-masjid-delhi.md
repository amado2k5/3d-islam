# Jama Masjid, Delhi: parametric printable edition (listing notes, DRAFT)

Generator: tools/generators/jama_masjid_delhi.py. Check with tools/local_repair.py. Website preview: tools/make_preview.py. Sale files are private.

## Validation (local_repair.py, 2027-01-01)
| Size | Extents (mm) | Under 0.8 mm | Verdict |
|---|---|---|---|
| main 170 | 170 × 155.7 × 66.5 | 0 % | PASS |
| large 210 | 210 × 192.3 × 82.1 | 0 % | PASS |
Single watertight body. Fixed on the way: sealed arch cavities behind the gateways are now filled.

## Description (truthful)
- The high plinth with stepped gateways on the north, south and east.
- The arcaded courtyard with corner pavilions.
- The prayer hall with three white onion domes.
- Two tall minarets with balconies and kiosks.
Stylised and simplified, not survey-accurate. The black marble stripes on the domes are not modelled; they can be painted.

## Print settings
0.4 mm nozzle, 0.16 mm layers, 3 walls, 10–15 % gyroid infill, PLA. No supports are expected. Use a brim for tall minarets.

## Price and marketplace notes
Same as research/listings/masjid-al-haram.md.

## Sources
- Architecture: Wikipedia "Jama Masjid, Delhi".
- Visual references: 2010 CC BY 2.0 courtyard photo and others in research/meshy-next-batch.md.

## QA checklist
- [ ] generator-report: domes 3, minarets 2, gateways 3, bodies 1
- [ ] test print; after publishing, run tools/add_listing.py <id> <store> <url>
