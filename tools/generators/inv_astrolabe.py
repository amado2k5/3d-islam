#!/usr/bin/env python3
"""Reproducible parametric printable model: working planispheric astrolabe kit for latitude 21.4 N (Makkah).

Parts: mater (110 mm, raised limb with 10-degree ticks and throne with hanging ring), plate (tympan) engraved with
the stereographic projection of the horizon, almucantars every 10 degrees, the equator and both tropics for
latitude 21.4 N, a rete (open fretwork with the ecliptic ring and 8 star pointers) and an alidade with sight vanes.
A 4.4 mm centre hole takes an M4 bolt or the printed pin. Projection: R_cap = R_eq * tan((90 + 23.44) / 2).
Stylised; star pointers are decorative approximations, not a precision instrument.
Usage: python3 tools/generators/inv_astrolabe.py --out ~/private-3d/inv-astrolabe/gen"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import *
from _pattern import *
from shapely.geometry import Polygon, Point, LineString, box as sbox
from shapely.ops import unary_union
from shapely import affinity

OUT = private_out("~/private-3d/inv-astrolabe/gen")
LAT = math.radians(21.4); EPS = math.radians(23.44)
R_PLATE = 48.0
R_EQ = 44.0 / math.tan(math.radians(90 + 23.44) / 2)        # tropic of Capricorn at 44 mm
t = lambda a: math.tan(a / 2)
HOLE = Point(0, 0).buffer(2.2, resolution=24)
def ringg(cx, cy, r, w): return Point(cx, cy).buffer(r + w / 2, resolution=64).difference(Point(cx, cy).buffer(r - w / 2, resolution=64))
# mater
limb = Point(0, 0).buffer(55, resolution=96)
throne = unary_union([Polygon([(-12, 50), (12, 50), (6, 64), (-6, 64)]), Point(0, 64).buffer(6.5)])
mater_base = extrude(unary_union([limb, throne]).difference(Point(0, 64).buffer(3.0)).difference(HOLE), 3.0)
ticks = unary_union([affinity.rotate(sbox(-0.6, 49.5, 0.6, 54.0), 10 * k, origin=(0, 0)) for k in range(36)])
rim = extrude(Point(0, 0).buffer(55).difference(Point(0, 0).buffer(R_PLATE + 0.5)), 2.6, 3.0)
mater = subtract(union([mater_base, rim]), [extrude(ticks.intersection(Point(0, 0).buffer(55).difference(Point(0,0).buffer(R_PLATE + 0.5))), 1.0, 4.8),
                                            blk(3.6, 2.6, 3.0, 0, R_PLATE + 1.2, 3.0)])   # key notch under the throne: stops the plate turning
# plate: grooves 0.8 wide, 0.6 deep
disc = Point(0, 0).buffer(R_PLATE, resolution=96)
lines = [ringg(0, 0, R_EQ, 0.8), ringg(0, 0, 44.0, 0.8), ringg(0, 0, R_EQ * t(math.pi / 2 - EPS), 0.8),
         LineString([(0, -R_PLATE), (0, R_PLATE)]).buffer(0.4), LineString([(-R_PLATE, 0), (R_PLATE, 0)]).buffer(0.4)]
for alt in range(0, 90, 10):
    h = math.radians(alt)
    cy = R_EQ * math.cos(LAT) / (math.sin(LAT) + math.sin(h)); r = R_EQ * math.cos(h) / (math.sin(LAT) + math.sin(h))
    lines.append(ringg(0, cy, r, 0.8))
grooves = unary_union(lines).intersection(Point(0, 0).buffer(R_PLATE - 1.2)).difference(Point(0, 0).buffer(4.0))
plate = union([extrude(disc.difference(HOLE), 2.0), extrude(grooves.buffer(0.1), 0.6, 2.0),
               blk(3.0, 2.4, 2.0, 0, R_PLATE + 0.6, 0)])      # key tab (0.3 mm side clearance in the mater notch)
# rete
ecl_c = R_EQ * (t(math.pi / 2 + EPS) - t(math.pi / 2 - EPS)) / 2; ecl_r = R_EQ * (t(math.pi / 2 + EPS) + t(math.pi / 2 - EPS)) / 2
fret = [ringg(0, 0, 45.0, 3.0), ringg(0, -ecl_c, ecl_r, 3.0), Point(0, 0).buffer(5.0),
        LineString([(0, -45), (0, 45)]).buffer(1.4), LineString([(-45, 0), (45, 0)]).buffer(1.4)]
for k, (ang, rr) in enumerate([(20, 30), (65, 36), (110, 26), (150, 38), (200, 33), (245, 28), (290, 37), (335, 24)]):
    a = math.radians(ang)
    tip = (rr * math.cos(a), rr * math.sin(a)); base = ((rr + 8) * math.cos(a), (rr + 8) * math.sin(a))
    n = (-math.sin(a) * 2.2, math.cos(a) * 2.2)
    fret.append(unary_union([Point(*tip).buffer(1.0), LineString([(base[0] + n[0], base[1] + n[1]), (base[0] - n[0], base[1] - n[1])]).buffer(0.6)]).convex_hull)
    fret.append(LineString([base, (45 * math.cos(a), 45 * math.sin(a))]).buffer(1.3))
rete = extrude(unary_union(fret).intersection(Point(0, 0).buffer(46.5)).difference(HOLE), 2.0)
# alidade and pin
ali = extrude(unary_union([sbox(-50, -3.5, 50, 3.5), Point(0, 0).buffer(6)]).difference(HOLE), 2.4)
vanes = [blk(2.4, 7, 9, -44, 0, 2.4), blk(2.4, 7, 9, 44, 0, 2.4)]
ali = subtract(union([ali] + vanes), [cyl(0.9, 20, -44, 0, 6.5, 16) if False else at(trimesh.creation.cylinder(radius=1.0, height=100, sections=16, transform=trimesh.transformations.rotation_matrix(math.pi / 2, [0, 1, 0])), 0, 0, 7.5)])
pin = union([cyl(4.5, 2.0, 0, 0, 0, 32), cyl(2.0, 11.0, 0, 0, 2.0, 32)])
finish_pieces("inv-astrolabe", {"mater": [mater], "plate": [plate], "rete": [rete], "alidade": [ali], "pin": [pin]}, OUT,
              {"latitude_deg": 21.4, "almucantar_step_deg": 10, "star_pointers": 8, "centre_hole_mm": 4.4}, relief_z=2.0)
