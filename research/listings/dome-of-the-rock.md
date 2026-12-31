# Dome of the Rock (Qubbat al-Sakhra): parametric printable edition (listing notes, DRAFT)

Generator: tools/generators/dome_of_the_rock.py. Validate with tools/local_repair.py. Sale files are private.

## Validation (local_repair.py, run 2026-12-31)
| Size | Extents (mm) | Under 0.8 mm | Under 1.2 mm | Verdict |
|---|---|---|---|---|
| main 170 | 170 × 170 × 117.2 | 0 % | 0 % | PASS |
| large 210 | 210 × 210 × 144.8 | 0 % | 0 % | PASS |
Single watertight body, 8,874 triangles.
Fixes made on the way: door cutters left 0.3 mm slivers inside the porches; the roof ring had a lip at the drum; cut windows on the curved drum left knife edges, so they were replaced with 16 pilaster-framed bays.

## Description (truthful)
An octagonal building on a stepped platform:
- blue tiled walls with blind arcades and a parapet;
- four porches facing north, east, south and west;
- a sloped roof ring rising to a drum with 16 window bays;
- a gilded, slightly pointed dome with a crescent-style finial.
Stylised, not survey-accurate. Colours: platform sand, walls blue, roof grey, dome gold.

## Print settings (recommended starting point)
0.4 mm nozzle, 0.16 mm layers, 3 walls, 10–15 % gyroid infill, PLA. No supports are expected. Check the slicer's overhang preview.

## Price and marketplace notes
Same as research/listings/masjid-al-haram.md: Cults3D, Thangs and MyMiniFactory $3.99; Printables $5.00; MakerWorld and Thingiverse free teaser or skip; Creality Cloud to check.

## Sensitivity
A sacred site in a contested city. Use a neutral title and the location "Jerusalem". No political text. Use our own renders only.

## Sources
- Architecture (octagon of about 20.6 m sides, 4 entrances, 16-window drum, dome about 20 m across): Wikipedia "Dome of the Rock"; Archnet.
- Visual reference: Gary Todd, 2018, CC0, Wikimedia Commons.

## QA checklist
- [ ] generator-report: octagon_faces 8, porches 4, drum_windows 16, bodies 1
- [ ] PASS at both sizes; test print
