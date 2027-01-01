#!/usr/bin/env python3
"""Multicolour edition plan for every catalogue item.

Writes research/multicolor-prompts/<id>.md (a distinct high-detail multicolour generation prompt per item) and adds a
"multicolor" block to site/data/models.json:
  status: "in-preparation" | "on-hold", geometry: "real" (the preview's colour bodies come from the generator's
  disjoint colour solids) | "planned" (palette only), parts: [{name, material, color, filament, regions}], listings: {}.
Real colours are read from the private generator reports (colour names and RGB only); nothing private is copied.
Usage: python3 tools/multicolor_plan.py [--private ~/private-3d]
"""
import argparse, json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ap = argparse.ArgumentParser(); ap.add_argument("--private", default=os.path.expanduser("~/private-3d")); a = ap.parse_args()

# item-specific motifs (what must be visible) — one line each, distinct per item
MOTIFS = {
 "masjid-al-haram": "the Ka'ba with black kiswah and gold hizam band at the centre of the circular mataf; the Ottoman riwaq arcades with small domes; the multi-storey Saudi expansions; 13 minarets with tiered balconies and gold crescents",
 "masjid-an-nabawi": "the Green Dome over the Prophet's chamber at the south-east corner; ten tall minarets with balconies; 27 sliding square domes on the roof; the two open courtyards; white arcaded walls",
 "al-aqsa-qibli": "the lead-grey dome over the qibla end; the seven-arch portico on the north facade; the long basilical hall with a raised nave roof (the compound minarets stand apart and are not part of this building)",
 "dome-of-the-rock": "the gilded dome on a 16-window drum; the octagon with blue-green tile bands and four gated porches; the gold crescent finial; the raised platform base",
 "quba-mosque": "four slender white minarets; the large central dome plus 56 small domes in a grid; white arcaded courtyard walls; silver-grey dome caps",
 "great-mosque-kairouan": "the massive three-tier square minaret; the ribbed dome over the mihrab bay; the arcaded courtyard with buttressed outer walls",
 "umayyad-mosque": "three minarets (Bride, Jesus, Qaitbay); the Dome of the Eagle over the transept; the long prayer-hall gable roof; the wide courtyard with the Dome of the Treasury on columns",
 "ibn-tulun": "the spiral external stair minaret; the pointed-arch arcades around the huge square courtyard; the crenellated parapet; the domed fountain pavilion",
 "great-mosque-samarra": "the Malwiya spiral minaret with five ramp turns; the vast rectangular enclosure with 44 semi-circular towers",
 "cordoba": "the red-and-white double horseshoe arches seen through openings; the bell tower over the old minaret; the stepped merlons; terracotta roof ridges over the aisles",
 "al-azhar": "five minarets of different eras including the twin-finial minaret of al-Ghuri; the Fatimid keel-arch courtyard; crenellated parapets",
 "al-qarawiyyin": "green-tiled pyramid roofs over the prayer hall; the square Maghrebi minaret with a small lantern; whitewashed courtyard walls with pavilions",
 "hagia-sophia": "the great dome on a buttressed window drum; east and west half-domes; massive buttresses; four Ottoman pencil minarets; terracotta-plaster walls against lead-grey domes",
 "suleymaniye": "the central dome with cascading half-domes; four minarets with ten balconies in total; the arcaded courtyard with small domes",
 "blue-mosque": "six pencil minarets; the cascade of central dome, four half-domes and small domes; the forecourt arcade with domes",
 "selimiye": "the wide single dome on eight piers; four very slender fluted minarets with three balconies each; the courtyard arcade",
 "imam-mosque-isfahan": "the turquoise double-shell dome; the two entrance pishtaqs with minarets; the four-iwan courtyard; tile-blue portals on sand walls",
 "sheikh-lotfollah": "the flattened cream-tan dome with turquoise arabesque net; the turquoise-framed entrance portal; no minarets; a low square prayer chamber",
 "djenne": "three towers with toron palm-wood beams sticking out; buttressed mud-plaster walls with ostrich-egg finials; the raised platform",
 "badshahi": "red sandstone walls with white marble inlay bands; three white marble onion domes; four corner minarets with chhatri kiosks",
 "jama-masjid-delhi": "the red sandstone platform and gateways; three white marble domes with black stripes; two tall striped minarets",
 "bibi-khanym": "the turquoise ribbed dome; the huge portal pishtaq flanked by tall minarets; the brick courtyard walls",
 "xian-great-mosque": "Chinese hip roofs with green-glazed tiles; the pagoda-like Introspection Minaret; stone paifang gateways in a long courtyard sequence",
 "muhammad-ali": "the Ottoman-style central dome with four half-domes; two very slender minarets; the alabaster-clad walls",
 "sultan-hassan": "the massive cliff-like walls with a deep muqarnas portal; the ribbed dome over the mausoleum; two tall minarets",
 "hassan-ii": "ON HOLD (rights): the square Maghrebi minaret with green zellige panels and a glass-roofed hall on the ocean",
 "sheikh-zayed": "ON HOLD (rights): 82 white marble domes with gold finials; four minarets; reflective pools",
 "faisal-mosque": "ON HOLD (rights): the tent-like folded concrete prayer hall and four pencil minarets",
 "istiqlal": "ON HOLD (rights): the single white dome on a square hall with a tall stainless-steel minaret",
 "al-nuri-mosul": "the leaning al-Hadba brick minaret with patterned brick bands; the green-blue ribbed dome; the rebuilt prayer hall",
 "fanoos-classic": "a hexagonal Egyptian fanoos: pointed-arch windows with coloured 'glass' panels, a stepped base, a pyramid lid with finial and hanging ring",
 "fanoos-moroccan": "an octagonal Moroccan lantern: 168 pierced eight-point stars, an onion-dome lid, a hanging ring, brass finish",
 "fanoos-mini-set": "four mini lanterns (hexagonal, octagonal, onion-dome, cylindrical) with contrasting window panels and gold caps",
 "zeena-crescent-star": "a standing Ramadan crescent with an eight-point star hanging inside, on a dark base",
 "zeena-eid-sign": "the words عيد مبارك in Amiri calligraphy with a crescent and star, on an arched plaque with a raised frame",
 "zeena-bunting": "four pennants with raised crescent, star, lantern and mosque motifs",
 "zeena-countdown": "a mosque-silhouette board with 30 numbered peg holes and a crescent peg",
 "arabesque-girih-tile": "five girih tiles (decagon, pentagon, hexagon, bowtie, rhombus) with contrasting interlaced strapwork",
 "arabesque-alhambra-panel": "an eight-fold star-and-cross interlace after the Alhambra stucco and zellige",
 "arabesque-rosette-lamp": "an octagonal shade with pierced eight-point star rosettes ringed by small stars",
 "arabesque-mashrabiya": "a turned-bead mashrabiya lattice with an eight-point star medallion",
 "tray-dates": "an octagonal tray with a central khatam star compartment and eight radial compartments",
 "tray-moroccan": "a round tea tray with an engraved-look star rosette and a scalloped rim",
 "tray-crescent": "a crescent-shaped iftar tray with a star accent",
 "inv-astrolabe": "a working astrolabe: mater with degree scale, a plate projected for 21.4° N, an open rete with star pointers, an alidade",
 "inv-jazari-elephant": "al-Jazari's elephant clock: grey elephant, red howdah tower with arches, gold dome, mahout and bird finial",
 "inv-armillary": "an observatory armillary sphere: meridian, horizon, equator and ecliptic rings, polar axis, central earth, wooden stand",
 "inv-celestial-globe": "a deep-blue globe with gold equator, ecliptic and colure bands and gold star dots, on a gold stand with a meridian half-ring",
 "inv-qibla-compass": "a qibla dial with raised degree ticks, N/E/S/W letters, a compass recess and a rotating bezel with a Ka'ba-marked pointer",
 "inv-jazari-pump": "al-Jazari's twin-cylinder pump demonstrator: base with two opposed cylinders, crank wheel, two piston rods",
 "inv-ibn-firnas": "a feathered wing frame with a rider silhouette and feather ribs, on a slotted stand",
 "req-kaaba": "the Ka'ba: black kiswah, gold hizam band and gold door on the north-east face, grey marble shadharwan base",
 "req-green-dome": "the Green Dome: cream square base, octagonal drum, 16-rib pointed green dome, gold crescent finial",
 "req-ayat-kursi": "PENDING HUMAN TEXT REVIEW: Ayat al-Kursi (2:255) in verified script on a framed panel",
 "req-allah-muhammad": "two roundels with الله and محمد in Amiri Bold, raised borders",
 "req-4-quls": "PENDING HUMAN TEXT REVIEW: surahs 109, 112, 113 and 114 as four matching panels",
 "req-quran-stand": "a cross-lap rehal with a pierced eight-point star panel on each board",
 "req-tasbih": "a scalloped dish with a bead channel and a raised eight-point star centre",
 "req-mosque-shadow": "an octagonal lamp with four mosque silhouettes and four star cut-outs",
 "req-prayer-mat-keychain": "four keychains: prayer mat with mihrab arch, crescent and star, eight-point star, lantern",
}
# planned palettes for items whose generator is single-colour (or not generated): (name, hex, filament, regions)
PLANNED = {
 "fanoos-classic": [("Frame", "#d6b25c", "PLA Silk Gold", "base, window frames, lid, finial and ring"), ("Window panels", "#2f7fb8", "PLA Translucent Blue", "inset panels in each arch window (separate 1.2 mm insert bodies)")],
 "fanoos-moroccan": [("Body", "#c8963c", "PLA Silk Bronze", "pierced walls and lid"), ("Trim", "#1d1d1f", "PLA Matte Black", "base band, top collar and ring")],
 "fanoos-mini-set": [("Lanterns", "#d6b25c", "PLA Silk Gold", "bodies and caps"), ("Panels", "#b8322f", "PLA Matte Red", "raised side panels")],
 "arabesque-alhambra-panel": [("Back plate", "#e8dcc0", "PLA Matte Ivory", "4 mm plate"), ("Interlace", "#1f6f8b", "PLA Matte Teal", "raised star-and-cross bands above 4 mm (layer colour change)")],
 "arabesque-rosette-lamp": [("Shade", "#efe6cf", "PLA Translucent Natural", "walls (glows)"), ("Rims", "#d6b25c", "PLA Silk Gold", "top and bottom rims")],
 "arabesque-mashrabiya": [("Lattice", "#8a5a34", "PLA Wood-fill Walnut", "lattice and frame"), ("Medallion", "#d6b25c", "PLA Silk Gold", "centre star medallion face")],
 "tray-dates": [("Tray", "#6f4a2e", "PLA Wood-fill", "floor and walls"), ("Star", "#d6b25c", "PLA Silk Gold", "central star compartment walls")],
 "tray-moroccan": [("Tray", "#c4964f", "PLA Silk Brass", "tray body"), ("Rosette", "#1f5f8b", "PLA Matte Blue", "raised rosette top layers")],
 "tray-crescent": [("Tray", "#d6b25c", "PLA Silk Gold", "crescent tray"), ("Star", "#f2ead8", "PLA Matte Ivory", "star accent")],
 "inv-jazari-pump": [("Base", "#8a5a34", "PLA Wood-fill", "base and cylinders"), ("Mechanism", "#c4964f", "PLA Silk Brass", "wheel, pin and rods (separate parts)")],
 "inv-qibla-compass": [("Dial", "#f2ead8", "PLA Matte Ivory", "dial disc"), ("Markings", "#1d1d1f", "PLA Matte Black", "raised ticks and letters (layer change at 9 mm)"), ("Bezel", "#d6b25c", "PLA Silk Gold", "rotating bezel (separate part)")],
 "inv-ibn-firnas": [("Wing", "#efe6cf", "PLA Matte Ivory", "wing frame"), ("Ribs", "#8a5a34", "PLA Wood-fill", "raised feather ribs (layer change at 3 mm)"), ("Stand", "#1d1d1f", "PLA Matte Black", "stand (separate part)")],
 "req-quran-stand": [("Board A", "#8a5a34", "PLA Wood-fill Walnut", "board A"), ("Board B", "#c49a6c", "PLA Wood-fill Light", "board B (contrasting X)")],
 "req-tasbih": [("Dish", "#3c6e5a", "PLA Matte Green", "dish body"), ("Star", "#d6b25c", "PLA Silk Gold", "raised star above 3 mm")],
 "req-mosque-shadow": [("Shade", "#efe6cf", "PLA Translucent Natural", "walls"), ("Rims", "#1d1d1f", "PLA Matte Black", "base and top rims")],
 "hassan-ii": [("Stone", "#efe6cf", "PLA Matte Ivory", "walls"), ("Zellige", "#1f7a5a", "PLA Matte Green", "minaret panels and roofs")],
 "sheikh-zayed": [("Marble", "#f5f5f2", "PLA Matte White", "walls, domes, minarets"), ("Gold", "#d6b25c", "PLA Silk Gold", "finials")],
 "faisal-mosque": [("Concrete", "#e6e3dc", "PLA Matte White", "hall and minarets"), ("Accents", "#8c8f94", "PLA Matte Grey", "base and tips")],
 "istiqlal": [("Walls", "#f2f0ea", "PLA Matte White", "hall and dome"), ("Steel", "#b8bcc2", "PLA Silk Silver", "minaret spire")],
 "req-ayat-kursi": [("Panel", "#1d1d1f", "PLA Matte Black", "panel"), ("Text", "#d6b25c", "PLA Silk Gold", "verified calligraphy (pending review)")],
 "req-4-quls": [("Panels", "#f2ead8", "PLA Matte Ivory", "four panels"), ("Text", "#1f5f8b", "PLA Matte Blue", "verified calligraphy (pending review)")],
}
KEYNAME = {"base": ("Base", "plinth / ground plate / back plate"), "stone": ("Stone walls", "walls, arcades, minaret shafts"), "walls": ("Walls", "walls, arcades, minaret shafts"),
  "building": ("Building", "walls, arcades, minaret shafts"), "marble": ("White marble", "domes, minarets and marble inlay"), "lead": ("Lead domes", "domes, half-domes and minaret caps"),
  "roof": ("Roofs", "roofs and domes"), "dome": ("Dome", "main dome"), "gold": ("Gold", "finials, crescents, bands and door"), "metal": ("Metal finials", "finials, crescents and dome caps"),
  "tips": ("Minaret tips", "minaret tops and finials"), "tile": ("Glazed tile", "tiled domes, portals and bands"), "green": ("Green dome", "the green dome and drum"),
  "red": ("Red sandstone", "sandstone walls and gateways"), "brick": ("Brick", "brick walls and minaret"), "mud": ("Mud plaster", "mud-plaster walls, towers and toron beams"),
  "black": ("Kiswah", "black kiswah cloth"), "relief": ("Raised details", "raised lettering, numbers and motifs above the colour-change height"),
  "text": ("Lettering", "raised calligraphy, frame and crescent"), "plate": ("Plate", "background plate"), "moon": ("Crescent", "crescent and star"),
  "flag": ("Pennants", "pennant plates"), "motif": ("Motifs", "raised motifs"), "rings": ("Rings", "rings, axis and earth"), "stand": ("Stand", "stand and pedestal"),
  "globe": ("Globe", "sphere, bands and stars"), "grey": ("Elephant", "elephant and plinth"), "strap": ("Strapwork", "interlaced strap bands"), "tile_g": ("Tiles", "tile faces")}
def hexc(c): return "#%02x%02x%02x" % tuple(c[:3])
def filament(key, c):
    r, g, b = c[:3]
    if key in ("gold", "metal") or (r > 190 and g > 150 and b < 110): return "PLA Silk Gold"
    if max(r, g, b) < 40: return "PLA Matte Black"
    if r > 225 and g > 215 and b > 190: return "PLA Matte Ivory White"
    if g > r + 30 and g > b: return "PLA Matte Emerald Green"
    if b > r + 60: return "PLA Matte Turquoise" if g > 120 else "PLA Matte Royal Blue"
    if r > g + 40 and r > 150 and g < 100: return "PLA Matte Brick Red"
    if abs(r - g) < 12 and abs(g - b) < 14: return "PLA Matte Light Grey" if r > 140 else "PLA Matte Slate Grey"
    if r > 200 and g > 180: return "PLA Matte Sand Beige"
    return "PLA Matte Terracotta" if r - b > 60 else "PLA Matte Stone"

models = json.load(open(os.path.join(ROOT, "site/data/models.json")))
os.makedirs(os.path.join(ROOT, "research/multicolor-prompts"), exist_ok=True)
HOLD = {"hassan-ii", "sheikh-zayed", "faisal-mosque", "istiqlal", "req-ayat-kursi", "req-4-quls"}
idx = ["# Multicolour generation prompts", "", "One distinct prompt per catalogue item (tools/multicolor_plan.py). 'real' = the website preview's colour bodies come from the generator's disjoint colour solids; 'planned' = palette only, geometry still to be modelled.", "", "| Item | Geometry | Parts | Status |", "|---|---|---|---|"]
for m in models:
    i = m["id"]; parts = []; real = False
    rp = os.path.join(a.private, i, "gen", "generator-report.json")
    cols = json.load(open(rp)).get("colors", {}) if os.path.exists(rp) else {}
    if i == "masjid-al-haram":
        parts = [{"name": "Ka'ba", "material": "kaaba", "color": "#18181a", "filament": "PLA Matte Black", "regions": "the Ka'ba"},
                 {"name": "Gold", "material": "gold", "color": "#d6b25c", "filament": "PLA Silk Gold", "regions": "hizam band, minaret tops and crescents"},
                 {"name": "Plaza", "material": "base", "color": "#a8a8ac", "filament": "PLA Matte Light Grey", "regions": "mataf and plaza"},
                 {"name": "Buildings", "material": "building", "color": "#efe9dc", "filament": "PLA Matte Ivory White", "regions": "arcades, expansions and minarets"}]
        real = True
    elif len(cols) > 1 and m.get("preview"):
        for n, (k, c) in enumerate(cols.items()):
            nm, rg = KEYNAME.get(k, (k.title(), k))
            parts.append({"name": nm, "material": f"part{n}", "color": hexc(c), "filament": filament(k, c), "regions": rg})
        real = True
    else:
        parts = [{"name": n, "material": None, "color": h, "filament": f, "regions": r} for n, h, f, r in PLANNED.get(i, [])]
    assert parts, f"no palette for {i}"
    status = "on-hold" if i in HOLD else "available" if m.get("multicolor", {}).get("listings") else "in-preparation"
    m["multicolor"] = {"status": status, "geometry": "real" if real else "planned", "parts": parts, "listings": m.get("multicolor", {}).get("listings", {})}
    sizes = "main file within 170 × 170 × 170 mm (Bambu A1 mini and larger), large file within 210 × 210 × 240 mm" if m["category"] in ("Mosques", "Most requested", "Inventions") else "native size within a 180 mm bed; kits split into parts that each fit"
    body_list = "\n".join(f"{n + 1}. **{p['name']}** ({p['color']}, {p['filament']}): {p['regions']}." for n, p in enumerate(parts))
    txt = f"""# {m['name']}: multicolour generation prompt

Status: {status}{' (rights or text review; do not generate for sale)' if i in HOLD else ''}. Geometry: {'real colour bodies exist in the generator' if real else 'planned palette; colour bodies still to be modelled'}.

## Prompt
High-detail, faithful, stylised 3D-printable model of {m['name']}{', ' + m['location'] if m.get('location') else ''}. Show {MOTIFS[i]}.
Build it as {len(parts)} separate printable colour bodies, one filament each:
{body_list}

Colour boundaries follow real architectural or design edges (cornices, drum bases, roof eaves, frame edges, or one horizontal colour-change plane for flat pieces). Each boundary is a clean planar or edge-following cut. Leave no colour island smaller than 2 × 2 mm and no stripe thinner than 1.2 mm.
Alignment: all bodies share one origin, millimetre units, Z up and a flat base. Bodies touch exactly, with no overlap and no gap (boolean-disjoint), so they load as one multi-part object in Bambu Studio, OrcaSlicer or PrusaSlicer.
Printability: {sizes}. Each body must be a closed manifold solid. Walls at least 0.8 mm (1.2 mm preferred), features at least 1.0 mm, overhangs of 45° or less, no floating parts, at most 4 colours (AMS lite / CFS), and no text except the verified lettering named above. Avoid many thin colour alternations (purge waste).
Deliverables: one STL per colour body plus a 3MF with the filament assignments, and a single-body STL of the same model for one-colour printing.
"""
    open(os.path.join(ROOT, "research/multicolor-prompts", i + ".md"), "w").write(txt)
    idx.append(f"| [{m['name']}]({i}.md) | {m['multicolor']['geometry']} | {len(parts)} | {status} |")
open(os.path.join(ROOT, "research/multicolor-prompts/README.md"), "w").write("\n".join(idx) + "\n")
json.dump(models, open(os.path.join(ROOT, "site/data/models.json"), "w"), ensure_ascii=False, indent=1)
open(os.path.join(ROOT, "site/data/models.json"), "a").write("\n")
from collections import Counter
print(Counter((m["multicolor"]["geometry"], m["multicolor"]["status"]) for m in models))
