# Great Mosque of al-Nuri and al-Hadba minaret, Mosul: parametric printable edition (listing notes, DRAFT)

Generator: tools/generators/al_nuri_mosul.py. Check with tools/local_repair.py. Website preview: tools/make_preview.py. Sale files are private.

## Validation (local_repair.py, 2027-01-01)
| Size | Extents (mm) | Under 0.8 mm | Verdict |
|---|---|---|---|
| main 170 | 170 × 147.3 × 106.7 | 0 % | PASS |
| large 210 | 210 × 182 × 131.8 | 0 % | PASS |
Single watertight body. 

## Description (truthful)
- The rebuilt prayer hall with a ribbed dome and the courtyard.
- The al-Hadba minaret: a square base with brick lattice panels and a cylindrical shaft with brick bands, leaning about 3° as rebuilt.
Stylised and simplified, not survey-accurate. The site was destroyed in 2017 and rebuilt by 2025. Describe it respectfully, with no political text.

## Print settings
0.4 mm nozzle, 0.16 mm layers, 3 walls, 10–15 % gyroid infill, PLA. No supports are expected. Use a brim for tall minarets.

## Price and marketplace notes
Same as research/listings/masjid-al-haram.md.

## Sources
- History and reconstruction: Wikipedia "Great Mosque of al-Nuri (Mosul)"; UNESCO "Revive the Spirit of Mosul".
- Visual references: research/references/al-nuri-mosul.json (rebuilt minaret in 2025, CC BY-SA 4.0; 1932 PD).

## QA checklist
- [ ] generator-report: minaret_lean_deg 3, bodies 1
- [ ] test print; after publishing, run tools/add_listing.py <id> <store> <url>
