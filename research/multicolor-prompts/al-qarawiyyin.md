# Al-Qarawiyyin Mosque: multicolour generation prompt

Status: in-preparation. Geometry: real colour bodies exist in the generator.

## Prompt
High-detail, faithful, stylised 3D-printable model of Al-Qarawiyyin Mosque, Fez, Morocco. Show green-tiled pyramid roofs over the prayer hall; the square Maghrebi minaret with a small lantern; whitewashed courtyard walls with pavilions.
Build it as 3 separate printable colour bodies, one filament each:
1. **Roofs** (#28825a, PLA Matte Emerald Green): roofs and domes.
2. **Base** (#b0a692, PLA Matte Stone): plinth / ground plate / back plate.
3. **Walls** (#f0ece2, PLA Matte Ivory White): walls, arcades, minaret shafts.

Colour boundaries follow real architectural or design edges (cornices, drum bases, roof eaves, frame edges, or one horizontal colour-change plane for flat pieces). Each boundary is a clean planar or edge-following cut. Leave no colour island smaller than 2 × 2 mm and no stripe thinner than 1.2 mm.
Alignment: all bodies share one origin, millimetre units, Z up and a flat base. Bodies touch exactly, with no overlap and no gap (boolean-disjoint), so they load as one multi-part object in Bambu Studio, OrcaSlicer or PrusaSlicer.
Printability: main file within 170 × 170 × 170 mm (Bambu A1 mini and larger), large file within 210 × 210 × 240 mm. Each body must be a closed manifold solid. Walls at least 0.8 mm (1.2 mm preferred), features at least 1.0 mm, overhangs of 45° or less, no floating parts, at most 4 colours (AMS lite / CFS), and no text except the verified lettering named above. Avoid many thin colour alternations (purge waste).
Deliverables: one STL per colour body plus a 3MF with the filament assignments, and a single-body STL of the same model for one-colour printing.
