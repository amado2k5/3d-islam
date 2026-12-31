# Masjid al-Haram: two-edition print package (listing copy, DRAFT, not published)

Status: the print package is complete (owner confirmed 2026-12-31). Do not publish until the owner confirms each marketplace.
Sale files are private and never committed. Add live URLs only with tools/add_listing.py.

## The two editions (facts as validated)
| Edition | Sizes (mm) | Body | Validation |
|---|---|---|---|
| Detailed (owner's parametric edition) | 170 × 145 × 61.8 and 210 × 179.12 × 76.34 | single body, 42,178 triangles, 13 minarets, 36 courtyard domes | local_repair.py: watertight, 0 sampled walls under 0.8 mm at both sizes |
| Colour (tools/generators/masjid_al_haram.py) | 165 × 165 × 42.6 and 198 × 198 × 51.1 | 4 non-overlapping colour bodies plus a merged STL, 13 minarets | generator report: watertight at both sizes |

## Title
Masjid al-Haram, Makkah: 13-minaret architectural model, detailed and 4-colour editions (fits 180 mm beds)

## Short description
Two printable editions of the Grand Mosque. A detailed single-body model and a 4-colour model with the Ka'ba and gold band, each in two sizes.

## Description
A stylised architectural tribute to Masjid al-Haram for home 3D printers. The package has two editions:

**Detailed edition** (single colour, 170 mm and 210 mm): one solid body with all 13 minarets and 36 courtyard domes. Suited to a single filament, or to painting.

**Colour edition** (4 colours, 165 mm and 198 mm):
- the Ka'ba in black with its gold band and door, plus the Hijr Isma'il;
- the white mataf and arcade ring;
- the Saudi expansions and the Mas'a gallery;
- the King Abdullah northern expansion with roof domes;
- 13 minarets with gold finials.
It comes as a ready 3MF with colour bodies that do not overlap (for AMS, MMU or CFS), plus an STL per colour and a merged STL.

Both editions are stylised and not to scale. Minaret positions are simplified for clarity. All files were checked to be watertight, and the detailed edition was checked for walls under 0.8 mm.

## Files
| File | Size | Fits |
|---|---|---|
| detailed-170 STL + 3MF | 170 × 145 × 61.8 mm | 180 mm beds (Bambu A1 mini) and up |
| detailed-210 STL + 3MF | 210 × 179.1 × 76.3 mm | 220 mm+ beds (A1, P1S, X1C, K1C, Ender-3 V3, MK4) |
| colour-165 3MF + per-colour STLs + merged STL | 165 × 165 × 42.6 mm | 180 mm beds and up |
| colour-198 3MF + per-colour STLs + merged STL | 198 × 198 × 51.1 mm | 220 mm+ beds |

## Print settings (recommended starting point; confirm in your slicer)
- 0.4 mm nozzle; 0.16 mm layers (0.12 mm for finials); 3 walls; 10–15 % gyroid infill; PLA or PLA+.
- No supports needed for the colour edition. For the detailed edition, check the slicer's overhang preview and enable tree supports only if it flags any.
- Colour edition filaments: base grey, building white or ivory, Ka'ba black, gold or silk gold.
- Print time and filament weight depend on the slicer and printer. Take them from your slicer preview rather than this text.

## Reference credits
Design reference only. No photo is reproduced in the files or the listing images.
- "Edited Great Mosque of Mecca1 5-2019-ccsa4.0 (cropped).jpg", Saudipics.com, 2019-05-07, CC BY-SA 4.0, Wikimedia Commons.
- Minaret count: 13, matching current official descriptions of the mosque.
Listing images must be our own renders or print photos.

## Licence
Personal printing only. No redistribution or resale of the files or prints unless a commercial licence is agreed. See MODELS-LICENSE.md.

## Marketplace-specific notes (fees in research/market-terms.md)
| Store | Price | Notes |
|---|---|---|
| Cults3D | $3.99 | Creator keeps about 80 % excl. VAT. Upload all four sizes as one paid model. |
| Printables | $5.00 | $5 store minimum. Printables Store needs seller onboarding. Add the print-settings text in the description. |
| Thangs | $3.99 | $3 minimum. 30 % fee under $5. Listed under the designer profile. |
| MyMiniFactory | $3.99 | 15 % + 3.49 % + $0.49 per sale. Store approval may be needed for paid objects. |
| MakerWorld | n/a | No per-model sales (memberships/exclusive programme only). Option: publish a free single-colour teaser with a Bambu print profile, or skip. |
| Thingiverse | n/a | Free only. Option: free teaser that links to islam.museum, or skip. |
| Creality Cloud | to check | Paid-model fees are not published. Confirm at login before pricing. |

## QA checklist before each upload
- [ ] 13 minarets visible in the render; colour edition has 4 colour bodies
- [ ] file names match the table; no reference photos in the listing images
- [ ] after publishing: python3 tools/add_listing.py masjid-al-haram <store> <URL> --check
