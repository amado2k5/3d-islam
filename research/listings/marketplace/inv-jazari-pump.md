# Al-Jazari Crank Pump (moving model): marketplace description (draft, not published)

**Title:** Al-Jazari Crank Pump (moving model) – 3D printable kit | islam.museum

## Description
A simplified demonstrator of al-Jazari's twin-cylinder pump (1206): the crank wheel turns on a printed pin and two rods slide in opposed cylinders. It is a loose linkage for display, not a working water pump.
Original simplified design after al-Jazari's description; not a reconstruction.

**Fits:** All five parts on one plate, 150 × 120 mm.

## What is in the download
- inv-jazari-pump-all-parts-plate.stl
- inv-jazari-pump-base-native.stl
- inv-jazari-pump-pin-native.stl
- inv-jazari-pump-rod-a-native.stl
- inv-jazari-pump-rod-b-native.stl
- inv-jazari-pump-wheel-native.stl
- multicolour/inv-jazari-pump-base-colour-walnut.stl
- multicolour/inv-jazari-pump-base-colour.3mf
- multicolour/inv-jazari-pump-pin-colour-brass.stl
- multicolour/inv-jazari-pump-pin-colour.3mf
- multicolour/inv-jazari-pump-rod-a-colour-brass.stl
- multicolour/inv-jazari-pump-rod-a-colour.3mf
- multicolour/inv-jazari-pump-rod-b-colour-brass.stl
- multicolour/inv-jazari-pump-rod-b-colour.3mf
- multicolour/inv-jazari-pump-wheel-colour-brass.stl
- multicolour/inv-jazari-pump-wheel-colour.3mf

## Assembly
Push the printed pin through the wheel (5.3 mm bore, turns freely) into the 5.4 mm hole in the axle post. Hook each rod's eye over the wheel's crank pin and slide the other end into a cylinder. It is a loose display linkage, not a working pump.

## Print plan
One plate on a 170 mm bed (fits any 180 × 180 mm printer). Print each plate once; the parts are already laid flat in their print orientation.
| Plate | File | Parts |
|---|---|---|
| Plate 1 | inv-jazari-pump-all-parts-plate.stl | base, wheel, pin, rod-a, rod-b |

## Multicolour edition (in preparation)
Per-part colour files are in the multicolour/ folder: one STL per colour with a shared origin, plus a colour 3MF per part. They rebuild each part exactly, so fits do not change. Load a part's colour STLs together as one multi-part object (or open its 3MF) and assign the filaments below. Where only horizontal colour changes are used, a single-nozzle printer can follow the listed Z heights with a filament-change pause (check the layer in the slicer preview first).
| Part | Colours |
|---|---|
| base | PLA Wood-fill Walnut only |
| pin | PLA Silk Brass only |
| rod-a | PLA Silk Brass only |
| rod-b | PLA Silk Brass only |
| wheel | PLA Silk Brass only |

The multicolour edition has passed digital checks only; it has not yet been opened in a slicer by a person or test-printed.

## Dimensions (validated files)
| Part | Size | Extents |
|---|---|---|
| base | native size | 150 × 50 × 40 mm |
| wheel | native size | 44 × 44 × 13 mm |
| pin | native size | 10 × 10 × 26 mm |
| rod-a | native size | 67.2 × 14.4 × 4 mm |
| rod-b | native size | 67.2 × 14.4 × 4 mm |

## Digital checks (automated, tools/local_repair.py)
Each file is checked for a closed (watertight) manifold mesh with consistent winding, the body count and the bed fit, and by ray-cast wall thickness against a 0.8 mm minimum (fail if over 1 % of the surface or 25 mm² is thinner).
| Part | Size | Watertight | Bodies | Surface under 0.8 mm | 1st-percentile wall |
|---|---|---|---|---|---|
| base | native size | yes | 1 | 0.0 % | 4.0 mm |
| wheel | native size | yes | 1 | 0.0 % | 5.0 mm |
| pin | native size | yes | 1 | 0.0 % | 2.0 mm |
| rod-a | native size | yes | 1 | 0.0 % | 2.797 mm |
| rod-b | native size | yes | 1 | 0.0 % | 2.797 mm |

These are digital checks only. **No physical test print has been made yet**; print settings are recommendations.

## Print settings
0.4 mm nozzle, 0.2 mm layers. Print the base upright; the cylinders' bores may need light cleanup. Print the small pin upright with a 5 mm brim (small bed contact).

## Price
$3.99 on Cults3D, Thangs and MyMiniFactory; $5.00 on Printables (store minimum). MakerWorld and Thingiverse do not sell individual paid models. Creality Cloud: confirm fees at sign-in. See research/pricing.md.

## Licence and credits
Personal use; selling prints or files is not permitted without permission. Designed by islam.museum (parametric generator). 
