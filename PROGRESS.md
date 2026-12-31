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

## Blockers (concrete)
1. **Workflow push refused.** My token lacks the `workflow` scope. Copy `docs/deploy/pages.yml` to `.github/workflows/pages.yml` yourself.
2. **GitHub Pages not enabled.** Settings → Pages → Source: GitHub Actions, custom domain `3d.islam.museum`. DNS already reaches GitHub through Cloudflare (currently a GitHub 404).
3. **Meshy generation** needs you in Chrome (docs/MESHY_RUNBOOK.md). Then relay files to `incoming/<id>/` or attach them in chat.
4. **Licensing decisions:**
   - The repo is MIT-licensed and public. Anything committed (generator code, the preview GLB) is effectively free to reuse. Consider a separate license for models.
   - The best Haram aerial photo is CC BY-SA 4.0 (share-alike).
5. **Marketplace accounts, payouts, captchas and listing:** owner only, after confirmation.
