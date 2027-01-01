# Hagia Sophia Grand Mosque: multicolour generation prompt

Status: in-preparation. Geometry: real colour bodies exist in the generator.

## Prompt
High-detail, faithful, stylised 3D-printable model of Hagia Sophia Grand Mosque, Istanbul, Türkiye. Show the great dome on a buttressed window drum; east and west half-domes; massive buttresses; four Ottoman pencil minarets; terracotta-plaster walls against lead-grey domes.
Build it as 3 separate printable colour bodies, one filament each:
1. **Lead domes** (#78808a, PLA Matte Slate Grey): domes, half-domes and minaret caps.
2. **Base** (#aaa69e, PLA Matte Light Grey): plinth / ground plate / back plate.
3. **Stone walls** (#ce9476, PLA Matte Terracotta): walls, arcades, minaret shafts.

Colour boundaries follow real architectural or design edges (cornices, drum bases, roof eaves, frame edges, or one horizontal colour-change plane for flat pieces). Each boundary is a clean planar or edge-following cut. Leave no colour island smaller than 2 × 2 mm and no stripe thinner than 1.2 mm.
Alignment: all bodies share one origin, millimetre units, Z up and a flat base. Bodies touch exactly, with no overlap and no gap (boolean-disjoint), so they load as one multi-part object in Bambu Studio, OrcaSlicer or PrusaSlicer.
Printability: main file within 170 × 170 × 170 mm (Bambu A1 mini and larger), large file within 210 × 210 × 240 mm. Each body must be a closed manifold solid. Walls at least 0.8 mm (1.2 mm preferred), features at least 1.0 mm, overhangs of 45° or less, no floating parts, at most 4 colours (AMS lite / CFS), and no text except the verified lettering named above. Avoid many thin colour alternations (purge waste).
Deliverables: one STL per colour body plus a 3MF with the filament assignments, and a single-body STL of the same model for one-colour printing.
