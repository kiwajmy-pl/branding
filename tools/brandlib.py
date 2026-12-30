"""Vector helpers for the brand proposals: text -> SVG outlines with per-letter control."""
from io import BytesIO
import math
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.misc.transform import Transform

_cache = {}


def load(path, axes=None):
    key = (path, tuple(sorted((axes or {}).items())))
    if key not in _cache:
        f = TTFont(path)
        if axes and "fvar" in f:
            f = instancer.instantiateVariableFont(f, axes)
        buf = BytesIO()
        f.save(buf)
        data = buf.getvalue()
        _cache[key] = (TTFont(BytesIO(data)), hb.Font(hb.Face(data)))
    return _cache[key]


def _contours(glyphset, name):
    rec = DecomposingRecordingPen(glyphset)
    glyphset[name].draw(rec)
    out, cur = [], []
    for op, args in rec.value:
        cur.append((op, args))
        if op in ("closePath", "endPath"):
            out.append(cur)
            cur = []
    return out


def _bounds(glyphset, contour):
    bp = BoundsPen(glyphset)
    for op, args in contour:
        getattr(bp, op)(*args)
    return bp.bounds


def wordmark(path, text, size, axes=None, tracking=0.0, per=None, drop_dots=True, skew=0.0):
    """Outline `text`. Returns dict(paths=[(char, d)], dots=[(char, cx, cy, r)], w, h, asc, xh).

    per: {index: dict(rot=deg, dy=px, dx=px)} per-letter tweaks; rotation is about the letter's centre.
    drop_dots: remove the dot of i, j and ! and report where it was (so a ball can be drawn there).
    Coordinates: x right, y down, baseline at y = asc.
    """
    tt, hbf = load(path, axes)
    gs = tt.getGlyphSet()
    upm = tt["head"].unitsPerEm
    s = size / upm
    os2 = tt["OS/2"]
    xh = getattr(os2, "sxHeight", 0) or upm * 0.5
    caph = getattr(os2, "sCapHeight", 0) or upm * 0.7
    asc = caph * s * 1.25
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(hbf, buf, {"kern": True, "liga": False})
    order = tt.getGlyphOrder()
    x = 0.0
    paths, dots = [], []
    for i, (info, pos) in enumerate(zip(buf.glyph_infos, buf.glyph_positions)):
        ch = text[info.cluster]
        name = order[info.codepoint]
        tw = (per or {}).get(i, {})
        cons = _contours(gs, name)
        gx = x + pos.x_offset * s + tw.get("dx", 0.0)
        adv = pos.x_advance * s
        # pivot: middle of the advance, half the x-height
        px, py = gx + adv / 2, asc - xh * s / 2 + tw.get("dy", 0.0)
        t = Transform()
        t = t.translate(px, py).rotate(math.radians(tw.get("rot", 0.0))).translate(-px, -py)
        t = t.translate(gx, asc + tw.get("dy", 0.0))
        if skew:
            t = t.skew(math.radians(-skew), 0)
        t = t.scale(s, -s)
        dot = None
        if drop_dots and ch in "ij!" and len(cons) >= 2:
            bs = [_bounds(gs, c) for c in cons]
            idx = max(range(len(cons)), key=lambda k: bs[k][1]) if ch in "ij" else min(range(len(cons)), key=lambda k: bs[k][3])
            b = bs[idx]
            cx, cy = t.transformPoint(((b[0] + b[2]) / 2, (b[1] + b[3]) / 2))
            dots.append((ch, cx, cy, (b[2] - b[0]) / 2 * s, tw.get("rot", 0.0)))
            cons = [c for k, c in enumerate(cons) if k != idx]
        sp = SVGPathPen(gs, ntos=lambda v: f"{v:.1f}")
        tp = TransformPen(sp, t)
        for c in cons:
            for op, args in c:
                getattr(tp, op)(*args)
        paths.append((ch, sp.getCommands()))
        x += adv + tracking * size
    return dict(paths=paths, dots=dots, w=x - tracking * size, h=asc + abs(os2.sTypoDescender) * s, asc=asc, xh=xh * s, cap=caph * s)


def ball(cx, cy, r, fill, ink, uid, stroke=None):
    """Flat football: disc, centre pentagon, five seams, five rim patches. Reads as a plain dot when small."""
    def pt(a, d):
        return cx + d * r * math.sin(math.radians(a)), cy - d * r * math.cos(math.radians(a))
    pent = " ".join("%.1f,%.1f" % pt(72 * k, 0.40) for k in range(5))
    seams = "".join('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (*pt(72 * k, 0.40), *pt(72 * k, 0.80)) for k in range(5))
    rim = ""
    for k in range(5):
        a = 72 * k
        pts = [pt(a - 17, 1.1), pt(a - 13, 0.80), pt(a, 0.72), pt(a + 13, 0.80), pt(a + 17, 1.1)]
        rim += '<polygon points="%s"/>' % " ".join("%.1f,%.1f" % p for p in pts)
    sw = max(r * 0.07, 1.2)
    out = f'<clipPath id="{uid}"><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}"/></clipPath>'
    out += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}"/>'
    out += f'<g clip-path="url(#{uid})" fill="{ink}" stroke="{ink}" stroke-width="{sw:.1f}" stroke-linejoin="round"><polygon points="{pent}"/>{seams}{rim}</g>'
    if stroke:
        out += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="none" stroke="{stroke}" stroke-width="{sw * 1.6:.1f}"/>'
    return out


def lum(hexc):
    r, g, b = (int(hexc[i:i + 2], 16) / 255 for i in (1, 3, 5))
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def contrast(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def place(dot, scale=1.0, gap=0.0):
    """Grow a reported dot and push it away from its letter so the gap stays open. Returns (cx, cy, r)."""
    ch, cx, cy, r, rot = dot
    rr = r * scale
    shift = (rr - r) + gap
    a = math.radians(rot)
    ux, uy = math.sin(a), -math.cos(a)  # the letter's "up" after rotation
    if ch == "!":
        ux, uy = -ux, -uy
    return cx + ux * shift, cy + uy * shift, rr
