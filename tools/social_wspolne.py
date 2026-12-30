"""Pliki wspólne dla wszystkich miejsc: zdjęcie profilowe i podgląd linku do strony."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plansza import Plansza, boisko, obraz, zapisz

HASLO = "Technika piłki nożnej dla dzieci 7+"

PLANSZE = [
    Plansza("social/wspolne/profil-1080.png", 1080, 1080, obraz("logo/kiwajmy-znak-fiolet.svg", 0, 0, 1080), pola=((180, 180, 720, 720), (0, 0, 1080, 1080, "kolo"),)),
    Plansza("social/wspolne/og-1200x630.png", 1200, 630, boisko(1200, 630) +
            '<div class="abs" style="inset:0;display:flex;align-items:center;justify-content:center"><div class="plyta">'
            f'<img src="logo/kiwajmy-logo-jasne.svg" width="560"><p>{HASLO}</p><span class="pigulka">kiwajmy.pl</span></div></div>',
            css=".plyta{background:var(--kolor-fiolet);padding:28px 56px;display:flex;flex-direction:column;align-items:center}"
                ".plyta p{font-size:36px;font-weight:600;margin:40px 0 25px}.pigulka{font-size:28px}"),
]

if __name__ == "__main__":
    zapisz(PLANSZE)
