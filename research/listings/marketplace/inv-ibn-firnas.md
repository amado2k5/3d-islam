# Abbas ibn Firnas Glider: marketplace description (draft, not published)

**Title:** Abbas ibn Firnas Glider – 3D printable kit | islam.museum

## Description
An imaginative display piece: a 150 mm feathered wing frame with a rider silhouette, printed flat with raised feather ribs, plus a slotted stand. Ibn Firnas (Córdoba, 9th century) is reported to have attempted a flight; no drawing survives, so the shape is not historical.
Original islam.museum design (not a replica), so no third-party image rights are involved.

**Fits:** Glider (150 × 65 mm, with the stand tab) and stand print together on one plate, 150 × 115 mm.

## What is in the download
- inv-ibn-firnas-all-parts-plate.stl
- inv-ibn-firnas-glider-native.stl
- inv-ibn-firnas-stand-native.stl
- multicolour/inv-ibn-firnas-glider-colour-ivory.stl
- multicolour/inv-ibn-firnas-glider-colour-walnut.stl
- multicolour/inv-ibn-firnas-glider-colour.3mf
- multicolour/inv-ibn-firnas-stand-colour-black.stl
- multicolour/inv-ibn-firnas-stand-colour.3mf

## Assembly
Stand the glider up and push the 8 × 14 mm tab under the rider into the stand's slot (3.4 mm slot, 3 mm tab). The virtual assembly check finds no interference.

## Print plan
One plate on a 170 mm bed (fits any 180 × 180 mm printer). Print each plate once; the parts are already laid flat in their print orientation.
| Plate | File | Parts |
|---|---|---|
| Plate 1 | inv-ibn-firnas-all-parts-plate.stl | glider, stand |

## Multicolour edition (in preparation)
Per-part colour files are in the multicolour/ folder: one STL per colour with a shared origin, plus a colour 3MF per part. They rebuild each part exactly, so fits do not change. Load a part's colour STLs together as one multi-part object (or open its 3MF) and assign the filaments below. Where only horizontal colour changes are used, a single-nozzle printer can follow the listed Z heights with a filament-change pause (check the layer in the slicer preview first).
| Part | Colours |
|---|---|
| glider | start PLA Matte Ivory; change to PLA Wood-fill Walnut at Z = 3 mm (or AMS/MMU) |
| stand | PLA Matte Black only |

The multicolour edition has passed digital checks only; it has not yet been opened in a slicer by a person or test-printed.

## Dimensions (validated files)
| Part | Size | Extents |
|---|---|---|
| glider | native size | 149.8 × 65.4 × 4 mm |
| stand | native size | 44 × 44 × 32 mm |

## Digital checks (automated, tools/local_repair.py)
Each file is checked for a closed (watertight) manifold mesh with consistent winding, the body count and the bed fit, and by ray-cast wall thickness against a 0.8 mm minimum (fail if over 1 % of the surface or 25 mm² is thinner).
| Part | Size | Watertight | Bodies | Surface under 0.8 mm | 1st-percentile wall |
|---|---|---|---|---|---|
| glider | native size | yes | 1 | 0.21 % | 1.8 mm |
| stand | native size | yes | 1 | 0.0 % | 3.3 mm |

These are digital checks only. **No physical test print has been made yet**; print settings are recommendations.

## Print settings
0.4 mm nozzle, 0.2 mm layers, flat.

## Price
$3.99 on Cults3D, Thangs and MyMiniFactory; $5.00 on Printables (store minimum). MakerWorld and Thingiverse do not sell individual paid models. Creality Cloud: confirm fees at sign-in. See research/pricing.md.

## Licence and credits
Personal use; selling prints or files is not permitted without permission. Designed by islam.museum (parametric generator). 
