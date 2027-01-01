# Moroccan Pierced Lantern: multicolour generation prompt

Status: in-preparation. Geometry: planned palette; colour bodies still to be modelled.

## Prompt
High-detail, faithful, stylised 3D-printable model of Moroccan Pierced Lantern. Show an octagonal Moroccan lantern: 168 pierced eight-point stars, an onion-dome lid, a hanging ring, brass finish.
Build it as 2 separate printable colour bodies, one filament each:
1. **Body** (#c8963c, PLA Silk Bronze): pierced walls and lid.
2. **Trim** (#1d1d1f, PLA Matte Black): base band, top collar and ring.

Colour boundaries follow real architectural or design edges (cornices, drum bases, roof eaves, frame edges, or one horizontal colour-change plane for flat pieces). Each boundary is a clean planar or edge-following cut. Leave no colour island smaller than 2 × 2 mm and no stripe thinner than 1.2 mm.
Alignment: all bodies share one origin, millimetre units, Z up and a flat base. Bodies touch exactly, with no overlap and no gap (boolean-disjoint), so they load as one multi-part object in Bambu Studio, OrcaSlicer or PrusaSlicer.
Printability: native size within a 180 mm bed; kits split into parts that each fit. Each body must be a closed manifold solid. Walls at least 0.8 mm (1.2 mm preferred), features at least 1.0 mm, overhangs of 45° or less, no floating parts, at most 4 colours (AMS lite / CFS), and no text except the verified lettering named above. Avoid many thin colour alternations (purge waste).
Deliverables: one STL per colour body plus a 3MF with the filament assignments, and a single-body STL of the same model for one-colour printing.
