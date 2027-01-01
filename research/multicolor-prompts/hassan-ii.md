# Hassan II Mosque: multicolour generation prompt

Status: on-hold (rights or text review; do not generate for sale). Geometry: planned palette; colour bodies still to be modelled.

## Prompt
High-detail, faithful, stylised 3D-printable model of Hassan II Mosque, Casablanca, Morocco. Show ON HOLD (rights): the square Maghrebi minaret with green zellige panels and a glass-roofed hall on the ocean.
Build it as 2 separate printable colour bodies, one filament each:
1. **Stone** (#efe6cf, PLA Matte Ivory): walls.
2. **Zellige** (#1f7a5a, PLA Matte Green): minaret panels and roofs.

Colour boundaries follow real architectural or design edges (cornices, drum bases, roof eaves, frame edges, or one horizontal colour-change plane for flat pieces). Each boundary is a clean planar or edge-following cut. Leave no colour island smaller than 2 × 2 mm and no stripe thinner than 1.2 mm.
Alignment: all bodies share one origin, millimetre units, Z up and a flat base. Bodies touch exactly, with no overlap and no gap (boolean-disjoint), so they load as one multi-part object in Bambu Studio, OrcaSlicer or PrusaSlicer.
Printability: main file within 170 × 170 × 170 mm (Bambu A1 mini and larger), large file within 210 × 210 × 240 mm. Each body must be a closed manifold solid. Walls at least 0.8 mm (1.2 mm preferred), features at least 1.0 mm, overhangs of 45° or less, no floating parts, at most 4 colours (AMS lite / CFS), and no text except the verified lettering named above. Avoid many thin colour alternations (purge waste).
Deliverables: one STL per colour body plus a 3MF with the filament assignments, and a single-body STL of the same model for one-colour printing.
