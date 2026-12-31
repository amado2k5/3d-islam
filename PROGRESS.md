# Progress log

## Batch 0: setup
- GitHub account: **amado2k5** (Ahmed Abdel Aal). Repo `amado2k5/3d-islam` already existed with an initial commit; reused it.
- Site scaffold in `site/`: browse grid with category filters, model-viewer 3D viewer, buttons for the 7 marketplaces, community submission page (opens a GitHub issue). Styled after future.islam.museum (#0b0d12 ground, ivory text, #d8b25c gold, Cormorant Garamond).
- Printer research: `research/printers.md`. Pricing research: `research/pricing.md`.

## Batch 1: mosques
- 30 mosques chosen and ranked, with Meshy prompts, negative prompts, views needed and image-search links: `research/mosques.json` (batch 1 = ranks 1-10).

## Batch 2: zeena, fanoos, arabesque, trays, inventions, most requested
- 30 items with Meshy prompts, suggested prices, size notes and image-search links: `research/batch2-zeena-arabesque-trays-inventions-requested.json`.
- Fanoos (3), Ramadan/Eid zeena (4), arabesque (4), trays (3), inventions (7: astrolabe, al-Jazari elephant clock, armillary sphere, celestial globe, qibla sundial, al-Jazari pump, ibn Firnas), most requested (9: Kaaba, Green Dome, Ayat al-Kursi, Allah/Muhammad roundels, 4 Quls, rehal, tasbih holder, shadow lamp, keychains).
- "Most requested" is based on what appears and sells most in the Islamic tags on Cults3D, Thangs, Printables, MakerWorld and Etsy.
- Inventions were chosen from well-documented Islamic-world instruments (1001 Inventions, Museum of Islamic Art Doha, Oxford History of Science Museum). They should be matched to islam.museum's own object pages.
- Site catalogue now has 60 entries, all marked "in production".

## Blockers
1. **No browser control:** this agent has no control of the Mac Chrome browser, so it cannot log in to Meshy or the marketplaces, generate models, or upload. Options: run me in an environment with browser/computer use, or provide a Meshy API key (Meshy has a REST API) so generation can be scripted.
2. **Marketplace accounts:** each store needs your login, and some need seller/payout setup and captchas.
3. **Reference images:** `research/reference-images-batch1.json` holds high-resolution, openly licensed Wikimedia Commons photos for Masjid al-Haram, Masjid an-Nabawi, Quba, Umayyad, Ibn Tulun and Samarra. Al-Aqsa, Dome of the Rock, Kairouan and Córdoba came back empty (Commons appears to be throttling the sandbox); retry needed. Views still need to be picked per model.
4. **Price confirmation:** see research/pricing.md (recommend $4.99 standard).

## Next
- Curate specific reference photos for batch 1 mosques.
- Generate with Meshy once an API key is available.
- Deploy `site/` (GitHub Pages + 3d.islam.museum CNAME) once you approve.
