# Classic Egyptian Fanoos: marketplace description (draft, not published)

**Title:** Classic Egyptian Fanoos – 3D printable kit | islam.museum

## Description
Hexagonal lantern in two parts: a stepped base, a 2 mm walled chamber with a pointed-arch window in each face, a 41 mm recess for an LED tea light, and a drop-on pyramid lid with a finial and hanging ring. Use an LED tea light only.
Original islam.museum design inspired by Egyptian fanoos (not a replica).

**Fits:** Two parts: body 95 × 110 × 109 mm and lid 81 × 94 × 76 mm; each fits 180 mm beds (Bambu A1 mini and up). About 185 mm tall assembled.

## What is in the download
- fanoos-classic-body-native.stl
- fanoos-classic-lid-native.stl
- multicolour/fanoos-classic-body-colour-blue-glass.stl
- multicolour/fanoos-classic-body-colour-gold.stl
- multicolour/fanoos-classic-body-colour.3mf
- multicolour/fanoos-classic-lid-colour-gold.stl
- multicolour/fanoos-classic-lid-colour-red.stl
- multicolour/fanoos-classic-lid-colour.3mf

## Assembly
Drop the lid onto the body: its hexagonal lip sits inside the top collar (0.4 mm per side). Put an LED tea light (not a flame) in the 41 mm recess. Thread a cord through the ring to hang it.

## Print plan
2 plates on a 170 mm bed (fits any 180 × 180 mm printer). Print each plate once; the parts are already laid flat in their print orientation.
| Plate | File | Parts |
|---|---|---|
| Plate 1 | fanoos-classic-body-native.stl | body |
| Plate 2 | fanoos-classic-lid-native.stl | lid |

## Multicolour edition (in preparation)
Per-part colour files are in the multicolour/ folder: one STL per colour with a shared origin, plus a colour 3MF per part. They rebuild each part exactly, so fits do not change. Load a part's colour STLs together as one multi-part object (or open its 3MF) and assign the filaments below. Where only horizontal colour changes are used, a single-nozzle printer can follow the listed Z heights with a filament-change pause (check the layer in the slicer preview first).
| File | Colours |
|---|---|
| body | start PLA Silk Gold; change to PLA Translucent Blue at Z = 13.6 mm; change to PLA Silk Gold at Z = 105.4 mm (or AMS/MMU) |
| lid | start PLA Matte Red; change to PLA Silk Gold at Z = 46 mm (or AMS/MMU) |

The multicolour edition has passed digital checks only; it has not yet been opened in a slicer by a person or test-printed.

## Dimensions (validated files)
| Part | Size | Extents |
|---|---|---|
| body | native size | 95 × 109.7 × 109.4 mm |
| lid | native size | 81 × 93.5 × 76 mm |

## Digital checks (automated, tools/local_repair.py)
Each file is checked for a closed (watertight) manifold mesh with consistent winding, the body count and the bed fit, and by ray-cast wall thickness against a 0.8 mm minimum (fail if over 1 % of the surface or 25 mm² is thinner).
| Part | Size | Watertight | Bodies | Surface under 0.8 mm | 1st-percentile wall |
|---|---|---|---|---|---|
| body | native size | yes | 1 | 0.0 % | 1.5 mm |
| lid | native size | yes | 1 | 0.0 % | 3.233 mm |

These are digital checks only. **No physical test print has been made yet**; print settings are recommendations.

## Print settings
0.4 mm nozzle, 0.2 mm layers, 2–3 walls, PLA. Print the body upright and the lid upright; no supports expected.

## Price
$3.99 on Cults3D, Thangs and MyMiniFactory; $5.00 on Printables (store minimum). MakerWorld and Thingiverse do not sell individual paid models. Creality Cloud: confirm fees at sign-in. See research/pricing.md.

## Licence and credits
Personal use; selling prints or files is not permitted without permission. Designed by islam.museum (parametric generator). 
