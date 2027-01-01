# Masjid al-Haram: multicolour generation prompt

Status: in-preparation. Geometry: real colour bodies exist in the generator.

## Prompt
High-detail, faithful, stylised 3D-printable model of Masjid al-Haram, Mecca, Saudi Arabia. Show the Ka'ba with black kiswah and gold hizam band at the centre of the circular mataf; the Ottoman riwaq arcades with small domes; the multi-storey Saudi expansions; 13 minarets with tiered balconies and gold crescents.
Build it as 4 separate printable colour bodies, one filament each:
1. **Ka'ba** (#18181a, PLA Matte Black): the Ka'ba.
2. **Gold** (#d6b25c, PLA Silk Gold): hizam band, minaret tops and crescents.
3. **Plaza** (#a8a8ac, PLA Matte Light Grey): mataf and plaza.
4. **Buildings** (#efe9dc, PLA Matte Ivory White): arcades, expansions and minarets.

Colour boundaries follow real architectural or design edges (cornices, drum bases, roof eaves, frame edges, or one horizontal colour-change plane for flat pieces). Each boundary is a clean planar or edge-following cut. Leave no colour island smaller than 2 × 2 mm and no stripe thinner than 1.2 mm.
Alignment: all bodies share one origin, millimetre units, Z up and a flat base. Bodies touch exactly, with no overlap and no gap (boolean-disjoint), so they load as one multi-part object in Bambu Studio, OrcaSlicer or PrusaSlicer.
Printability: main file within 170 × 170 × 170 mm (Bambu A1 mini and larger), large file within 210 × 210 × 240 mm. Each body must be a closed manifold solid. Walls at least 0.8 mm (1.2 mm preferred), features at least 1.0 mm, overhangs of 45° or less, no floating parts, at most 4 colours (AMS lite / CFS), and no text except the verified lettering named above. Avoid many thin colour alternations (purge waste).
Deliverables: one STL per colour body plus a 3MF with the filament assignments, and a single-body STL of the same model for one-colour printing.
