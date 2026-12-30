"""Okładki filmów pionowych: jeden projekt na Instagram, TikToka, Facebooka i Shorts.

Lekcje i trening: fiolet, bohater na kole lila. Wyzwania: żółta plansza, schemat ruchu w fioletowym kole.
Napis, logo i twarz leżą w polu bezpiecznym, a stopy i piłka niżej: widać je w kadrze 3:4 i 4:5.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from klocki import LEKCJE, NOC, ZOLTY, schemat
from plansza import Plansza, boisko, kolo, obraz, zapisz

KAT = "social/wspolne/okladki-pionowe"
POLA = ((80, 440, 920, 860), (0, 240, 1080, 1440))
CSS = """
.gora{left:80px;top:440px;width:920px;height:74px;display:flex;align-items:center;justify-content:space-between}
.pigulka{font-size:44px}
.tytul{left:74px;top:560px;font-size:164px;line-height:.92;white-space:nowrap}
.pod{left:80px;font-size:48px;font-weight:700;line-height:1.15;color:var(--kolor-zolty);white-space:nowrap}
.zolta{background:var(--kolor-zolty)}
"""


def plansza(plik, pigulka, tytul, podtytul, rysunek, zolta=False):
    jeden = len(tytul) == 1
    logo, kol, ton = ("fiolet", "color:var(--kolor-fiolet)", "color:var(--kolor-noc)") if zolta else ("jasne", "", "")
    px = jeden_px(tytul[0]) if jeden else 164
    pod_y = 560 + px * .92 * len(tytul) + (34 if jeden else 24)
    html = (('<div class="abs zolta" style="inset:0"></div>' if zolta else boisko(1080, 1920, .5, 1200 / 1920, .47, pola=False)) + rysunek +
            f'<div class="abs gora"><span class="pigulka{" noc" if zolta else ""}">{pigulka}</span><img src="logo/kiwajmy-logo-{logo}.svg" width="290"></div>'
            f'<div class="abs tytul" style="{kol};font-size:{px}px">{"<br>".join(tytul)}</div>'
            f'<div class="abs pod" style="top:{pod_y:.0f}px;{ton}">{podtytul}</div>')
    return Plansza(f"{KAT}/{plik}.png", 1080, 1920, html, css=CSS, pola=POLA)


def jeden_px(slowo):
    return {"Żonglerka": 144, "Trening": 190}[slowo]


def bohater(plik, wys, dol, cx, proporcja, odbij=False):
    """Rysunek o zadanej wysokości, z dolną krawędzią na `dol` i środkiem w `cx`."""
    w = wys * proporcja
    return obraz(f"ilustracje/{plik}.png", round(cx - w / 2), round(dol - wys), round(w), "transform:scaleX(-1);" if odbij else "")


def stozek(cx, dol, w):
    return obraz("ilustracje/stozek.png", round(cx - w / 2), round(dol - w * .956), w)


def pilka(cx, cy, d):
    return obraz("ilustracje/pilka.png", round(cx - d / 2), round(cy - d / 2), d)


KOLO = kolo(540, 1294, 336)
DUZE = kolo(540, 1232, 398)
DOL = 1598
# Linia na ziemi pod piłką. Na jasnym tle oznaczenie jest żółte z obrysem noc.
LINIA = f'<div class="abs" style="left:80px;top:1550px;width:920px;height:26px;border-radius:13px;background:{ZOLTY};border:6px solid {NOC}"></div>'
SCENY = {
    1: DUZE + bohater("zawodnik-zonglerka-z-pilka", 744, DOL, 540, 786 / 1987),
    2: KOLO + LINIA + bohater("zawodnik-przez-linie", 640, DOL, 530, 998 / 1993),
    3: KOLO + bohater("zawodnik-z-nogi-na-noge", 640, DOL, 540, 1350 / 1990),
    4: KOLO + bohater("zawodnik-zwod-bez-pilki", 640, DOL, 540, 1383 / 1985),
    5: KOLO + bohater("zawodnik-zwod", 640, DOL, 540, 1478 / 1990),
    6: KOLO + "".join(stozek(x, DOL - 6, 108) for x in (134, 287, 440, 793, 946)) + bohater("zawodnik-bieg", 640, DOL, 530, 1191 / 1992),
}


def lekcja(nr, slug, tytul, pod):
    return plansza(f"lekcja-{nr:02d}-{slug}", f"Poziom 1 • Odcinek {nr}", tytul, pod, SCENY[nr])


def wyzwanie(nr, slug, tytul, pod):
    r = 398 if len(tytul) == 1 else 336
    cy = 1630 - r
    rys = kolo(540, cy, r, "fiolet") + schemat(nr, 540 - r, cy - r, 2 * r)
    return plansza(f"wyzwanie-{nr:02d}-{slug}", "Wyzwanie", tytul, pod, rys, zolta=True)


PLANSZE = [lekcja(*l) for l in LEKCJE] + [
    plansza("trening-poziom-1", "Poziom 1", ("Trening",), "", DUZE + stozek(190, DOL, 190) + stozek(890, DOL, 190) + bohater("zawodnik-macha", 744, DOL, 540, 1166 / 1991)),
] + [wyzwanie(*l) for l in LEKCJE]

if __name__ == "__main__":
    zapisz(PLANSZE)
