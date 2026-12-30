# /// script
# requires-python = ">=3.11"
# dependencies = ["fonttools", "uharfbuzz", "brotli"]
# ///
"""Builds the brand files from tokens.json: static fonts, web fonts, logo SVGs, logo geometry, tokens.css.

Run from the repo root:  uv run tools/build_brand.py   then  bash tools/export.sh   (PNG files, needs Chrome); social graphics: tools/social_*.py
tokens.json is the only place where colours, fonts and logo settings are decided.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from fontTools.pens.boundsPen import BoundsPen
from fontTools.svgLib.path import parse_path
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

from brandlib import wordmark, place

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
TOK = json.load(open(os.path.join(ROOT, "tokens.json"), encoding="utf-8"))
COL = {k: v["hex"] for k, v in TOK["color"].items()}
SIZE = 400.0  # drawing size of the logo outlines; files are vector, so only precision depends on it


def p(*parts):
    return os.path.join(ROOT, *parts)


# ---------------------------------------------------------------- fonts
def fonts():
    os.makedirs(p("fonts", "static"), exist_ok=True)
    os.makedirs(p("fonts", "web"), exist_ok=True)
    for key, f in TOK["font"].items():
        out = p(f["file"])
        inst = instancer.instantiateVariableFont(TTFont(p(f["source"])), f["axes"])
        style = os.path.splitext(os.path.basename(out))[0].split("-", 1)[1]
        for rec in inst["name"].names:   # distinct names, so the files can be installed side by side
            if rec.nameID in (1, 16):
                rec.string = f"{f['family']} {style}" if rec.nameID == 1 else f["family"]
            elif rec.nameID in (2, 17):
                rec.string = "Regular" if rec.nameID == 2 else style
            elif rec.nameID in (4, 6):
                rec.string = f"{f['family']} {style}" if rec.nameID == 4 else f"{f['family'].replace(' ', '')}-{style}"
        inst.save(out)
        print("font", os.path.relpath(out, ROOT))
    for src in sorted({f["source"] for f in TOK["font"].values()}):   # variable fonts for the website
        tt = TTFont(p(src))
        tt.flavor = "woff2"
        out = p("fonts", "web", os.path.basename(src).split("[")[0] + "-Variable.woff2")
        tt.save(out)
        print("font", os.path.relpath(out, ROOT))


# ---------------------------------------------------------------- logo
def bounds(ds):
    bp = BoundsPen(None)
    for d in ds:
        parse_path(d, bp)
    return bp.bounds


def logo_geometry():
    lg = TOK["logo"]
    src = p(TOK["font"][lg["font"]]["source"])
    m = wordmark(src, lg["text"], SIZE, axes=TOK["font"][lg["font"]]["axes"])
    letters = [d for _, d in m["paths"]]
    dots = [place(d, lg["dot_scale"], SIZE * (lg["dot_gap"] + lg["dot_lift"][k])) for k, d in enumerate(m["dots"])]
    x0, y0, x1, y1 = bounds(letters)
    for cx, cy, r in dots:
        x0, y0, x1, y1 = min(x0, cx - r), min(y0, cy - r), max(x1, cx + r), max(y1, cy + r)
    return dict(letters=letters, dots=dots, box=(x0, y0, x1, y1), xh=m["xh"], cap=m["cap"], base=m["asc"])


def logo_svg(g, letters, dots, title="Kiwajmy!"):
    x0, y0, x1, y1 = g["box"]
    body = f'<path fill="{letters}" d="{" ".join(g["letters"])}"/>'
    body += "".join(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{dots}"/>' for cx, cy, r in g["dots"])
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0:.1f} {y0:.1f} {x1 - x0:.1f} {y1 - y0:.1f}" role="img" aria-label="{title}">'
            f"<title>{title}</title>{body}</svg>")


def sign_svg(disc, ring, letters, dot, size=1000.0, title="Kiwajmy! – znak K!"):
    lg = TOK["logo"]
    m = wordmark(p(TOK["font"][lg["font"]]["source"]), lg["sign_text"], size * 0.50, axes=lg["sign_axes"])
    c = size / 2
    ox, oy = c - m["w"] / 2 + size * 0.01, c - m["asc"] + m["cap"] / 2
    body = f'<circle cx="{c}" cy="{c}" r="{c}" fill="{disc}"/>'
    if ring:
        body += f'<circle cx="{c}" cy="{c}" r="{c * 0.86:.1f}" fill="none" stroke="{ring}" stroke-width="{size * 0.022:.1f}"/>'
    body += f'<g transform="translate({ox:.1f},{oy:.1f})"><path fill="{letters}" d="{" ".join(d for _, d in m["paths"])}"/>'
    for d in m["dots"]:
        cx, cy, r = place(d, 1.3, size * 0.012)
        body += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{dot}"/>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size:.0f} {size:.0f}" role="img" aria-label="{title}">'
            f"<title>{title}</title>{body}</g></svg>")


LOGOS = {  # file -> (letters, dots)
    "kiwajmy-logo-jasne": ("biel", "zolty"),      # on fiolet and noc
    "kiwajmy-logo-fiolet": ("fiolet", "fiolet"),  # on biel, lila and zolty
    "kiwajmy-logo-noc": ("noc", "noc"),           # one colour, dark
    "kiwajmy-logo-biale": ("biel", "biel"),       # one colour, light
}
SIGNS = {  # file -> (disc, ring, letters, dot)
    "kiwajmy-znak-fiolet": ("fiolet", "biel", "biel", "zolty"),
    "kiwajmy-znak-zolty": ("zolty", "fiolet", "fiolet", "fiolet"),
    "kiwajmy-znak-noc": ("noc", "biel", "biel", "biel"),
    "kiwajmy-znak-bialy": ("biel", "noc", "noc", "noc"),
}


def logos():
    os.makedirs(p("logo"), exist_ok=True)
    g = logo_geometry()
    for name, (a, b) in LOGOS.items():
        open(p("logo", name + ".svg"), "w", encoding="utf-8").write(logo_svg(g, COL[a], COL[b]))
    for name, cols in SIGNS.items():
        open(p("logo", name + ".svg"), "w", encoding="utf-8").write(sign_svg(*(COL[c] for c in cols)))
    # letters alone (the films draw the dots themselves, so the ball can hop)
    lm = dict(g, dots=[])
    open(p("logo", "kiwajmy-litery-maska.svg"), "w", encoding="utf-8").write(logo_svg(lm, "#FFFFFF", "#FFFFFF"))
    x0, y0, x1, y1 = g["box"]
    w, h = x1 - x0, y1 - y0
    geo = {
        "note": "All values are fractions of the logo width; origin is the top-left corner of the tight box.",
        "aspect": round(w / h, 4),
        "height": round(h / w, 4),
        "x_height": round(g["xh"] / w, 4),
        "cap_height": round(g["cap"] / w, 4),
        "baseline": round((g["base"] - y0) / w, 4),
        "dots": [{"cx": round((cx - x0) / w, 4), "cy": round((cy - y0) / w, 4), "r": round(r / w, 4)} for cx, cy, r in g["dots"]],
    }
    json.dump(geo, open(p("logo", "geometry.json"), "w", encoding="utf-8"), indent=1)
    print("logo files:", ", ".join(list(LOGOS) + list(SIGNS)), "| aspect", geo["aspect"])
    return geo


# ---------------------------------------------------------------- css
def css():
    lines = ["/* Kiwajmy! design tokens. Generated from tokens.json by tools/build_brand.py: do not edit by hand. */",
             '@font-face{font-family:"Anybody";src:url("fonts/web/Anybody-Variable.woff2") format("woff2");font-weight:100 900;font-stretch:50% 150%;font-display:swap}',
             '@font-face{font-family:"Instrument Sans";src:url("fonts/web/InstrumentSans-Variable.woff2") format("woff2");font-weight:400 700;font-stretch:75% 100%;font-display:swap}',
             ":root{"]
    for group, prefix in (("color", "kolor"), ("signal", "sygnal")):
        for k, v in TOK[group].items():
            lines.append(f"  --{prefix}-{k.replace('_', '-')}: {v['hex']};")
    lines += ['  --font-tytul: "Anybody", "Arial Black", sans-serif;',
              '  --font-tekst: "Instrument Sans", system-ui, sans-serif;',
              f"  --promien-maly: {TOK['shape']['radius_small_px']}px;",
              f"  --promien-karta: {TOK['shape']['radius_card_px']}px;",
              "  --promien-pigulka: 999px;",
              "}"]
    open(p("tokens.css"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print("tokens.css")


# ---------------------------------------------------------------- PNG export list (rendered by tools/export.sh)
def page(name, body, w, h, out, style=""):
    """A page of exactly w x h px; export.sh screenshots it into `out` with a transparent default background."""
    os.makedirs(p("build", "pages"), exist_ok=True)
    html = (f'<!doctype html><html lang="pl"><meta charset="utf-8"><style>@import url("../../tokens.css");'
            f"html,body{{margin:0;background:transparent}}body{{width:{w}px;height:{h}px;overflow:hidden;position:relative}}"
            f"img{{display:block}}{style}</style>{body}</html>")
    open(p("build", "pages", name + ".html"), "w", encoding="utf-8").write(html)
    return f"build/pages/{name}.html\t{out}\t{w}\t{h}"


def exports(geo):
    rows = []
    for name in list(LOGOS) + ["kiwajmy-litery-maska"]:
        w = 2400
        rows.append(page(name, f'<img src="../../logo/{name}.svg" width="{w}">', w, round(w * geo["height"]), f"logo/png/{name}.png"))
    for name in SIGNS:
        rows.append(page(name, f'<img src="../../logo/{name}.svg" width="1024">', 1024, 1024, f"logo/png/{name}.png"))
    sq = '<div style="position:absolute;inset:0;background:var(--kolor-fiolet)"></div><img style="position:absolute;inset:0" src="../../logo/kiwajmy-znak-fiolet.svg" width="{0}">'
    for name, size in (("web/apple-touch-icon-180", 180), ("web/icon-512", 512), ("web/favicon-32", 32)):
        rows.append(page(name.replace("/", "-"), sq.format(size), size, size, name + ".png"))
    return rows


if __name__ == "__main__":
    fonts()
    geo = logos()
    css()
    rows = exports(geo)
    os.makedirs(p("web"), exist_ok=True)
    open(p("web", "favicon.svg"), "w", encoding="utf-8").write(open(p("logo", "kiwajmy-znak-fiolet.svg"), encoding="utf-8").read())
    open(p("build", "export.tsv"), "w", encoding="utf-8").write("\n".join(rows) + "\n")
    print(len(rows), "pages to export: bash tools/export.sh")
