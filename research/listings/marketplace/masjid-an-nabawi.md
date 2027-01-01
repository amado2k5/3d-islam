# Al-Masjid an-Nabawi: marketplace description (draft, not published)

**Title:** Al-Masjid an-Nabawi – 3D printable model | islam.museum

## Description
A stylised, printable tribute to the Prophet's Mosque:
- the Green Dome over the Prophet's chamber at the south-east of the old block, with a gold finial, and the silver dome near the mihrab;
- the two open courtyards of the Ottoman and first Saudi block;
- the King Fahd expansion wrapping the old block on the west, north and east, with arcaded facades and its 27 sliding domes on square bases;
- all 10 minarets: six of the Fahd era (four at the corners and two at the King Fahd Gate) and four older ones.
Vertical scale is raised ×1.5 for the roofs so the details read. Minaret and dome positions are stylised.

**Fits:** Main file 114 × 170 × 47.5 mm fits 180 mm beds (Bambu A1 mini and up). Large file 140.8 × 210 × 58.7 mm fits 220 mm+ beds.

## What is in the download
- masjid-an-nabawi-large-210-colour-base.stl
- masjid-an-nabawi-large-210-colour-building.stl
- masjid-an-nabawi-large-210-colour-green.stl
- masjid-an-nabawi-large-210-colour-metal.stl
- masjid-an-nabawi-large-210-colour.3mf
- masjid-an-nabawi-large-210.stl
- masjid-an-nabawi-main-170-colour-base.stl
- masjid-an-nabawi-main-170-colour-building.stl
- masjid-an-nabawi-main-170-colour-green.stl
- masjid-an-nabawi-main-170-colour-metal.stl
- masjid-an-nabawi-main-170-colour.3mf
- masjid-an-nabawi-main-170.stl
- Colours: metal, green, base, building (per-colour STLs share one origin; load them together as one multi-part object, or open the colour 3MF).

## Dimensions (validated files)
| Part | Size | Extents |
|---|---|---|
| model | main (170 mm class) | 114 × 170 × 47.5 mm |
| model | large (210 mm class) | 140.8 × 210 × 58.7 mm |

## Digital checks (automated, tools/local_repair.py)
Each file is checked for a closed (watertight) manifold mesh with consistent winding, the body count and the bed fit, and by ray-cast wall thickness against a 0.8 mm minimum (fail if over 1 % of the surface or 25 mm² is thinner).
| Part | Size | Watertight | Bodies | Surface under 0.8 mm | 1st-percentile wall |
|---|---|---|---|---|---|
| model | main (170 mm class) | yes | 1 | 0.0 % | 1.4 mm |
| model | large (210 mm class) | yes | 1 | 0.0 % | 1.729 mm |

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
