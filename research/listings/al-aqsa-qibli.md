# Al-Aqsa Mosque (al-Qibli): parametric printable edition (listing notes, DRAFT)

Generator: tools/generators/al_aqsa_qibli.py. Validate with tools/local_repair.py. Sale files are private.

## Validation (local_repair.py, run 2026-12-31)
| Size | Extents (mm) | Under 0.8 mm | Under 1.2 mm | Verdict |
|---|---|---|---|---|
| main 170 | 123.5 × 170 × 61.5 | 0 % | 0 % | PASS |
| large 210 | 152.6 × 210 × 76.0 | 0 % | 0 % | PASS |
Single watertight body, 6,908 triangles.
Fixes made on the way: the gable roofs were misplaced (a placement bug in the shared library, now fixed); the eaves overhung by 0.6 mm; the dome had a lip over its drum.

## Description (truthful)
The al-Qibli congregational mosque of al-Masjid al-Aqsa:
- a long hypostyle hall with a raised, gabled central nave and lower gabled aisles;
- clerestory and side arcades;
- the grey lead dome on a drum over the south end in front of the mihrab;
- the seven-arch north portico, with its larger central arch under a gable.
The compound's minarets stand apart from this building and are not included.
Stylised, not survey-accurate. Colours: platform sand, stone cream, roofs and dome grey.

## Print settings (recommended starting point)
0.4 mm nozzle, 0.16 mm layers, 3 walls, 10–15 % gyroid infill, PLA. No supports are expected. Check the slicer's overhang preview.

## Price and marketplace notes
Same as research/listings/masjid-al-haram.md: Cults3D, Thangs and MyMiniFactory $3.99; Printables $5.00; MakerWorld and Thingiverse free teaser or skip; Creality Cloud to check.

## Sensitivity
A sacred site in a contested city. Use a neutral title and the location "Jerusalem". No political text. Use our own renders only.

## Sources
- Architecture: Wikipedia "Al-Aqsa Mosque" (about 80 × 55 m hall, nave and aisles, lead dome, seven-arch portico); Archnet.
- Visual references: Godot13, 2013, CC BY-SA 4.0; Gary Todd, 2018, CC0. Both on Wikimedia Commons.

## QA checklist
- [ ] generator-report: portico_arches 7, domes 1, bodies 1
- [ ] PASS at both sizes; test print
