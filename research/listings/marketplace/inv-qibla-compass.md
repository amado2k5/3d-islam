# Qibla Indicator Dial: marketplace description (draft, not published)

**Title:** Qibla Indicator Dial – 3D printable kit | islam.museum

## Description
A 90 mm dial with a 20.5 mm recess for a standard 20 mm button compass (not included), raised 10° ticks and N/E/S/W letters, and a rotating bezel with a qibla pointer (0.4 mm clearance). Set the pointer to your local qibla bearing, then turn the dial until the needle points N. A sundial gnomon is not included yet.
Original islam.museum design (not a replica), so no third-party image rights are involved.

**Fits:** Dial 90 × 90 mm and bezel 88 × 96 mm, both fit 180 mm beds.

## What is in the download
- inv-qibla-compass-bezel-native.stl
- inv-qibla-compass-dial-native.stl
- multicolour/inv-qibla-compass-bezel-colour-black.stl
- multicolour/inv-qibla-compass-bezel-colour-gold.stl
- multicolour/inv-qibla-compass-bezel-colour.3mf
- multicolour/inv-qibla-compass-dial-colour-black.stl
- multicolour/inv-qibla-compass-dial-colour-ivory.stl
- multicolour/inv-qibla-compass-dial-colour.3mf

## Assembly
Glue a standard 20 mm button compass (not included) into the centre recess. Drop the bezel over the 60 mm hub (0.8 mm clearance) so it turns. Set the pointer to your local qibla bearing, turn the dial until the needle points N, and read the pointer.

## Print plan
2 plates on a 170 mm bed (fits any 180 × 180 mm printer). Print each plate once; the parts are already laid flat in their print orientation.
| Plate | File | Parts |
|---|---|---|
| Plate 1 | inv-qibla-compass-bezel-native.stl | bezel |
| Plate 2 | inv-qibla-compass-dial-native.stl | dial |

## Multicolour edition (in preparation)
Per-part colour files are in the multicolour/ folder: one STL per colour with a shared origin, plus a colour 3MF per part. They rebuild each part exactly, so fits do not change. Load a part's colour STLs together as one multi-part object (or open its 3MF) and assign the filaments below. Where only horizontal colour changes are used, a single-nozzle printer can follow the listed Z heights with a filament-change pause (check the layer in the slicer preview first).
| Part | Colours |
|---|---|
| bezel | start PLA Silk Gold; change to PLA Matte Black at Z = 3.6 mm (or AMS/MMU) |
| dial | start PLA Matte Ivory; change to PLA Matte Black at Z = 9 mm (or AMS/MMU) |

The multicolour edition has passed digital checks only; it has not yet been opened in a slicer by a person or test-printed.

## Dimensions (validated files)
| Part | Size | Extents |
|---|---|---|
| dial | native size | 90 × 90 × 9.8 mm |
| bezel | native size | 88 × 96 × 4.6 mm |

## Digital checks (automated, tools/local_repair.py)
Each file is checked for a closed (watertight) manifold mesh with consistent winding, the body count and the bed fit, and by ray-cast wall thickness against a 0.8 mm minimum (fail if over 1 % of the surface or 25 mm² is thinner).
| Part | Size | Watertight | Bodies | Surface under 0.8 mm | 1st-percentile wall |
|---|---|---|---|---|---|
| dial | native size | yes | 1 | 0.01 % | 1.2 mm |
| bezel | native size | yes | 1 | 0.04 % | 3.6 mm |

These are digital checks only. **No physical test print has been made yet**; print settings are recommendations.

## Print settings
0.4 mm nozzle, 0.16 mm layers, flat. Glue the compass into the recess.

## Price
$3.99 on Cults3D, Thangs and MyMiniFactory; $5.00 on Printables (store minimum). MakerWorld and Thingiverse do not sell individual paid models. Creality Cloud: confirm fees at sign-in. See research/pricing.md.

## Licence and credits
Personal use; selling prints or files is not permitted without permission. Designed by islam.museum (parametric generator). 
