# Target printers (verified 2026-12-31)

Market: CONTEXT data (Tom's Hardware / Yahoo Finance, 19 Apr 2026). Bambu Lab is #1 with 37% of the sub-$2,500 segment, followed by Creality, Elegoo and Anycubic. In Q1 2025 entry-level shipments grew, with Bambu up 64% YoY (3D Printing Industry, 14 Jul 2025).

| Printer | Build volume (mm) | Multi-colour | Source |
|---|---|---|---|
| Bambu Lab A1 mini | 180 x 180 x 180 | AMS lite, 4 | bambulab.com/en/a1-mini/tech-specs |
| Bambu Lab A1 / P1S / P1P / X1C | 256 x 256 x 256 | AMS lite / AMS, 4-16 | wiki.bambulab.com print-volume-limitations; P1S spec sheet |
| Creality Ender-3 V3 SE | 220 x 220 x 250 | single | creality.com/support/creality-ender-3-v3-se |
| Creality K1C | 220 x 220 x 250 | single (CFS on newer models) | jcprintfarm.com review (Sep 2026); store.creality.com |
| Elegoo Neptune 4 Pro | 225 x 225 x 265 | single | us.elegoo.com; simplyprint.io |
| Prusa MK4S | 250 x 210 x 220 | MMU3, 5 | layertune.com; simplyprint.io |
| Anycubic Kobra 3 Combo | 250 x 250 x 260 | ACE Pro, 4 | anycubic.com; edufacturing.com |

## Rules (enforced by tools/validate_mesh.py)
- **Main file:** at most 170 x 170 x 170 mm, which fits the A1 mini (180 mm) and therefore every printer above.
- **Large file:** at most 210 x 210 x 240 mm, which fits every 220 mm-class bed (Ender-3 V3 SE, K1C, Neptune 4 Pro) and larger. Earlier drafts said 240 x 200 x 210; corrected, because 240 mm does not fit 220 mm beds.
- **Walls:** at least 0.8 mm is required (2 perimeters at 0.4 mm), at least 1.2 mm recommended. Must be watertight and manifold, one connected body, flat bed contact.
- **Multi-colour:** at most 4 colour objects in the 3MF (the AMS lite / ACE Pro / single AMS limit), plus a merged single-colour STL.
