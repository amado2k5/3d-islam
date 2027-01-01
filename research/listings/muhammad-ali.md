# Mosque of Muhammad Ali, Cairo Citadel: parametric printable edition (listing notes, DRAFT)

Generator: tools/generators/muhammad_ali.py. Check with tools/local_repair.py. Website preview: tools/make_preview.py. Sale files are private.

## Validation (local_repair.py, 2027-01-01)
| Size | Extents (mm) | Under 0.8 mm | Verdict |
|---|---|---|---|
| main 170 | 90 × 170 × 128.1 | 0 % | PASS |
| large 210 | 111.2 × 210 × 158.2 | 0 % | PASS |
Single watertight body. 

## Description (truthful)
- The Ottoman-style hall with its central dome, four half-domes and corner domes.
- The two very slender pencil minarets.
- The domed courtyard with its fountain and clock tower, on the Citadel terrace.
Stylised and simplified, not survey-accurate. The minarets are about 120 mm tall at the main size: print slowly and use a brim.

## Print settings
0.4 mm nozzle, 0.16 mm layers, 3 walls, 10–15 % gyroid infill, PLA. No supports are expected. Use a brim for tall minarets.

## Price and marketplace notes
Same as research/listings/masjid-al-haram.md.

## Sources
- Architecture: Wikipedia "Mosque of Muhammad Ali"; Archnet.
- Visual references: 2026 PD Citadel view and others in research/picks-11-30.json. Note: one candidate photo shows a different mosque and was excluded.

## QA checklist
- [ ] generator-report: minarets 2, half_domes 4, bodies 1
- [ ] test print; after publishing, run tools/add_listing.py <id> <store> <url>
