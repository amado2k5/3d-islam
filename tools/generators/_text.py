"""Shaped Arabic/Latin text to shapely polygons (HarfBuzz shaping + fontTools outlines). Fonts are OFL
(Amiri: https://github.com/aliftype/amiri). Set FONT_DIR or put the TTFs in ~/fonts or /workspace/fonts."""
import os, glob
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen
from shapely.geometry import Polygon
from shapely.ops import unary_union
from shapely import affinity

def font_path(name="Amiri-Regular.ttf"):
    for d in [os.environ.get("FONT_DIR", ""), os.path.expanduser("~/fonts"), "/workspace/fonts"]:
        hits = glob.glob(os.path.join(d, "**", name), recursive=True) if d else []
        if hits: return hits[0]
    raise SystemExit(f"font {name} not found; download Amiri (OFL) and set FONT_DIR")

class _Flat(BasePen):
    def __init__(self, gs):
        super().__init__(gs); self.contours = []; self.cur = []
    def _moveTo(self, p): self.cur = [p]
    def _lineTo(self, p): self.cur.append(p)
    def _curveToOne(self, a, b, c):
        p0 = self.cur[-1]
        for i in range(1, 9):
            t = i / 8; u = 1 - t
            self.cur.append((u**3*p0[0]+3*u*u*t*a[0]+3*u*t*t*b[0]+t**3*c[0], u**3*p0[1]+3*u*u*t*a[1]+3*u*t*t*b[1]+t**3*c[1]))
    def _qCurveToOne(self, a, b):
        p0 = self.cur[-1]
        for i in range(1, 7):
            t = i / 6; u = 1 - t
            self.cur.append((u*u*p0[0]+2*u*t*a[0]+t*t*b[0], u*u*p0[1]+2*u*t*a[1]+t*t*b[1]))
    def _closePath(self):
        if len(self.cur) > 2: self.contours.append(self.cur)
        self.cur = []
    _endPath = _closePath

def text_shape(text, height, font="Amiri-Regular.ttf", direction=None):
    """Return (shapely geometry scaled so the ink height is height mm, centred on 0,0; list of glyph names)."""
    fp = font_path(font)
    blob = hb.Blob.from_file_path(fp); face = hb.Face(blob); f = hb.Font(face)
    buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
    if direction: buf.direction = direction
    hb.shape(f, buf, {"kern": True, "liga": True})
    tt = TTFont(fp); order = tt.getGlyphOrder(); gs = tt.getGlyphSet()
    x = 0; shapes = []; names = []
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        name = order[info.codepoint]; names.append(name)
        pen = _Flat(gs); gs[name].draw(pen)
        g = None
        for c in pen.contours:
            p = Polygon(c).buffer(0)
            g = p if g is None else g.symmetric_difference(p)
        if g is not None and not g.is_empty:
            shapes.append(affinity.translate(g, x + pos.x_offset, pos.y_offset))
        x += pos.x_advance
    geo = unary_union(shapes)
    b = geo.bounds; s = height / (b[3] - b[1])
    geo = affinity.scale(geo, s, s, origin=(0, 0))
    b = geo.bounds
    return affinity.translate(geo, -(b[0] + b[2]) / 2, -(b[1] + b[3]) / 2), names
