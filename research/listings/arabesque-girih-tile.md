# Girih Tile Set (5 classical shapes): parametric printable edition (listing notes, DRAFT)

Generator: tools/generators/arabesque_girih_tile.py. Check with tools/local_repair.py. Website preview: tools/make_preview.py. Sale files are private.

## Validation (local_repair.py, 2027-01-01)
| Size | Extents (mm) | Under 0.8 mm | Verdict |
|---|---|---|---|
| native (set of 5 on one plate) | 155.7 × 147.3 × 5.2 | 0 % | PASS |
Five separate watertight pieces (decagon, pentagon, rhombus, bowtie and hexagon), each with a 30 mm edge. Fixed on the way: knife-edge tile corners were rounded and strap slivers removed.

## Description (truthful)
The five girih tiles with raised strapwork lines (1.8 mm wide, 1.2 mm high) that continue across tiles when they are placed edge to edge. Print several sets to tile a larger pattern. Corners have a 0.5 mm radius.
Original islam.museum design (not a replica), so no third-party image rights are involved. 

## Print settings
0.4 mm nozzle, 0.2 mm layers; optional colour change at 4.0 mm for the strapwork.

## Price and marketplace notes
Same as research/listings/masjid-al-haram.md.

## Sources
- The girih tile system (decagon, pentagon, bowtie, rhombus, hexagon) as described by Lu & Steinhardt, Science 315 (2007); the geometry is in the public domain.

## QA checklist
- [ ] generator-report: pieces 5, all_watertight, bodies 1
- [ ] test print; after publishing, run tools/add_listing.py <id> <store> <url>
