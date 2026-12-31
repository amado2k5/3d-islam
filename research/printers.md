# Target printers (design constraints)

Sources: CONTEXT market data via Tom's Hardware (Bambu Lab ~37% of sub-$2,500 segment in 2025; then Creality, Elegoo, Anycubic), Alibaba/Amazon/Best Buy best-seller lists.

| Printer (2023-2025 best sellers) | Build volume (mm) | Multi-color |
|---|---|---|
| Bambu Lab A1 mini | 180x180x180 | AMS lite, 4 colors |
| Bambu Lab A1 | 256x256x256 | AMS lite, 4 colors |
| Bambu Lab P1S / P1P / X1C / P2S | 256x256x256 | AMS, 4-16 colors |
| Creality Ender-3 V3 SE / KE | 220x220x250 | single |
| Creality K1 / K1C | 220x220x250 | CFS on newer models |
| Creality K2 Plus | 350x350x350 | CFS, up to 16 colors |
| Elegoo Neptune 4 / 4 Pro | 225x225x265 | single |
| Prusa MK4S | 250x210x220 | MMU3, 5 colors |
| Anycubic Kobra 3 | 250x250x260 | ACE Pro, 4 colors |

## Rules for every model
- **Main file:** at most 170x170x170 mm (leaves 10 mm margin on the A1 mini, so it fits every printer above). Flat base, no supports where possible, 0.4 mm nozzle, minimum 1.2 mm walls, minimum 2.5 mm spires/minarets.
- **Multi-color:** 3MF with up to 4 color regions (AMS lite / ACE / MMU3 / CFS limit), e.g. base, walls, domes, accents. Single-color STL is also provided.
- **Large file:** scaled to at most 240x200x210 mm (MK4S is the smallest 250-class bed), with an optional split version for bigger prints.
