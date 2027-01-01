# Armillary Sphere: marketplace description (draft, not published)

**Title:** Armillary Sphere – 3D printable model | islam.museum

## Description
Meridian and horizon rings with equator and ecliptic rings tilted for latitude 21.4° N, a polar axis and a central earth, on a stand. Two colours.
Stylised, after the armillary spheres of the Maragha and Samarkand observatories. The rings do not move.

**Fits:** Main file 141.7 × 141.7 × 170 mm fits 180 mm beds (Bambu A1 mini and up). Large file 200 × 200 × 240 mm needs a 220 mm+ bed with at least 240 mm build height (e.g. Bambu A1/P1S/X1, Creality K1C, Ender-3 V3 SE; not the Prusa MK4S, which is 220 mm tall).

## What is in the download
- inv-armillary-large-210-colour-rings.stl
- inv-armillary-large-210-colour-stand.stl
- inv-armillary-large-210-colour.3mf
- inv-armillary-large-210.stl
- inv-armillary-main-170-colour-rings.stl
- inv-armillary-main-170-colour-stand.stl
- inv-armillary-main-170-colour.3mf
- inv-armillary-main-170.stl
- Colours: rings, stand (per-colour STLs share one origin; load them together as one multi-part object, or open the colour 3MF).

## Dimensions (validated files)
| Part | Size | Extents |
|---|---|---|
| model | main (170 mm class) | 141.7 × 141.7 × 170 mm |
| model | large (210 mm class) | 200 × 200 × 240 mm |

## Digital checks (automated, tools/local_repair.py)
Each file is checked for a closed (watertight) manifold mesh with consistent winding, the body count and the bed fit, and by ray-cast wall thickness against a 0.8 mm minimum (fail if over 1 % of the surface or 25 mm² is thinner).
| Part | Size | Watertight | Bodies | Surface under 0.8 mm | 1st-percentile wall |
|---|---|---|---|---|---|
| model | main (170 mm class) | yes | 1 | 0.0 % | 4.25 mm |
| model | large (210 mm class) | yes | 1 | 0.0 % | 6.0 mm |

These are digital checks only. **No physical test print has been made yet**; print settings are recommendations.

## Print settings
0.4 mm nozzle, 0.16 mm layers, upright with tree supports.

## Price
$3.99 on Cults3D, Thangs and MyMiniFactory; $5.00 on Printables (store minimum). MakerWorld and Thingiverse do not sell individual paid models. Creality Cloud: confirm fees at sign-in. See research/pricing.md.

## Licence and credits
Personal use; selling prints or files is not permitted without permission. Designed by islam.museum (parametric generator). 
