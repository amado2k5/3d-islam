# Rehal Quran Stand: marketplace description (draft, not published)

**Title:** Rehal Quran Stand – 3D printable kit | islam.museum

## Description
Two identical 5 mm boards slot together at their centres (5.4 mm slots) to form the classic X-shaped rehal, for a small mushaf (about A6). Each board has a pierced 8-point star panel. A larger rehal is too long for mainstream beds.
Original islam.museum design (not a replica), so no third-party image rights are involved.

**Fits:** Each board 110 × 170 mm; one per plate on 180 mm beds.

## What is in the download
- multicolour/req-quran-stand-board-a-colour-walnut.stl
- multicolour/req-quran-stand-board-a-colour.3mf
- multicolour/req-quran-stand-board-b-colour-light-wood.stl
- multicolour/req-quran-stand-board-b-colour.3mf
- req-quran-stand-board-a-native.stl
- req-quran-stand-board-b-native.stl

## Assembly
Slide the two boards together at their slots (5.4 mm slot, 5 mm board) so they cross in an X, about 90° apart, and open them to hold a small mushaf (about A6). The virtual assembly check finds no interference.

## Print plan
2 plates on a 170 mm bed (fits any 180 × 180 mm printer). Print each plate once; the parts are already laid flat in their print orientation.
| Plate | File | Parts |
|---|---|---|
| Plate 1 | req-quran-stand-board-a-native.stl | board-a |
| Plate 2 | req-quran-stand-board-b-native.stl | board-b |

## Multicolour edition (in preparation)
Per-part colour files are in the multicolour/ folder: one STL per colour with a shared origin, plus a colour 3MF per part. They rebuild each part exactly, so fits do not change. Load a part's colour STLs together as one multi-part object (or open its 3MF) and assign the filaments below. Where only horizontal colour changes are used, a single-nozzle printer can follow the listed Z heights with a filament-change pause (check the layer in the slicer preview first).
| Part | Colours |
|---|---|
| board-a | PLA Wood-fill Walnut only |
| board-b | PLA Wood-fill Light only |

The multicolour edition has passed digital checks only; it has not yet been opened in a slicer by a person or test-printed.

## Dimensions (validated files)
| Part | Size | Extents |
|---|---|---|
| board-a | native size | 110 × 170 × 5 mm |
| board-b | native size | 110 × 170 × 5 mm |

## Digital checks (automated, tools/local_repair.py)
Each file is checked for a closed (watertight) manifold mesh with consistent winding, the body count and the bed fit, and by ray-cast wall thickness against a 0.8 mm minimum (fail if over 1 % of the surface or 25 mm² is thinner).
| Part | Size | Watertight | Bodies | Surface under 0.8 mm | 1st-percentile wall |
|---|---|---|---|---|---|
| board-a | native size | yes | 1 | 0.0 % | 5.0 mm |
| board-b | native size | yes | 1 | 0.0 % | 5.0 mm |

These are digital checks only. **No physical test print has been made yet**; print settings are recommendations.

## Print settings
0.4 mm nozzle, 0.2 mm layers, flat, 4 walls, 20 % infill, PETG or PLA.

## Price
$3.99 on Cults3D, Thangs and MyMiniFactory; $5.00 on Printables (store minimum). MakerWorld and Thingiverse do not sell individual paid models. Creality Cloud: confirm fees at sign-in. See research/pricing.md.

## Licence and credits
Personal use; selling prints or files is not permitted without permission. Designed by islam.museum (parametric generator). 
