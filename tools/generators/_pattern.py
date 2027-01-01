"""2D geometric helpers (shapely) for islam.museum flat and decorative generators: stars, lattices,
crescents and polygon extrusion into trimesh solids."""
import math
import numpy as np, trimesh
from shapely.geometry import Polygon, Point, box as sbox, MultiPolygon
from shapely.ops import unary_union
from shapely import affinity

def star(n, r_out, r_in, x=0.0, y=0.0, rot=0.0):
    pts = []
    for k in range(2 * n):
        r = r_out if k % 2 == 0 else r_in
        a = math.pi * k / n + math.radians(rot) + math.pi / 2
        pts.append((x + r * math.cos(a), y + r * math.sin(a)))
    return Polygon(pts)

def khatam(r, x=0.0, y=0.0, rot=0.0):
    """8-point star made of two overlapping squares (the Rub el Hizb / khatam shape)."""
    s = r / math.sqrt(2)
    sq = sbox(-s, -s, s, s)
    return affinity.translate(affinity.rotate(unary_union([sq, affinity.rotate(sq, 45, origin=(0, 0))]), rot, origin=(0, 0)), x, y)

def crescent(r, inner_r, offset, x=0.0, y=0.0, rot=0.0):
    c = Point(0, 0).buffer(r, 128).difference(Point(offset, 0).buffer(inner_r, 128))
    return affinity.translate(affinity.rotate(c, rot, origin=(0, 0)), x, y)

def regular(n, r, x=0.0, y=0.0, rot=0.0):
    return Polygon([(x + r * math.cos(2 * math.pi * k / n + math.radians(rot)), y + r * math.sin(2 * math.pi * k / n + math.radians(rot))) for k in range(n)])

def lattice(shape_fn, w, h, pitch, stagger=False):
    out = []
    ny, nx = int(h // pitch) + 2, int(w // pitch) + 2
    for j in range(-ny, ny + 1):
        for i in range(-nx, nx + 1):
            x = i * pitch + (pitch / 2 if stagger and j % 2 else 0)
            out.append(shape_fn(x, j * pitch))
    return unary_union(out)

def extrude(geom, h, z0=0.0):
    """Extrude a shapely (Multi)Polygon into one trimesh solid."""
    polys = list(geom.geoms) if isinstance(geom, MultiPolygon) else [geom]
    ms = [trimesh.creation.extrude_polygon(p, h) for p in polys if p.area > 1e-6]
    m = trimesh.util.concatenate(ms)
    m.apply_translation([0, 0, z0])
    return m

def min_width_ok(geom, w):
    """True if every part of geom survives an inward offset of w/2 (no bar thinner than w)."""
    shrunk = geom.buffer(-w / 2 + 1e-3)
    return not shrunk.is_empty and abs(shrunk.buffer(w / 2).area - geom.area) / geom.area < 0.02
