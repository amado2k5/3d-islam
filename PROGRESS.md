# Progress log

## Batch 0: setup
- GitHub account **amado2k5**; reusing the existing public repo `amado2k5/3d-islam` (MIT license on the repo).
- Gallery in `site/`, styled after future.islam.museum.

## Batch 1: mosques (prompts)
- 30 mosques ranked with Meshy prompts: `research/mosques.json`.

## Batch 2: zeena, fanoos, arabesque, trays, inventions, most requested (prompts)
- 30 items: `research/batch2-zeena-arabesque-trays-inventions-requested.json`.

## Batch 3 (2026-12-31): Masjid al-Haram priority, validation, gallery, deploy prep
- **Architecture verified** (Wikipedia infobox and history, alharamain.gov.sa, SPA June 2024, March 2025 completion reports): 13 minarets (about 139 m), King Abdullah expansion to the north, multi-level mataf ring around the restored Ottoman arcade, Mas'a on the east, King Fahd wing on the west.
- **References:** `research/references/masjid-al-haram.json`. 14 selected views with author, date, license, URLs, commercial-use flag, and a list of gaps.
- **Parametric fallback:** `tools/fallback_masjid_al_haram.py` creates a 4-colour 3MF, per-colour STLs, a merged STL and a GLB preview. Main 165 × 165 × 45 mm, large 198 × 198 × 54 mm. Validator **PASS**: watertight, 1 body, walls p01 1.8 mm, no fails or warnings. **Not test-printed and not approved, so not published.** STL/3MF are git-ignored and delivered via session outputs only.
- **Validation pipeline:** `tools/validate_mesh.py` + `tools/intake.sh` (repair, union, Z-up, scale to main/large, watertight/manifold/bodies/wall-thickness/overhang/bed checks, report.json, poster). Self-tests: fallback GLB passes; a broken mesh fails with exit code 1.
- **Gallery:** search (English and Arabic), category and preview filters, accurate availability (an "Available" badge appears only when a real https listing exists), keyboard and focus handling, skip link, reduced motion, credits, real poster render, model-viewer vendored for strict CSP. `tests/test_site.py` (Playwright + axe WCAG A/AA): **0 failures**.
- **Pricing corrected:** $3.99 default. Printables $5.00 (platform minimum, so $4.99 is invalid). MakerWorld and Thingiverse have no paid per-model sales. See `research/pricing.md`.
- **Printers re-verified** with official spec sources. Large target corrected to ≤ 210 × 210 × 240 mm. See `research/printers.md`.
- **Photo harvest for all 60 items:** `tools/harvest_commons.py` writes `research/references/auto/*.json` and `research/references/SUMMARY.md`.
- **Deploy prep:** `docs/DEPLOY.md`, `site/CNAME`, `docs/deploy/pages.yml`.

## Batch 4 (2026-12-31): parametric print packages and preview assets
- **Generators** (`tools/generators/`, shared `_lib.py`; they refuse to write inside git, so sale files stay in `~/private-3d`):
  - masjid_al_haram: colour edition, 13 minarets.
  - masjid_an_nabawi: 10 minarets, 27 sliding domes, Green Dome.
  - quba_mosque: 4 minarets, 56 domes.
  - dome_of_the_rock, al_aqsa_qibli, great_mosque_kairouan, umayyad_mosque, ibn_tulun.
  - great_mosque_samarra: 44 towers, Malwiya with 5 ramp turns.
- **Validation:** every model above passes `tools/local_repair.py` at 170 mm and 210 mm. Each is one watertight body, at most 0.01 % of the surface is under 0.8 mm, and fixes are logged in each listing note.
- **Masjid al-Haram package complete** (owner): detailed edition at 170/210 mm and colour edition at 165/198 mm.
- **Listing notes:** `research/listings/*.md` for all 9 models. Drafts only, nothing published.
- **Preview-only assets:** `tools/make_preview.py` makes coloured GLBs of 12k faces or fewer, and `tools/render_posters.py` makes the posters. 9 models now show a 3D preview on the site.
- **Listing links:** `tools/add_listing.py` covers the 7 supported stores, with domain and page-pattern checks and an optional live check, tested in `tests/test_add_listing.py`. No links have been added yet.
- **Tests:** test_site 0 failures, test_repo 0 failures, test_add_listing 0 failures.

## Batches 5–8 (2027-01-01): more mosques, lanterns, trays, requested models
- **Live listing:** Masjid al-Haram on Cults3D at $3.99 (added without --check because Cults3D returns 403 to automated requests).
- **Mosque generators:** Córdoba, al-Azhar, al-Qarawiyyin; Hagia Sophia, Süleymaniye, Blue Mosque, Selimiye; Imam (Isfahan), Sheikh Lotfollah, Djenné, Badshahi, Jama Masjid Delhi, Bibi-Khanym; Xi'an, Muhammad Ali, Sultan Hassan, al-Nuri. All pass local_repair at 170 and 210 mm.
- **Rights holds** (`research/references/RIGHTS-GAPS.md`): Hassan II, Sheikh Zayed, Faisal, Istiqlal.
- **Batch 2 designs (original):** mashrabiya, girih tiles, three trays, crescent and star, bunting, Alhambra-inspired panel, classic and Moroccan fanoos (two parts, LED tea light), mini fanoos set; requested Ka'ba and Green Dome miniatures (checked at native size and ×1.4).
- **Tooling:** `finish_pieces()` for multi-part kits; `local_repair.py --native / --large-scale`; cache-busting for app.js and style.css.
- **Tests:** all three suites pass (0 failures).

## Batch 9 (2027-01-01): inventions, requested items, first calligraphy
- **New generators, all validated** (native size for flat and functional items; 170/210 mm for the elephant, globe and armillary):
  - zeena-countdown, arabesque-rosette-lamp, zeena-eid-sign
  - inv-astrolabe (working 5-part kit, projection for 21.4° N), inv-qibla-compass, inv-armillary, inv-celestial-globe, inv-jazari-elephant, inv-jazari-pump (simplified moving model), inv-ibn-firnas
  - req-quran-stand (cross-lap rehal), req-tasbih, req-mosque-shadow, req-prayer-mat-keychain, req-allah-muhammad
- **Arabic text:** `_text.py` (HarfBuzz + Amiri, OFL). See `research/calligraphy-holds.md`.
- `finish_pieces(relief_z=...)` gives two-tone previews for flat kits.

## Batch 10 (2027-01-01): audit, listings, marketplace copy
- **Live listings:** al-Masjid an-Nabawi and Quba Mosque on Cults3D at $3.99 (added without --check; Cults3D blocks automated checks).
- **Audit of the 54 previews:** every preview has a generator, a poster, a listing note and a current PASS validation, except Masjid al-Haram, which is the owner-built package. The 12 models whose validation results were missing or out of date were re-validated (PASS).
- **Bug fixed:** local_repair.py version folders collided when two parts were validated in the same second.
- **Metadata fixes:** large-file height limits for the elephant, armillary, globe and crescent-star (they need 230–240 mm of build height, so not the Prusa MK4S).
- **Hagia Sophia preview:** terracotta walls, a higher dome and drum buttresses; revalidated PASS at 170 and 210 mm.
- **Marketplace descriptions:** `tools/make_descriptions.py` writes `research/listings/marketplace/<id>.md` (53 drafts: checks, dimensions, file list, settings, price) and builds private packages in `private-3d/<id>/package/`. Colour files were checked against the validated meshes (same extents and volume).
- **Rights holds:** researched permission routes and public-domain alternatives (Koutoubia, Al-Badiyah or Wazir Khan, Wazir Khan, Demak); see RIGHTS-GAPS.md.

## Batch 11 (2027-01-01): multicolour editions, readiness audit
- **Multicolor tab** in every model dialog, next to Single color, built as an accessible tab pair (arrow keys, Home/End).
  - 39 items have real colour bodies and can be recoloured live. 15 show a planned palette only. 6 are on hold (4 mosques for rights, 2 Qur'anic texts for review).
  - Each item shows an in-preparation status, says the colour preview is not a print file, and has its own multicolour link section (empty until verified packs exist).
  - Single-colour buy links are unchanged.
- **Preview GLBs** now use one named material per colour body (`tools/preview_materials.py`, also applied by make_preview).
- **Multicolour prompts:** `research/multicolor-prompts/<id>.md` for all 60 items (`tools/multicolor_plan.py`), covering motifs, colour bodies, filaments, boundaries, alignment and printability.
- **Readiness audit:** `tools/audit_readiness.py` writes `research/listings/READINESS.md` (51 ready pending test prints, 3 listed).
- **Next three listings:** `research/listings/next-three-copy.md` (Al-Aqsa, Dome of the Rock, Kairouan).
- **Metadata fixes:** Eid sign, qibla dial and tasbih dish names and summaries now match the designs.

## Batch 12 (2027-01-01): colour-body repairs
- **Al-Aqsa stone body repaired:** 51 non-manifold edges where stone pieces touched along a line were welded; every body is now watertight.
- **`finish()` colour-body repair (`fix_color_bodies`)** runs automatically:
  - welds shells that touch only along an edge, using a 0.3 mm same-colour bridge taken from the neighbours;
  - puts filled cavities into the largest body.
  The merged single-body STL stays byte-identical, so existing validations stay valid.
- **Regenerated** al-Nuri, Qarawiyyin, Blue Mosque, Córdoba, Hagia Sophia, Jama Masjid, Muhammad Ali, Selimiye, Süleymaniye, Umayyad (welds) and Jama Masjid and Sultan Hassan (cavity fill).
- **Overlaps fixed:** girih tiles and bunting colour bodies overlapped by 0.2 mm; they are now disjoint and revalidated.
- **Checker:** `tools/check_color_bodies.py` tests each colour body on its own (watertight, shells, pairwise overlap, volume equals the single body, colour regions narrower than 0.8 mm per layer where the whole is wide). All 65 package/size combinations pass; see `research/listings/COLOR-BODIES.md`.
- **Kit fits** (`research/listings/KIT-FITS.md`): the pump wheel bore was too tight (0.1 mm) and is now 0.6 mm clearance; the others are 0.4–0.9 mm.

## Batch 13 (2027-01-01): kit fits, latest-15 listing gaps, mosque research check
- **Virtual assembly** (`tools/check_kit_fits.py`): astrolabe, Ibn Firnas, qibla dial, both fanoos lids and the rehal are assembled from the validated native parts, with zero overlap between every pair.
- **Ibn Firnas:** added an 8 × 14 mm tab that seats in the stand's 3.4 mm slot (the pointed tail did not seat).
- **Astrolabe:** the plate now has a key tab, and the mater has a notch under the throne, so the plate cannot turn (as on real astrolabes). M4 bolt alternative documented. Both kits revalidated PASS, previews refreshed.
- **Latest-15 listing gaps fixed:**
  - Assembly and hardware sections in every kit description.
  - Print-plate files for kits whose parts don't fit one 170 mm plate (`<id>-printplate-N.stl`).
  - Brim advice for the small pins.
  - Updated fit text (Ibn Firnas, astrolabe).
- **30-mosque research check** (`tools/verify_mosque_research.py --online`, report in research/MOSQUE-RESEARCH-CHECK.md):
  - All 30 have a Meshy prompt, a view list, catalogue-consistent facts, listing sources, a multicolour prompt and at least 3 attributed commercial-use references, and every top reference page answers HTTP 200.
  - The verifier excludes incidental, remote and wrong-building images (e.g. the Homs al-Nuri photos).
  - Four al-Nuri reference authors were added from Commons.

## Blockers (concrete)
0. **Qur'anic text** (Ayat al-Kursi, the 4 Quls) is on hold: it needs human verification of the text and script, and a decision on size and harakat. See `research/calligraphy-holds.md`.
1. **Marketplace sign-in, payouts and publishing:** owner only (in progress). Add each live URL with `tools/add_listing.py <id> <store> <url> --check`.
2. **Test prints** of the parametric models before listing.
3. **Photo gaps:** Hassan II and Sheikh Zayed (no usable Commons photos found by the auto harvest). Al-Nuri (Mosul): the harvest returned the Homs mosque, so it needs a targeted search.

## Batch 14 — true multicolour kits (in preparation)
- New tools/make_multicolor_kits.py splits each validated part into disjoint colour bodies. Each body must be watertight and non-overlapping, the bodies must rebuild the part's exact volume (so kit fits are unchanged), and no colour sliver may be under 0.8 mm. Outputs stay private in private-3d/<id>/mc/.
- 16/16 pass: both fanoos, mini set, astrolabe, Ibn Firnas glider, qibla compass, Jazari pump, Qur'an stand, Alhambra panel, rosette lamp, mosque shadow, mashrabiya, three trays, tasbih. See research/listings/MULTICOLOR-KITS.md.
- Previews, posters and models.json multicolor blocks updated (geometry: real, status: in-preparation). Listings and prices unchanged.
- Not yet checked in a slicer by a human and not test-printed. The 4 held mosques and 2 Qur'anic-text items stay planned.

## Batch 15: multicolour gallery audit and kit print plans
- New tools/audit_multicolor.py writes research/listings/MULTICOLOR-AUDIT.md. For every real multicolour entry it checks that each gallery part names a material that exists and is used in preview.glb, that colours match, that names and colours are unique, and that material partN matches the N-th printable colour body (shape within 1 mm, same colour). Result: 0 findings.
- Fixed:
  - The crescent tray's raised star had been placed outside the tray, so it did not exist in the print file. It is now on the floor, revalidated (PASS) and given an ivory inlay. The kit tool now fails when a colour rule selects nothing.
  - The zeena-countdown preview had lost its relief when simplified (bounds off by up to 14 mm). make_preview now tries a low-tolerance manifold simplify first and stops with an error if the bounds move by 1 mm or more.
  - Masjid al-Haram preview material colours now match the listed filaments. Its Cults3D listing is unchanged.
  - Kit part names and regions are now specific to each item (for example "Black engraved lines" on the astrolabe plate instead of "Black trim").
- Print instructions:
  - Every kit description now has a Print plan table (plate, file, parts), including single-part plates.
  - The 16 multicolour kits also have a per-part colour plan with Z heights for filament-change pauses, where only horizontal splits are used. Inlays are marked as needing AMS/MMU.
  - The multicolour files are copied into the private package/multicolour/. The colour plans are in research/listings/multicolor-kits.json.
- Listings, prices and multicolour links are unchanged for all 60 entries.

## Batch 16: print-guidance audit with slicer tests
- Installed PrusaSlicer 2.8.1 (CLI, outside the repo). New tools/slice_check.py slices every active model's files: main plates on a 180 mm bed, large files on a 220 × 220 × 250 mm bed. It finds stacked colour splits and checks that each falls on a layer boundary; where it doesn't, it searches for a first-layer/layer-height setting that lines up and re-slices to confirm. Results are in research/listings/SLICE-CHECK.md and slice-check.json. All 53 packaged models slice on their stated beds. Masjid al-Haram was skipped because its files were built by the owner.
- New tools/make_print_guide.py writes slicer-tested "How to print" steps (plates, filament-change layers and Z heights) into models.json print_guide. The model dialog shows them in a "How to print (slicer-tested)" section. Cache tag 20270101e; tests added.
- Fixed:
  - Zeena bunting: the download had only plate 1 (2 of the 4 advertised pennants). Plate 2 is now validated and packaged with its colour files.
  - Alhambra panel: "colour change at 4 mm" is right only at the original 160 mm size. It is 4.25 mm on the 170 mm file and 5.25 mm on the 210 mm file, and tested settings now cover those. The owner's live fit wording is kept.
  - Crescent tray: the main and large sizes were revalidated after the star fix.
  - Single-part multicolour kits: the original-size colour files are kept, and copies scaled to each sold size are added, with Z heights scaled to match.
  - Bunting: the 2.5 mm colour split did not land on a layer boundary at 0.2 mm layers. A 0.3 mm first layer makes it land exactly.
- Six large editions cannot put their colour split on a layer boundary with any common setting: Djenné, Samarra, Ibn Tulun, Quba, the green dome and the crescent-star (plus Kairouan's main file and the large Moroccan tray). Their guides say that one layer mixes the two colours.
- Marketplace links could not be checked: the fetch tool could not reach Cults3D's public pages (url_not_accessible), and it refused the rest by policy. Links and prices are unchanged.

## Batch 17: separate colour add-ons for lanterns and lamps
- Audited the 16 former planned-palette models against their private packages. All multicolour files are present and the filaments match the gallery. One fix: the classic fanoos "Blue glass walls" label implied glazing, but its arched windows are open, so the label is now "Blue walls". The files are unchanged.
- New tools/make_upgrades.py makes separate colour add-ons that fit the parts buyers already have (private-3d/<id>/upgrade/; summary in research/listings/UPGRADES.md):
  - fanoos-classic: 6 translucent window inserts (0.2 mm plug clearance, flange on the inner wall).
  - fanoos-moroccan: a translucent liner sleeve (0.3–0.4 mm clearance, clear of the lid lip).
  - rosette lamp and mosque shadow lamp: 2 rim caps each (0.2 mm over the rims).
  - A virtual fit check against the sold parts passed (no overlap; side clearances within spec). The mesh checks pass, and each add-on slices on a 180 mm bed. Not test-printed.
- slice_check.py now checks that the toolpath stays on the bed, because the PrusaSlicer CLI slices objects that overhang the bed without reporting an error. After the re-run, all 53 models are still within their beds.
- Nothing published. No links, prices or deploys changed.
