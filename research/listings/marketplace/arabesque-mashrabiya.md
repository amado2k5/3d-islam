# Mashrabiya Screen Panel: marketplace description (draft, not published)

**Title:** Mashrabiya Screen Panel – 3D printable model | islam.museum

## Description
A square screen with an 8-point-star (khatam) lattice cut through, bars at least 1.6 mm, a frame and two hanging holes. Prints flat.
Original islam.museum design (not a replica), so no third-party image rights are involved.

**Fits:** 160 × 160 × 6 mm for the multicolor edition. Single-color files include the original size and a 210 mm version.

## What is in the download
- arabesque-mashrabiya-large-210.stl
- arabesque-mashrabiya-main-170.stl
- multicolour/arabesque-mashrabiya-colour-gold.stl
- multicolour/arabesque-mashrabiya-colour-walnut.stl
- multicolour/arabesque-mashrabiya-colour.3mf
- multicolour/arabesque-mashrabiya-large-210-colour-gold.stl
- multicolour/arabesque-mashrabiya-large-210-colour-walnut.stl
- multicolour/arabesque-mashrabiya-large-210-colour.3mf
- multicolour/arabesque-mashrabiya-main-170-colour-gold.stl
- multicolour/arabesque-mashrabiya-main-170-colour-walnut.stl
- multicolour/arabesque-mashrabiya-main-170-colour.3mf

## Multicolour edition (in preparation)
Per-part colour files are in the multicolour/ folder: one STL per colour with a shared origin, plus a colour 3MF per part. They rebuild each part exactly, so fits do not change. Load a part's colour STLs together as one multi-part object (or open its 3MF) and assign the filaments below. Where only horizontal colour changes are used, a single-nozzle printer can follow the listed Z heights with a filament-change pause (check the layer in the slicer preview first).
| File | Colours |
|---|---|
| original size (multicolour edition) | multi-material printer (AMS/MMU) needed: PLA Silk Gold (inlay), PLA Wood-fill Walnut (rest) |
| main (170 mm class) | multi-material printer (AMS/MMU) needed: PLA Silk Gold (inlay), PLA Wood-fill Walnut (rest) |
| large (210 mm class) | multi-material printer (AMS/MMU) needed: PLA Silk Gold (inlay), PLA Wood-fill Walnut (rest) |

The multicolour edition has passed digital checks only; it has not yet been opened in a slicer by a person or test-printed.

## Dimensions (validated files)
| Part | Size | Extents |
|---|---|---|
| model | main (170 mm class) | 170 × 170 × 6.4 mm |
| model | large (210 mm class) | 210 × 210 × 7.9 mm |

## Digital checks (automated, tools/local_repair.py)
Each file is checked for a closed (watertight) manifold mesh with consistent winding, the body count and the bed fit, and by ray-cast wall thickness against a 0.8 mm minimum (fail if over 1 % of the surface or 25 mm² is thinner).
| Part | Size | Watertight | Bodies | Surface under 0.8 mm | 1st-percentile wall |
|---|---|---|---|---|---|
| model | main (170 mm class) | yes | 1 | 0.0 % | 6.375 mm |
| model | large (210 mm class) | yes | 1 | 0.0 % | 7.875 mm |

These are digital checks only. **No physical test print has been made yet**; print settings are recommendations.

## Print settings
0.4 mm nozzle, 0.2 mm layers, 100 % infill for the thin bars, flat on the bed, no supports.

## Price
$3.99 on Cults3D, Thangs and MyMiniFactory; $5.00 on Printables (store minimum). MakerWorld and Thingiverse do not sell individual paid models. Creality Cloud: confirm fees at sign-in. See research/pricing.md.

## Licence and credits
Personal use; selling prints or files is not permitted without permission. Designed by islam.museum (parametric generator). 
