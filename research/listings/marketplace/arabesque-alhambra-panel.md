# Alhambra Arabesque Panel: marketplace description (draft, not published)

**Title:** Alhambra Arabesque Panel – 3D printable model | islam.museum

## Description
160 × 160 × 8 mm wall panel: 4 mm back plate with a raised interlaced 8-fold star-and-cross pattern, bands at least 2 mm wide, two keyhole hangers. Colour change at 4 mm for two colours.
Original arrangement inspired by Alhambra zellige and stucco geometry, not a copy of a specific panel.

**Fits:** Main file 160 × 160 × 8 mm fits 180 mm beds (Bambu A1 mini and up). Large file 210 × 210 × 10.5 mm fits 220 mm+ beds.

## What is in the download
- arabesque-alhambra-panel-large-210.stl
- arabesque-alhambra-panel-main-170.stl
- multicolour/arabesque-alhambra-panel-colour-sand.stl
- multicolour/arabesque-alhambra-panel-colour-teal.stl
- multicolour/arabesque-alhambra-panel-colour.3mf

## Multicolour edition (in preparation)
Per-part colour files are in the multicolour/ folder: one STL per colour with a shared origin, plus a colour 3MF per part. They rebuild each part exactly, so fits do not change. Load a part's colour STLs together as one multi-part object (or open its 3MF) and assign the filaments below. Where only horizontal colour changes are used, a single-nozzle printer can follow the listed Z heights with a filament-change pause (check the layer in the slicer preview first).
| Part | Colours |
|---|---|
| model | start PLA Matte Sand; change to PLA Matte Teal at Z = 4 mm (or AMS/MMU) |

The multicolour edition has passed digital checks only; it has not yet been opened in a slicer by a person or test-printed.

## Dimensions (validated files)
| Part | Size | Extents |
|---|---|---|
| model | main (170 mm class) | 170 × 170 × 8.5 mm |
| model | large (210 mm class) | 210 × 210 × 10.5 mm |

## Digital checks (automated, tools/local_repair.py)
Each file is checked for a closed (watertight) manifold mesh with consistent winding, the body count and the bed fit, and by ray-cast wall thickness against a 0.8 mm minimum (fail if over 1 % of the surface or 25 mm² is thinner).
| Part | Size | Watertight | Bodies | Surface under 0.8 mm | 1st-percentile wall |
|---|---|---|---|---|---|
| model | main (170 mm class) | yes | 1 | 0.0 % | 2.337 mm |
| model | large (210 mm class) | yes | 1 | 0.0 % | 2.887 mm |

These are digital checks only. **No physical test print has been made yet**; print settings are recommendations.

## Print settings
0.4 mm nozzle, 0.2 mm layers, flat, optional colour change at 4 mm.

## Price
$3.99 on Cults3D, Thangs and MyMiniFactory; $5.00 on Printables (store minimum). MakerWorld and Thingiverse do not sell individual paid models. Creality Cloud: confirm fees at sign-in. See research/pricing.md.

## Licence and credits
Personal use; selling prints or files is not permitted without permission. Designed by islam.museum (parametric generator). 
