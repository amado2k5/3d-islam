# Quba Mosque: marketplace description (draft, not published)

**Title:** Quba Mosque – 3D printable model | islam.museum

## Description
A stylised, printable model of Quba Mosque as rebuilt by Abdel-Wahed El-Wakil in 1986:
- a raised prayer hall on an arcaded ground storey, around an open courtyard;
- six large domes over the qibla hall;
- two-bay porticoes on the east and west and a one-bay portico on the north, plus the women's area, giving 56 domes in all;
- a crenellated white parapet;
- four corner minarets with square bases, octagonal shafts, round upper stages and silver caps.

**Fits:** Main file 110 × 170 × 63.4 mm fits 180 mm beds (Bambu A1 mini and up). Large file 135.9 × 210 × 78.3 mm fits 220 mm+ beds.

## What is in the download
- quba-mosque-large-210-colour-base.stl
- quba-mosque-large-210-colour-building.stl
- quba-mosque-large-210-colour-metal.stl
- quba-mosque-large-210-colour.3mf
- quba-mosque-large-210.stl
- quba-mosque-main-170-colour-base.stl
- quba-mosque-main-170-colour-building.stl
- quba-mosque-main-170-colour-metal.stl
- quba-mosque-main-170-colour.3mf
- quba-mosque-main-170.stl
- Colours: metal, base, building (per-colour STLs share one origin; load them together as one multi-part object, or open the colour 3MF).

## Dimensions (validated files)
| Part | Size | Extents |
|---|---|---|
| model | main (170 mm class) | 110 × 170 × 63.3 mm |
| model | large (210 mm class) | 135.9 × 210 × 78.3 mm |

## Digital checks (automated, tools/local_repair.py)
Each file is checked for a closed (watertight) manifold mesh with consistent winding, the body count and the bed fit, and by ray-cast wall thickness against a 0.8 mm minimum (fail if over 1 % of the surface or 25 mm² is thinner).
| Part | Size | Watertight | Bodies | Surface under 0.8 mm | 1st-percentile wall |
|---|---|---|---|---|---|
| model | main (170 mm class) | yes | 1 | 0.01 % | 1.6 mm |
| model | large (210 mm class) | yes | 1 | 0.01 % | 1.976 mm |

These are digital checks only. **No physical test print has been made yet**; print settings are recommendations.

## Print settings
- Layer height 0.16 mm (0.12 mm for crisper finials). Nozzle 0.4 mm. 3 walls, 5 top / 4 bottom layers, 10–15 % gyroid infill.
- No supports: domes sit on flat roofs, balconies overhang 0.8 mm over a corbel step, and minaret collars are 1.2 mm thick.
- PLA or PLA+. An optional 3 mm brim helps.
- Single colour: print the merged STL. Multi-colour (AMS/MMU/CFS): use the 3MF, whose colour bodies do not overlap.

## Price
$3.99 on Cults3D, Thangs and MyMiniFactory; $5.00 on Printables (store minimum). MakerWorld and Thingiverse do not sell individual paid models. Creality Cloud: confirm fees at sign-in. See research/pricing.md.

## Licence and credits
Personal use; selling prints or files is not permitted without permission. Designed by islam.museum (parametric generator). 
