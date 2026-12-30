"""Grafiki organizacji na GitHubie: awatar, baner do README profilu, podglądy linków repozytoriów."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plansza import Plansza, boisko, kolo, obraz, zapisz

HASLO = "Technika piłki nożnej dla dzieci 7+"
CSS = ".opis{font-weight:600;line-height:1.2;white-space:nowrap}"


def baner():
    w, h = 1280, 400
    return Plansza("social/github/baner-readme-1280x400.png", w, h,
                   boisko(w, h, cx=.79, r=.62, pola=False) + kolo(1010, 200, 165) + obraz("ilustracje/zawodnik-zwod.png", 880, 23, 262) +
                   obraz("logo/kiwajmy-logo-jasne.svg", 80, 100, 560) +
                   f'<div class="abs opis" style="left:80px;top:262px;font-size:34px">{HASLO}</div>', css=CSS)


def podglad(plik, etykieta, opis, rysunek, x, y, szer):
    """Podgląd linku 1280x640; GitHub pokazuje go tylko dla repozytoriów publicznych."""
    w, h = 1280, 640
    return Plansza(f"social/github/{plik}-1280x640.png", w, h,
                   boisko(w, h, cx=.77, r=.47, pola=False) + kolo(985, 320, 225) + obraz(rysunek, x, y, szer) +
                   obraz("logo/kiwajmy-logo-jasne.svg", 80, 150, 540) +
                   f'<div class="abs opis" style="left:80px;top:320px;font-size:34px">{opis}</div>'
                   f'<div class="abs pigulka" style="left:80px;top:432px;font-size:34px">{etykieta}</div>',
                   css=CSS, pola=((40, 40, 1200, 560),))


PLANSZE = [
    Plansza("social/github/awatar-500.png", 500, 500, obraz("logo/kiwajmy-znak-fiolet.svg", 0, 0, 500)),
    baner(),
    podglad("podglad-strona", "kiwajmy.pl", HASLO, "ilustracje/zawodnik-przod.png", 847, 50, 282),
    podglad("podglad-branding", "branding", "Logo, kolory, pismo i grafiki", "ilustracje/pilka.png", 855, 190, 260),
]

if __name__ == "__main__":
    zapisz(PLANSZE)
