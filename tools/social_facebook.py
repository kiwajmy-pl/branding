"""Facebook: zdjęcie w tle strony i post powitalny.

  uv run --no-project python -I tools/social_facebook.py [--pola] [fragment-nazwy ...]
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plansza import Plansza, boisko, kolo, obraz, zapisz

HASLO = "Technika piłki nożnej dla dzieci 7+"
IL = "ilustracje/"

# Telefon obcina górę i dół (zostaje y 140–940), a lewy dolny róg zasłania zdjęcie profilowe: tam jest samo tło.
OKLADKA = Plansza(
    "social/facebook/okladka-1920x1080.png", 1920, 1080,
    boisko(1920, 1080, cx=.5, cy=.5, r=.36) + kolo(1764, 540, 474) + obraz(IL + "zawodnik-macha.png", 1424, 188, 416) +
    '<div class="abs plyta"><img src="logo/kiwajmy-logo-jasne.svg" width="730">'
    f'<p>{HASLO}</p></div>',
    css=".plyta{left:440px;top:360px;background:var(--kolor-fiolet);padding:20px 40px}"
        ".plyta p{font-size:43px;font-weight:600;line-height:1.1;margin-top:50px;white-space:nowrap}",
    pola=((480, 290, 1344, 410), (0, 140, 1920, 800), (0, 175, 1920, 730)))

# Słowo „Kiwajmy!” w nagłówku to logo z pliku, a nie przepisany napis.
POST = Plansza(
    "social/facebook/post-powitalny-1080x1350.png", 1080, 1350,
    kolo(540, 1240, 640) + obraz(IL + "zawodnik-macha.png", 330, 584, 420) +
    '<div class="abs tytul">Cześć! Tu</div><img class="abs" style="left:100px;top:246px" src="logo/kiwajmy-logo-jasne.svg" width="880">'
    f'<p class="abs">{HASLO}</p>',
    css=".tytul,p{left:0;width:1080px;text-align:center}.tytul{top:88px;font-size:140px}p{top:492px;font-size:50px;font-weight:600;line-height:1.2}",
    pola=((64, 64, 952, 1222),))

PLANSZE = [OKLADKA, POST]

if __name__ == "__main__":
    zapisz(PLANSZE)
