"""Klocki do grafik pionowych, Instagrama i TikToka: schematy ruchu z góry i proste ikony (płaski SVG w kolorach marki)."""
FIOLET, ZOLTY, NOC, BIEL, LILA = (f"var(--kolor-{n})" for n in ("fiolet", "zolty", "noc", "biel", "lila"))

# numer, slug, tytuł w dwóch wierszach (albo jednym), podtytuł
LEKCJE = [
    (1, "zonglerka", ("Żonglerka",), "Podbijanie piłki"),
    (2, "przez-linie", ("Przez", "linię"), "Zewnętrzną i wewnętrzną częścią stopy"),
    (3, "z-nogi-na-noge", ("Z nogi", "na nogę"), "Wewnętrzną częścią stopy"),
    (4, "zwod-bez-pilki", ("Zwód bez", "piłki"), "Wykrok w bok i szybki start"),
    (5, "zwod-z-pilka", ("Zwód", "z piłką"), "Wykrok w jedną stronę, piłka w drugą"),
    (6, "dlugi-slalom", ("Długi", "slalom"), "Pięć pachołków co jeden krok"),
]


def _but(x, y, kat=0, s=1.0, lewy=False):
    """But widziany z góry, czubkiem w górę; x, y to środek."""
    m = "scale(-1,1)" if lewy else ""
    return (f'<g transform="translate({x},{y}) rotate({kat}) scale({s}) {m}">'
            f'<path d="M-34 104C-52 70-46 26-50-22C-54-76-34-112 4-114C44-116 62-76 56-24C52 20 50 66 36 104C22 126-20 126-34 104Z" '
            f'fill="{ZOLTY}" stroke="{NOC}" stroke-width="11" stroke-linejoin="round"/>'
            f'<ellipse cx="1" cy="62" rx="24" ry="36" fill="{BIEL}" stroke="{NOC}" stroke-width="9"/>'
            f'<path d="M-24 -4L26 -14M-24 -34L26 -44" stroke="{FIOLET}" stroke-width="11" stroke-linecap="round"/></g>')


def _pilka(x, y, d):
    return f'<image href="ilustracje/pilka.png" x="{x - d / 2}" y="{y - d / 2}" width="{d}" height="{d}"/>'


def _stozek(x, y, w):
    h = w * 1912 / 2000
    return f'<image href="ilustracje/stozek.png" x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}"/>'


def _strzalka(d, x, y, kat, kreski=False, g=24):
    """Tor ruchu z grotem w punkcie x, y zwróconym w stronę kat (0 = w prawo)."""
    dash = f'stroke-dasharray="2 {g * 1.9:.0f}"' if kreski else ""
    return (f'<path d="{d}" fill="none" stroke="{ZOLTY}" stroke-width="{g}" stroke-linecap="round" stroke-linejoin="round" {dash}/>'
            f'<path transform="translate({x},{y}) rotate({kat})" d="M-14 -44L52 0L-14 44Z" fill="{ZOLTY}" stroke="{ZOLTY}" stroke-width="12" stroke-linejoin="round"/>')


def _s1():
    return (f'<image href="ilustracje/but.png" x="150" y="300" width="370" style="clip-path:inset(52% 0 0 0)"/>' +
            _strzalka("M555 260L555 130", 555, 118, -90) + _pilka(555, 390, 220))


def _s2():
    return (f'<rect x="386" y="60" width="28" height="680" rx="14" fill="{BIEL}"/>' +
            _strzalka("M255 640L545 520L255 400L500 298", 516, 291, -22) + _pilka(255, 640, 170))


def _s3():
    return (_but(170, 400, 0, 1.45, True) + _but(630, 400, 0, 1.45) + _pilka(400, 400, 200) +
            _strzalka("M300 210Q400 150 482 198", 490, 204, 32) + _strzalka("M500 590Q400 650 318 602", 310, 596, 212))


def _s4():
    return (_but(300, 520, 0, 1.4, True) + _but(560, 520, 24, 1.4) +
            _strzalka("M330 330Q440 250 520 292", 530, 300, 40, g=22) + _strzalka("M255 320L255 160", 255, 140, -90, g=30))


def _s5():
    return (_but(500, 450, 40, 1.5) + _pilka(270, 400, 210) +
            _strzalka("M585 258L640 196", 648, 187, -48) + _strzalka("M142 400L112 400", 106, 400, 180) + "")


def _s6():
    ys = [176, 292, 408, 524, 640]
    d = "M400 716C215 700 215 582 400 582S585 466 400 466S215 350 400 350S585 234 400 234S240 150 296 112"
    return (_strzalka(d, 302, 108, -40, g=20) + "".join(_stozek(400, y, 92) for y in ys) + _pilka(400, 728, 80))


def schemat(nr, x, y, bok):
    """Schemat ruchu lekcji nr, w kwadracie o boku `bok`, na fioletowe tło."""
    return (f'<svg class="abs" style="left:{x}px;top:{y}px" width="{bok}" height="{bok}" viewBox="0 0 800 800">'
            f'{(_s1, _s2, _s3, _s4, _s5, _s6)[nr - 1]()}</svg>')


def ikona_karta(x, y, w):
    """Karta ćwiczenia: rysunek u góry, kroki z ptaszkami pod spodem."""
    wiersze = "".join(f'<circle cx="82" cy="{cy}" r="21" fill="{ZOLTY}"/><rect x="126" y="{cy - 11}" width="{ww}" height="22" rx="11" fill="{NOC}"/>'
                      for cy, ww in ((292, 174), (358, 130), (424, 156)))
    return (f'<svg class="abs" style="left:{x}px;top:{y}px" width="{w}" viewBox="0 0 370 490">'
            f'<rect x="8" y="8" width="354" height="474" rx="34" fill="{BIEL}" stroke="{NOC}" stroke-width="13"/>'
            f'<rect x="44" y="44" width="282" height="186" rx="18" fill="{FIOLET}"/>'
            f'<image href="ilustracje/pilka.png" x="120" y="72" width="130" height="130"/>{wiersze}</svg>')


def _popiersie(cx, dol, r, koszulka, wlosy):
    """Prosta głowa z ramionami; dol to dolna krawędź ramion."""
    gy = dol - r * 2.25
    o = 13
    return (f'<path d="M{cx - r * 1.55} {dol}V{dol - r * .45}Q{cx - r * 1.5} {dol - r * 1.25} {cx - r * .6} {dol - r * 1.3}H{cx + r * .6}'
            f'Q{cx + r * 1.5} {dol - r * 1.25} {cx + r * 1.55} {dol - r * .45}V{dol}Z" fill="{koszulka}" stroke="{NOC}" stroke-width="{o}" stroke-linejoin="round"/>'
            f'<circle cx="{cx}" cy="{gy}" r="{r}" fill="#FFCEA4" stroke="{NOC}" stroke-width="{o}"/>'
            f'<path d="M{cx - r} {gy}A{r} {r} 0 0 1 {cx + r} {gy}Q{cx + r * .5} {gy - r * .15} {cx + r * .25} {gy - r * .5}Q{cx - r * .2} {gy - r * .1} {cx - r} {gy}Z" '
            f'fill="{wlosy}" stroke="{NOC}" stroke-width="{o}" stroke-linejoin="round"/>'
            f'<circle cx="{cx - r * .33}" cy="{gy + r * .22}" r="{r * .1}" fill="{NOC}"/><circle cx="{cx + r * .33}" cy="{gy + r * .22}" r="{r * .1}" fill="{NOC}"/>'
            f'<path d="M{cx - r * .26} {gy + r * .5}Q{cx} {gy + r * .72} {cx + r * .26} {gy + r * .5}" fill="none" stroke="{NOC}" stroke-width="{o * .75}" stroke-linecap="round"/>')


def ikona_rodzic(x, y, w):
    """Dorosły i dziecko w koszulce Kiwajmy!"""
    return (f'<svg class="abs" style="left:{x}px;top:{y}px" width="{w}" viewBox="0 0 520 450">'
            f'{_popiersie(190, 440, 106, ZOLTY, NOC)}{_popiersie(376, 440, 80, FIOLET, "#603C24")}</svg>')
