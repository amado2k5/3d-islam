# Progress log

## Batch 0: setup
- GitHub account: **amado2k5** (Ahmed Abdel Aal). Repo `amado2k5/3d-islam` already existed with an initial commit; reused it.
- Site scaffold in `site/`: browse grid with category filters, model-viewer 3D viewer, buttons for the 7 marketplaces, community submission page (opens a GitHub issue). Styled after future.islam.museum (#0b0d12 ground, ivory text, #d8b25c gold, Cormorant Garamond).
- Printer research: `research/printers.md`. Pricing research: `research/pricing.md`.

## Batch 1: mosques
- 30 mosques chosen and ranked, with Meshy prompts, negative prompts, views needed and image-search links: `research/mosques.json` (batch 1 = ranks 1-10).

## Blockers
1. **No browser control:** this agent has no control of the Mac Chrome browser, so it cannot log in to Meshy or the marketplaces, generate models, or upload. Options: run me in an environment with browser/computer use, or provide a Meshy API key (Meshy has a REST API) so generation can be scripted.
2. **Marketplace accounts:** each store needs your login, and some need seller/payout setup and captchas.
3. **Reference images:** curation still to do (pick specific CC-licensed photos per view).
4. **Price confirmation:** see research/pricing.md (recommend $4.99 standard).

## Next
- Batch 2: zeena, fanoos, arabesque, trays, islam.museum inventions (astrolabe, etc.), most-requested models.
- Deploy `site/` (GitHub Pages + 3d.islam.museum CNAME) once you approve.
