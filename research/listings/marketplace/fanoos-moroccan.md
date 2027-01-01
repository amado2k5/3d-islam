# Moroccan Pierced Lantern: marketplace description (draft, not published)

**Title:** Moroccan Pierced Lantern – 3D printable kit | islam.museum

## Description
Octagonal lantern with 168 eight-point-star piercings, an LED tea-light recess and a drop-on onion-dome lid with a hanging ring. Use an LED tea light only.
Original islam.museum design inspired by Moroccan pierced lanterns (not a replica).

**Fits:** Two parts: body 94 × 94 × 112 mm and lid 94 × 94 × 84 mm; each fits 180 mm beds. About 190 mm tall assembled.

## What is in the download
- fanoos-moroccan-body-native.stl
- fanoos-moroccan-lid-native.stl
- multicolour/fanoos-moroccan-body-colour-black.stl
- multicolour/fanoos-moroccan-body-colour-bronze.stl
- multicolour/fanoos-moroccan-body-colour.3mf
- multicolour/fanoos-moroccan-lid-colour-black.stl
- multicolour/fanoos-moroccan-lid-colour-bronze.stl
- multicolour/fanoos-moroccan-lid-colour-gold.stl
- multicolour/fanoos-moroccan-lid-colour.3mf

## Assembly
Drop the onion-dome lid onto the body (octagonal lip, 0.4 mm per side) and put an LED tea light in the 41 mm recess. LED only.

## Print plan
2 plates on a 170 mm bed (fits any 180 × 180 mm printer). Print each plate once; the parts are already laid flat in their print orientation.
| Plate | File | Parts |
|---|---|---|
| Plate 1 | fanoos-moroccan-lid-native.stl | lid |
| Plate 2 | fanoos-moroccan-body-native.stl | body |

## Multicolour edition (in preparation)
Per-part colour files are in the multicolour/ folder: one STL per colour with a shared origin, plus a colour 3MF per part. They rebuild each part exactly, so fits do not change. Load a part's colour STLs together as one multi-part object (or open its 3MF) and assign the filaments below. Where only horizontal colour changes are used, a single-nozzle printer can follow the listed Z heights with a filament-change pause (check the layer in the slicer preview first).
| Part | Colours |
|---|---|
| body | start PLA Matte Black; change to PLA Silk Bronze at Z = 7.8 mm (or AMS/MMU) |
| lid | start PLA Matte Black; change to PLA Silk Bronze at Z = 5.8 mm; change to PLA Silk Gold at Z = 68 mm (or AMS/MMU) |

The multicolour edition has passed digital checks only; it has not yet been opened in a slicer by a person or test-printed.

## Dimensions (validated files)
| Part | Size | Extents |
|---|---|---|
| body | native size | 94 × 94 × 111.8 mm |
| lid | native size | 94.1 × 94.1 × 84 mm |

## Digital checks (automated, tools/local_repair.py)
Each file is checked for a closed (watertight) manifold mesh with consistent winding, the body count and the bed fit, and by ray-cast wall thickness against a 0.8 mm minimum (fail if over 1 % of the surface or 25 mm² is thinner).
| Part | Size | Watertight | Bodies | Surface under 0.8 mm | 1st-percentile wall |
|---|---|---|---|---|---|
| body | native size | yes | 1 | 0.0 % | 2.0 mm |
| lid | native size | yes | 1 | 0.0 % | 3.0 mm |

These are digital checks only. **No physical test print has been made yet**; print settings are recommendations.

## Print settings
0.4 mm nozzle, 0.2 mm layers, PLA. Star holes are small enough to bridge; no supports expected.

## Price
$3.99 on Cults3D, Thangs and MyMiniFactory; $5.00 on Printables (store minimum). MakerWorld and Thingiverse do not sell individual paid models. Creality Cloud: confirm fees at sign-in. See research/pricing.md.

## Licence and credits
Personal use; selling prints or files is not permitted without permission. Designed by islam.museum (parametric generator). 
