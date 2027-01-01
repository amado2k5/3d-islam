# Celestial Globe: multicolour generation prompt

Status: in-preparation. Geometry: real colour bodies exist in the generator.

## Prompt
High-detail, faithful, stylised 3D-printable model of Celestial Globe. Show a deep-blue globe with gold equator, ecliptic and colure bands and gold star dots, on a gold stand with a meridian half-ring.
Build it as 2 separate printable colour bodies, one filament each:
1. **Stand** (#d6aa3c, PLA Silk Gold): stand and pedestal.
2. **Globe** (#283c78, PLA Matte Royal Blue): sphere, bands and stars.

Colour boundaries follow real architectural or design edges (cornices, drum bases, roof eaves, frame edges, or one horizontal colour-change plane for flat pieces). Each boundary is a clean planar or edge-following cut. Leave no colour island smaller than 2 × 2 mm and no stripe thinner than 1.2 mm.
Alignment: all bodies share one origin, millimetre units, Z up and a flat base. Bodies touch exactly, with no overlap and no gap (boolean-disjoint), so they load as one multi-part object in Bambu Studio, OrcaSlicer or PrusaSlicer.
Printability: main file within 170 × 170 × 170 mm (Bambu A1 mini and larger), large file within 210 × 210 × 240 mm. Each body must be a closed manifold solid. Walls at least 0.8 mm (1.2 mm preferred), features at least 1.0 mm, overhangs of 45° or less, no floating parts, at most 4 colours (AMS lite / CFS), and no text except the verified lettering named above. Avoid many thin colour alternations (purge waste).
Deliverables: one STL per colour body plus a 3MF with the filament assignments, and a single-body STL of the same model for one-colour printing.
