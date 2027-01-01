# Qibla Indicator Dial: parametric printable edition (listing notes, DRAFT)

Generator: tools/generators/inv_qibla_compass.py. Check with tools/local_repair.py. Website preview: tools/make_preview.py. Sale files are private.

## Validation (local_repair.py, 2027-01-01)
| Size | Extents (mm) | Under 0.8 mm | Verdict |
|---|---|---|---|
| dial | 90 × 90 × 9.8 | 0 % | PASS |
| bezel | 88 × 96 × 4.6 | 0.04 % (3.3 mm², within limits) | PASS |
Two watertight parts. 

## Description (truthful)
A 90 mm dial with a 20.5 mm recess for a standard 20 mm button compass (not included), raised 10° ticks and N/E/S/W letters, and a rotating bezel with a qibla pointer (0.4 mm clearance). Set the pointer to your local qibla bearing, then turn the dial until the needle points N. A sundial gnomon is not included yet.
Original islam.museum design (not a replica), so no third-party image rights are involved. 

## Assembly
Glue a standard 20 mm button compass (not included) into the centre recess. Drop the bezel over the 60 mm hub (0.8 mm clearance) so it turns. Set the pointer to your local qibla bearing, turn the dial until the needle points N, and read the pointer.

## Print settings
0.4 mm nozzle, 0.16 mm layers, flat. Glue the compass into the recess.

## Price and marketplace notes
Same as research/listings/masjid-al-haram.md.

## Sources
- Original design.

## QA checklist
- [ ] generator-report: pieces 2, all_watertight, bodies 1
- [ ] test print; after publishing, run tools/add_listing.py <id> <store> <url>
