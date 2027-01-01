# Celestial Globe: marketplace description (draft, not published)

**Title:** Celestial Globe – 3D printable model | islam.museum

## Description
A globe with raised equator, ecliptic (23.44°) and colure bands, and 20 bright stars as raised dots at approximate J2000 positions, on a stand with a half meridian ring. Two colours.
Stylised, after the brass celestial globes of the Islamic world; star positions are approximate.

**Fits:** Main file 150.3 × 135.3 × 170 mm fits 180 mm beds (Bambu A1 mini and up). Large file 210 × 189 × 237.5 mm needs a 220 mm+ bed with at least 240 mm build height (e.g. Bambu A1/P1S/X1, Creality K1C, Ender-3 V3 SE; not the Prusa MK4S, which is 220 mm tall).

## What is in the download
- inv-celestial-globe-large-210-colour-globe.stl
- inv-celestial-globe-large-210-colour-stand.stl
- inv-celestial-globe-large-210-colour.3mf
- inv-celestial-globe-large-210.stl
- inv-celestial-globe-main-170-colour-globe.stl
- inv-celestial-globe-main-170-colour-stand.stl
- inv-celestial-globe-main-170-colour.3mf
- inv-celestial-globe-main-170.stl
- Colours: stand, globe (per-colour STLs share one origin; load them together as one multi-part object, or open the colour 3MF).

## Dimensions (validated files)
| Part | Size | Extents |
|---|---|---|
| model | main (170 mm class) | 150.3 × 135.3 × 170 mm |
| model | large (210 mm class) | 210 × 189 × 237.5 mm |

## Digital checks (automated, tools/local_repair.py)
Each file is checked for a closed (watertight) manifold mesh with consistent winding, the body count and the bed fit, and by ray-cast wall thickness against a 0.8 mm minimum (fail if over 1 % of the surface or 25 mm² is thinner).
| Part | Size | Watertight | Bodies | Surface under 0.8 mm | 1st-percentile wall |
|---|---|---|---|---|---|
| model | main (170 mm class) | yes | 1 | 0.0 % | 3.746 mm |
| model | large (210 mm class) | yes | 1 | 0.0 % | 5.233 mm |

These are digital checks only. **No physical test print has been made yet**; print settings are recommendations.

## Print settings
0.4 mm nozzle, 0.16 mm layers, tree supports under the globe.

## Price
$3.99 on Cults3D, Thangs and MyMiniFactory; $5.00 on Printables (store minimum). MakerWorld and Thingiverse do not sell individual paid models. Creality Cloud: confirm fees at sign-in. See research/pricing.md.

## Licence and credits
Personal use; selling prints or files is not permitted without permission. Designed by islam.museum (parametric generator). 
