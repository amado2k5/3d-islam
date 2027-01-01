# Mashrabiya Screen Panel: parametric printable edition (listing notes, DRAFT)

Generator: tools/generators/arabesque_mashrabiya.py. Check with tools/local_repair.py. Website preview: tools/make_preview.py. Sale files are private.

## Validation (local_repair.py, 2027-01-01)
| Size | Extents (mm) | Under 0.8 mm | Verdict |
|---|---|---|---|
| main 170 | 170 × 170 × 6.4 | 0 % | PASS |
| large 210 | 210 × 210 × 7.9 | 0 % | PASS |
Single watertight body. 

## Description (truthful)
A square screen with an 8-point-star (khatam) lattice cut through, bars at least 1.6 mm, a frame and two hanging holes. Prints flat.
Original islam.museum design (not a replica), so no third-party image rights are involved. 

## Print settings
0.4 mm nozzle, 0.2 mm layers, 100 % infill for the thin bars, flat on the bed, no supports.

## Price and marketplace notes
Same as research/listings/masjid-al-haram.md.

## Sources
- Inspired by Cairene and Gulf mashrabiya lattice screens (general tradition, no specific copyrighted source).

## QA checklist
- [ ] generator-report: min_bar_mm 1.6, bodies 1
- [ ] test print; after publishing, run tools/add_listing.py <id> <store> <url>
