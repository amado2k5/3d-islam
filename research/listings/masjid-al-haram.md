# Masjid al-Haram — 13-Minaret Stylised Model (listing copy, DRAFT — not published)

Status: draft. Do not publish until the owner confirms. Sale files are kept private and never committed.
Source: tools/generators/masjid_al_haram.py (reproducible; the output report.json lists size, watertight state and minaret count).

## Title
Masjid al-Haram, Makkah: stylised 13-minaret model, 4-colour, no supports needed (165 mm and 198 mm)

## Short description (fits under 160 characters)
A clean, printable tribute to the Grand Mosque: the Ka'ba with its gold band, the mataf rings, the King Abdullah expansion and all 13 minarets.

## Description
A stylised, not-to-scale model of Masjid al-Haram designed for home FDM printers. It shows:
- the Ka'ba with its gold hizam band, gold door and Hijr Isma'il;
- the white mataf and the Ottoman arcade ring with its small domes;
- the Saudi expansion rings, the Mas'a gallery and the King Fahd wing;
- the northern King Abdullah fan with roof domes;
- all **13 minarets**: King Abdulaziz Gate 2, King Fahd Gate 2, Umrah Gate 2, King Abdullah Gate 2, north-east pair 2, Safa 1, Mas'a end 2.

Features are sized to survive printing. At 165 mm the thinnest printed part (the finial rod) is 1.8 mm across, minaret shafts are 4.2 mm and balconies are 1.2 mm thick. Every file is one watertight solid, and the colour parts do not overlap.

Minaret positions are stylised for clarity. This is a respectful architectural tribute, not a survey-accurate replica.

## Files included
| File | Fits |
|---|---|
| main/masjid-al-haram-main.3mf (4 colours) and per-colour STLs plus a merged STL, 165 × 165 × 42.6 mm | Bambu A1 mini (180), A1/P1S/X1C, Prusa MK4/Core One, Creality K1/Ender-3 V3, Elegoo, Anycubic |
| large/masjid-al-haram-large.3mf and STLs, 198 × 198 × 51.1 mm | 220 mm+ beds: A1, P1S, X1C, K1C, MK4 (250 × 210, rotate if needed) |

## Print settings (tested profile values)
- Layer height: 0.16 mm (0.12 mm for the crispest finials)
- Nozzle: 0.4 mm; walls: 3; top/bottom layers: 5/4; infill: 10–15 % gyroid
- Supports: none (domes are hemispheres sitting on flat roofs; balconies overhang only 0.7 mm)
- Brim: optional 3 mm (minarets are part of one solid with the base)
- Material: PLA or PLA+. Colours: base grey, building white/ivory, Ka'ba black, gold silk PLA
- Single-colour: print the merged STL in white or ivory, then hand-paint the Ka'ba and band
- Approx. filament: about 120 g main / 210 g large at 15 % infill (check your slicer)

## Minaret QA checklist (before every release)
- [ ] report.json shows "minarets": 13
- [ ] count in the preview: SW 2, W 2, NW 2, N 2, NE 2, E 1, SE 2
- [ ] all finials intact after slicing (no gaps in the layer preview)

## Reference credits
Design reference (not reproduced in the model or the listing images):
- "Edited Great Mosque of Mecca1 5-2019-ccsa4.0 (cropped).jpg", Saudipics.com, 2019-05-07, CC BY-SA 4.0, Wikimedia Commons.
- Minaret count and gate names: Saudi Press Agency / General Authority for the Care of the Two Holy Mosques (public information).
Listing images must be our own renders or print photos. Do not upload the reference photo.

## Licence (buyer)
Personal printing only. No redistribution or resale of the files. Selling printed copies is not permitted unless a commercial licence is agreed. See MODELS-LICENSE.md.

## Price and marketplace notes (see research/market-terms.md)
- Cults3D $3.99, net about 80 % excl. VAT
- Thangs $3.99 (30 % fee under $5)
- MyMiniFactory $3.99 (15 % + 3.49 % + $0.49)
- Printables: $5 minimum, so list at $4.99
- MakerWorld: memberships only (offer free/exclusive or skip)
- Thingiverse: free only (post a free single-colour teaser or skip)
- Creality Cloud: fees unpublished; check when the owner logs in

## Tags
islamic architecture, mosque, makkah, mecca, kaaba, masjid al haram, ramadan, eid, multicolor, AMS, no supports
