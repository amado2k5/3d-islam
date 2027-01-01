# Al-Jazari Crank Pump (simplified moving model): parametric printable edition (listing notes, DRAFT)

Generator: tools/generators/inv_jazari_pump.py. Check with tools/local_repair.py. Website preview: tools/make_preview.py. Sale files are private.

## Validation (local_repair.py, 2027-01-01)
| Size | Extents (mm) | Under 0.8 mm | Verdict |
|---|---|---|---|
| base | 150 × 50 × 40 | 0 % | PASS |
| wheel | 44 × 44 × 13 | 0 % | PASS |
| pin | 10 × 10 × 26 | 0 % | PASS |
| rods (2) | 67 × 14 × 4 | 0 % | PASS |
Five watertight parts. Thickened the rod eyes (they were 0.6 mm rings).

## Description (truthful)
A simplified demonstrator of al-Jazari's twin-cylinder pump (1206): the crank wheel turns on a printed pin and two rods slide in opposed cylinders. It is a loose linkage for display, not a working water pump.
Original simplified design after al-Jazari's description; not a reconstruction. 

## Assembly
Push the printed pin through the wheel (5.3 mm bore, turns freely) into the 5.4 mm hole in the axle post. Hook each rod's eye over the wheel's crank pin and slide the other end into a cylinder. It is a loose display linkage, not a working pump.

## Print settings
0.4 mm nozzle, 0.2 mm layers. Print the base upright; the cylinders' bores may need light cleanup.

## Price and marketplace notes
Same as research/listings/masjid-al-haram.md.

## Sources
- al-Jazari, Book of Knowledge of Ingenious Mechanical Devices (1206), general description.

## QA checklist
- [ ] generator-report: pieces 5, all_watertight, bodies 1
- [ ] test print; after publishing, run tools/add_listing.py <id> <store> <url>
