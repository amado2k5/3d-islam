# Arabic lettering: method and holds (2027-01-01)

## Method
- Font: Amiri 1.000 (SIL Open Font License 1.1, https://github.com/aliftype/amiri). Not stored in git; `tools/generators/_text.py` looks in `FONT_DIR`, `~/fonts` or `/workspace/fonts`.
- Shaping: HarfBuzz (`uharfbuzz`) with contextual forms and ligatures; outlines come from fontTools and are flattened to polygons.
- Checks: the glyph sequence is stored in each generator report, and the rendering is checked visually.

## Done (short, unambiguous text)
- الله and محمد (req-allah-muhammad): the Allah ligature renders with its shadda and superscript alef.
- عيد مبارك (zeena-eid-sign).

## On hold
- **req-ayat-kursi** (al-Baqarah 2:255) and **req-4-quls** (surahs 109, 112, 113, 114). Reasons:
  1. The Qur'anic text must be checked word by word against an authoritative mushaf source (e.g. Tanzil Uthmani or the King Fahd Complex text), with the harakat and the chosen script (Uthmani or imla'i) confirmed by a qualified reviewer. I will not publish Qur'anic text that has only been checked by machine.
  2. Printability: at 150–200 mm, a full ayah with harakat has marks and hairlines well under 0.8 mm. Options: a larger panel (which needs a 256 mm+ bed), text without harakat (which needs a decision from the owner) or a multi-panel layout.
- Next step: the owner chooses the script, the size and whether to include harakat, and names a reviewer. The generator then runs the same `_text.py` pipeline.
