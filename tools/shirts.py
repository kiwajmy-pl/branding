"""Drawing of the Kiwajmy! shirt, front and back, for the illustrated guide (used by brandbook.py)."""
import json
import os
import re

from brandlib import place, wordmark

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
A_FONT = os.path.join(ROOT, "fonts", "anybody", "Anybody[wdth,wght].ttf")
INSTR = os.path.join(ROOT, "fonts", "instrumentsans", "InstrumentSans[wdth,wght].ttf")
with open(os.path.join(ROOT, "tokens.json"), encoding="utf-8") as f:
    INK_NAMES = {v["hex"].upper(): v["name"].lower() for v in json.load(f)["color"].values()}
_uid = [0]


def uid():
    _uid[0] += 1
    return f"u{_uid[0]}"


def svg(inner, w, h, width=None, extra=""):
    width = width or w
    return f'<svg {extra} width="{width:.0f}" height="{h * width / w:.0f}" viewBox="0 0 {w:.0f} {h:.0f}" xmlns="http://www.w3.org/2000/svg">{inner}</svg>'


def paths(m, fill):
    return "".join(f'<path d="{d}" fill="{fill}"/>' for _, d in m["paths"])


def logo_a(fill, dot, size=160, pad=0.22):
    m = wordmark(A_FONT, "Kiwajmy!", size, axes={"wght": 900, "wdth": 125})
    p, top = size * pad, size * 0.30   # room for the hopping ball
    g = f'<g transform="translate({p:.1f},{p + top:.1f})">' + paths(m, fill)
    for k, d in enumerate(m["dots"]):
        lift = {0: 0.02, 1: 0.20}.get(k, 0.0) * size if d[0] != "!" else 0.0
        cx, cy, r = place(d, 1.22, size * 0.035 + lift)
        g += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{dot}"/>'
    return g + "</g>", m["w"] + 2 * p, m["h"] + 2 * p + top


def crest_a(bg, ring, fill, dot, size=300):
    m = wordmark(A_FONT, "K!", size * 0.50, axes={"wght": 900, "wdth": 110})
    c = size / 2
    g = f'<circle cx="{c}" cy="{c}" r="{c}" fill="{bg}"/><circle cx="{c}" cy="{c}" r="{c * 0.86:.1f}" fill="none" stroke="{ring}" stroke-width="{size * 0.022:.1f}"/>'
    ox, oy = c - m["w"] / 2 + size * 0.01, c - m["asc"] + m["cap"] / 2 - size * 0.0
    g += f'<g transform="translate({ox:.1f},{oy:.1f})">' + paths(m, fill)
    for d in m["dots"]:
        cx, cy, r = place(d, 1.3, size * 0.012)
        g += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{dot}"/>'
    g += "</g>"
    return g, size, size


# ---------------------------------------------------------------- the garment
FRONT = "M150,38 Q200,96 250,38 L330,66 L394,150 L338,184 L312,152 L314,420 Q200,430 86,420 L88,152 L62,184 L6,150 L70,66 Z"
BACK = "M150,38 Q200,58 250,38 L330,66 L394,150 L338,184 L312,152 L314,420 Q200,430 86,420 L88,152 L62,184 L6,150 L70,66 Z"
SEAM = "#00000026"
EDGE = "#0E163355"


def shade(hexc, k):
    return "#%02X%02X%02X" % tuple(round(int(hexc[i:i + 2], 16) * k) for i in (1, 3, 5))


def cuffs(colour, a, b):
    """A band across both sleeve ends, between a and b px from the edge."""
    nx, ny = -0.519, -0.855   # from the sleeve end towards the shoulder
    dx, dy = -0.855, 0.519    # along the sleeve end
    p1, p2 = (394 - dx * 12, 150 - dy * 12), (338 + dx * 12, 184 + dy * 12)
    pts = [(p1[0] + nx * a, p1[1] + ny * a), (p2[0] + nx * a, p2[1] + ny * a), (p2[0] + nx * b, p2[1] + ny * b), (p1[0] + nx * b, p1[1] + ny * b)]
    right = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    left = " ".join(f"{400 - x:.1f},{y:.1f}" for x, y in pts)
    return f'<polygon points="{right}" fill="{colour}"/><polygon points="{left}" fill="{colour}"/>'


def shirt(view, body, art="", collar=None, trim="", width=400):
    """Flat drawing of a T-shirt, 400x440. art and trim are clipped to the body; trim is garment construction, not print."""
    d = FRONT if view == "front" else BACK
    cid = uid()
    collar = collar or shade(body, 0.84)
    g = f'<clipPath id="{cid}"><path d="{d}"/></clipPath>'
    if view == "front":   # the inside of the back, seen through the neck opening
        g += f'<path d="M150,38 Q200,58 250,38 Q200,96 150,38 Z" fill="{shade(body, 0.68)}"/>'
        g += '<rect x="191" y="50" width="18" height="9" rx="1.5" fill="#FFFFFFCC"/>'
        g += f'<path d="M150,38 Q200,58 250,38" fill="none" stroke="{collar}" stroke-width="7"/>'
    g += f'<path d="{d}" fill="{body}"/>'
    g += f'<g clip-path="url(#{cid})">{trim}{art}</g>'
    g += f'<g fill="none" stroke="{SEAM}" stroke-width="1.5"><path d="M330,66 Q316,108 312,152"/><path d="M70,66 Q84,108 88,152"/><path d="M87,411 Q200,421 313,411"/></g>'
    g += f'<path d="{d}" fill="none" stroke="{EDGE}" stroke-width="1.5" stroke-linejoin="round"/>'
    neck = "M150,38 Q200,96 250,38" if view == "front" else "M150,38 Q200,58 250,38"
    g += f'<path d="{neck}" fill="none" stroke="{collar}" stroke-width="10"/>'
    g += f'<path d="{neck}" fill="none" stroke="{EDGE}" stroke-width="1" transform="translate(0,5.5)" opacity=".5"/>'
    return svg(g, 400, 440, width)


def put(art, cx, cy, width):
    g, w, h = art[:3]
    s = width / w
    return f'<g transform="translate({cx - w * s / 2:.1f},{cy - h * s / 2:.1f}) scale({s:.4f})">{g}</g>'


def label(font, text, fill, cap, cx, cy, axes=None, maxw=None, tracking=0.0, per=None, dot=None, outline=None):
    """Text as outlines, centred on (cx, cy) by its capital height `cap` px."""
    m = wordmark(font, text, 100, axes=axes, tracking=tracking, per=per, drop_dots=bool(dot))
    s = cap / m["cap"]
    if maxw and m["w"] * s > maxw:
        s = maxw / m["w"]
    g = paths(m, fill)
    if outline:   # (colour, px on the shirt): a sticker-style edge behind the letters
        g = f'<g stroke="{outline[0]}" stroke-width="{2 * outline[1] / s:.1f}" stroke-linejoin="round">{paths(m, outline[0])}</g>' + g
    for d in m["dots"]:
        x, y, r = place(d, 1.2, 3)
        g += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{dot}"/>'
    return f'<g transform="translate({cx - m["w"] * s / 2:.1f},{cy - (m["asc"] - m["cap"] / 2) * s:.1f}) scale({s:.4f})">{g}</g>'


def inks(art, body):
    """Print colours used in `art`, in palette order. The shirt's own colour is no ink (knock-out)."""
    found = {c.upper() for c in re.findall(r"#[0-9A-Fa-f]{6}\b", art)} - {body.upper()}
    unknown = found - set(INK_NAMES)
    assert not unknown, f"colour outside the palettes: {unknown}"
    return [c for c in INK_NAMES if c in found]


def ink_line(side, art, body):
    cs = inks(art, body)
    n = len(cs)
    word = "kolor" if n == 1 else "kolory" if 2 <= n <= 4 else "kolorów"
    chips = "".join(f'<span class="ink"><i style="background:{c}"></i>{INK_NAMES[c]}</span>' for c in cs)
    return f'<div class="inks"><b>{side}: {n} {word}</b>{chips}</div>'


# ---------------------------------------------------------------- the Kiwajmy! shirt, name and number on the back
def shirt_a(body, text, dot, crest, collar, cuff_wide, cuff_thin, name, num):
    """crest = (bg, ring, letters) of the round K! mark."""
    front = put(crest_a(crest[0], crest[1], crest[2], dot), 263, 116, 46)
    front += put(logo_a(text, dot), 200, 188, 196)
    back = "".join(f'<circle cx="{x}" cy="88" r="5.5" fill="{dot}"/>' for x in (182, 200, 218))
    back += label(A_FONT, name, text, 21, 200, 126, axes={"wght": 900, "wdth": 100}, tracking=0.08, maxw=176)
    back += label(A_FONT, num, text, 150, 200, 252, axes={"wght": 900, "wdth": 70}, maxw=196)
    back += label(INSTR, "kiwajmy.pl", text, 8.5, 200, 388, axes={"wght": 700, "wdth": 100}, tracking=0.03)
    trim = cuffs(cuff_wide, 0, 13) + cuffs(cuff_thin, 17, 21)
    return dict(body=body, collar=collar, trim=trim, front=front, back=back)


def pair(s, width):
    return tuple(shirt(v, s["body"], s[v], s["collar"], s["trim"], width) for v in ("front", "back"))
