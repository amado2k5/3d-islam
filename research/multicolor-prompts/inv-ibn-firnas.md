# Abbas ibn Firnas Glider: multicolour generation prompt

Status: in-preparation. Geometry: planned palette; colour bodies still to be modelled.

## Prompt
High-detail, faithful, stylised 3D-printable model of Abbas ibn Firnas Glider. Show a feathered wing frame with a rider silhouette and feather ribs, on a slotted stand.
Build it as 3 separate printable colour bodies, one filament each:
1. **Wing** (#efe6cf, PLA Matte Ivory): wing frame.
2. **Ribs** (#8a5a34, PLA Wood-fill): raised feather ribs (layer change at 3 mm).
3. **Stand** (#1d1d1f, PLA Matte Black): stand (separate part).

Colour boundaries follow real architectural or design edges (cornices, drum bases, roof eaves, frame edges, or one horizontal colour-change plane for flat pieces). Each boundary is a clean planar or edge-following cut. Leave no colour island smaller than 2 × 2 mm and no stripe thinner than 1.2 mm.
Alignment: all bodies share one origin, millimetre units, Z up and a flat base. Bodies touch exactly, with no overlap and no gap (boolean-disjoint), so they load as one multi-part object in Bambu Studio, OrcaSlicer or PrusaSlicer.
Printability: main file within 170 × 170 × 170 mm (Bambu A1 mini and larger), large file within 210 × 210 × 240 mm. Each body must be a closed manifold solid. Walls at least 0.8 mm (1.2 mm preferred), features at least 1.0 mm, overhangs of 45° or less, no floating parts, at most 4 colours (AMS lite / CFS), and no text except the verified lettering named above. Avoid many thin colour alternations (purge waste).
Deliverables: one STL per colour body plus a 3MF with the filament assignments, and a single-body STL of the same model for one-colour printing.
