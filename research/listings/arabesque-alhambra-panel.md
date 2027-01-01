# Alhambra-inspired Geometric Panel: parametric printable edition (listing notes, DRAFT)

Generator: tools/generators/arabesque_alhambra_panel.py. Check with tools/local_repair.py. Website preview: tools/make_preview.py. Sale files are private.

## Validation (local_repair.py, 2027-01-01)
| Size | Extents (mm) | Under 0.8 mm | Verdict |
|---|---|---|---|
| main 170 | 170 × 170 × 8.5 | 0 % | PASS |
| large 210 | 210 × 210 × 10.5 | 0 % | PASS |
Single watertight body. 

## Description (truthful)
160 × 160 × 8 mm wall panel (original size; single-colour files are also scaled to 170 mm and 210 mm): 4 mm back plate with a raised interlaced 8-fold star-and-cross pattern, bands at least 2 mm wide, two keyhole hangers. Two colours with one filament change where the pattern starts: 4 mm at the original size, 4.25 mm on the 170 mm file, 5.25 mm on the 210 mm file.
Original arrangement inspired by Alhambra zellige and stucco geometry, not a copy of a specific panel. 

## Print settings
0.4 mm nozzle, 0.25 mm first layer + 0.2 mm layers, flat. Optional filament change at layer 22 (Z 4.45 mm) on the main file or layer 27 (Z 5.45 mm) on the large file (slicer-tested in PrusaSlicer 2.8.1; these settings put the colour split exactly on a layer boundary).

## Price and marketplace notes
Same as research/listings/masjid-al-haram.md.

## Sources
- Original design.

## QA checklist
- [ ] generator-report: bodies 1, watertight, bodies 1
- [ ] test print; after publishing, run tools/add_listing.py <id> <store> <url>
