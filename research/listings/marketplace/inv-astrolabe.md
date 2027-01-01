# Planispheric Astrolabe (working): marketplace description (draft, not published)

**Title:** Planispheric Astrolabe (working) – 3D printable kit | islam.museum

## Description
A working kit: mater with a 10° degree scale and a throne ring; a plate with the horizon, almucantars every 10°, the equator and both tropics projected stereographically for latitude 21.4° N (Makkah); a rete with the ecliptic ring and 8 star pointers; an alidade with sight vanes; and a pin (or use an M4 bolt).
Original islam.museum design after the historic astrolabe form. The projection is computed; the star pointers are decorative approximations, not a precision instrument.

**Fits:** Five flat parts, the largest 110 × 126 mm. The download includes a print plate for the rete, alidade and pin; print the mater and the plate separately on a 180 mm bed.

## What is in the download
- inv-astrolabe-alidade-native.stl
- inv-astrolabe-mater-native.stl
- inv-astrolabe-pin-native.stl
- inv-astrolabe-plate-native.stl
- inv-astrolabe-printplate-1.stl
- inv-astrolabe-rete-native.stl
- multicolour/inv-astrolabe-alidade-colour-brass.stl
- multicolour/inv-astrolabe-alidade-colour.3mf
- multicolour/inv-astrolabe-mater-colour-brass.stl
- multicolour/inv-astrolabe-mater-colour.3mf
- multicolour/inv-astrolabe-pin-colour-brass.stl
- multicolour/inv-astrolabe-pin-colour.3mf
- multicolour/inv-astrolabe-plate-colour-black.stl
- multicolour/inv-astrolabe-plate-colour-ivory.stl
- multicolour/inv-astrolabe-plate-colour.3mf
- multicolour/inv-astrolabe-rete-colour-gold.stl
- multicolour/inv-astrolabe-rete-colour.3mf

## Assembly
Stack from the back: alidade (vanes outward), mater, plate (its key tab drops into the notch under the throne so it cannot turn), rete (turns freely), then push the 4 mm pin through the 4.4 mm holes from the back. For a firmer hold, use an M4 × 12 bolt and nut instead of the printed pin. The virtual assembly check finds no interference (tools/check_kit_fits.py).

## Print plan
3 plates on a 170 mm bed (fits any 180 × 180 mm printer). Print each plate once; the parts are already laid flat in their print orientation.
| Plate | File | Parts |
|---|---|---|
| Plate 1 | inv-astrolabe-mater-native.stl | mater |
| Plate 2 | inv-astrolabe-plate-native.stl | plate |
| Plate 3 | inv-astrolabe-printplate-1.stl | rete, alidade, pin |

## Multicolour edition (in preparation)
Per-part colour files are in the multicolour/ folder: one STL per colour with a shared origin, plus a colour 3MF per part. They rebuild each part exactly, so fits do not change. Load a part's colour STLs together as one multi-part object (or open its 3MF) and assign the filaments below. Where only horizontal colour changes are used, a single-nozzle printer can follow the listed Z heights with a filament-change pause (check the layer in the slicer preview first).
| File | Colours |
|---|---|
| alidade | PLA Silk Brass only |
| mater | PLA Silk Brass only |
| pin | PLA Silk Brass only |
| plate | start PLA Matte Ivory; change to PLA Matte Black at Z = 2 mm (or AMS/MMU) |
| rete | PLA Silk Gold only |

The multicolour edition has passed digital checks only; it has not yet been opened in a slicer by a person or test-printed.

## Dimensions (validated files)
| Part | Size | Extents |
|---|---|---|
| mater | native size | 110 × 125.5 × 5.6 mm |
| plate | native size | 96 × 97.8 × 2.6 mm |
| rete | native size | 93 × 93 × 2 mm |
| alidade | native size | 100 × 12 × 11.4 mm |
| pin | native size | 9 × 9 × 13 mm |

## Digital checks (automated, tools/local_repair.py)
Each file is checked for a closed (watertight) manifold mesh with consistent winding, the body count and the bed fit, and by ray-cast wall thickness against a 0.8 mm minimum (fail if over 1 % of the surface or 25 mm² is thinner).
| Part | Size | Watertight | Bodies | Surface under 0.8 mm | 1st-percentile wall |
|---|---|---|---|---|---|
| mater | native size | yes | 1 | 0.0 % | 3.0 mm |
| plate | native size | yes | 1 | 0.11 % | 1.0 mm |
| rete | native size | yes | 1 | 0.0 % | 2.0 mm |
| alidade | native size | yes | 1 | 0.0 % | 2.4 mm |
| pin | native size | yes | 1 | 0.0 % | 2.0 mm |

These are digital checks only. **No physical test print has been made yet**; print settings are recommendations.

## Print settings
0.4 mm nozzle, 0.12–0.16 mm layers, flat, PLA. Contrasting colours for the plate and the rete help. Print the small pin upright with a 5 mm brim (small bed contact).

## Price
$3.99 on Cults3D, Thangs and MyMiniFactory; $5.00 on Printables (store minimum). MakerWorld and Thingiverse do not sell individual paid models. Creality Cloud: confirm fees at sign-in. See research/pricing.md.

## Licence and credits
Personal use; selling prints or files is not permitted without permission. Designed by islam.museum (parametric generator). 
