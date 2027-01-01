# Planispheric Astrolabe (working kit, 21.4° N): parametric printable edition (listing notes, DRAFT)

Generator: tools/generators/inv_astrolabe.py. Check with tools/local_repair.py. Website preview: tools/make_preview.py. Sale files are private.

## Validation (local_repair.py, 2027-01-01)
| Size | Extents (mm) | Under 0.8 mm | Verdict |
|---|---|---|---|
| mater | 110 × 125.5 × 5.6 | 0 % | PASS |
| plate (tympan, with key tab) | 96 × 97.8 × 2.6 | 0 % | PASS |
| rete | 93 × 93 × 2.0 | 0 % | PASS |
| alidade | 100 × 12 × 11.4 | 0 % | PASS |
| pin | 9 × 9 × 13 | 0 % | PASS |
Five watertight parts (native size). Plate lines are raised (1.0 mm) rather than engraved, and the star-pointer tips are rounded.

## Description (truthful)
A working kit: mater with a 10° degree scale and a throne ring; a plate with the horizon, almucantars every 10°, the equator and both tropics projected stereographically for latitude 21.4° N (Makkah); a rete with the ecliptic ring and 8 star pointers; an alidade with sight vanes; and a pin (or use an M4 bolt).
Original islam.museum design after the historic astrolabe form. The projection is computed; the star pointers are decorative approximations, not a precision instrument. 

## Assembly
Stack from the back: alidade (vanes outward), mater, plate (its key tab drops into the notch under the throne so it cannot turn), rete (turns freely), then push the 4 mm pin through the 4.4 mm holes from the back. For a firmer hold, use an M4 × 12 bolt and nut instead of the printed pin. The virtual assembly check finds no interference (tools/check_kit_fits.py).

## Print settings
0.4 mm nozzle, 0.12–0.16 mm layers, flat, PLA. Contrasting colours for the plate and the rete help.

## Price and marketplace notes
Same as research/listings/masjid-al-haram.md.

## Sources
- Stereographic projection formulas (standard astrolabe construction); original design.

## QA checklist
- [ ] generator-report: pieces 5, all_watertight, bodies 1
- [ ] test print; after publishing, run tools/add_listing.py <id> <store> <url>
