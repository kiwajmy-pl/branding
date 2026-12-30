"""YouTube: baner kanału, miniatury filmów poziomych i okładki playlist.

  uv run --no-project python -I tools/social_youtube.py [--pola] [fragment-nazwy ...]
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plansza import Plansza, boisko, kolo, obraz, zapisz

HASLO = "Technika piłki nożnej dla dzieci 7+"
IL = "ilustracje/"


# ---------- baner ----------
# Komputer pokazuje pas y 509–932, tablet x 353–2208, telefon samo pole bezpieczne. Piłka i bohater stoją
# poza kadrem tabletu, a pas komputera tnie bohatera na wysokości spodenek, nie twarzy ani stóp.
def baner():
    w, h = 2560, 1440
    return Plansza("social/youtube/baner-2560x1440.png", w, h, boisko(w, h, r=.55) + kolo(2620, 930, 568) +
                   obraz(IL + "pilka.png", 24, 566, 308) + obraz(IL + "zawodnik-zonglerka-z-pilka.png", 2216, 524, 330) +
                   '<div class="abs srodek"><div class="plyta"><img src="logo/kiwajmy-logo-jasne.svg" width="1040">'
                   f'<p>{HASLO}</p></div></div>',
                   css=".srodek{inset:0;display:flex;align-items:center;justify-content:center}"
                       ".plyta{background:var(--kolor-fiolet);padding:20px 60px;display:flex;flex-direction:column;align-items:center}"
                       ".plyta p{font-size:62px;font-weight:600;line-height:1.1;margin-top:56px}",
                   pola=((509, 509, 1542, 422), (353, 509, 1855, 423), (0, 509, 2560, 423)))


# ---------- miniatury ----------
def linia(x1, x2, x3, x4, y1, y2):
    """Biała linia na trawie w skrócie perspektywicznym, z obrysem jak na rysunkach."""
    return (f'<svg class="abs" style="inset:0" width="1920" height="1080"><polygon points="{x1},{y1} {x2},{y1} {x3},{y2} {x4},{y2}" '
            'fill="var(--kolor-biel)" stroke="var(--kolor-noc)" stroke-width="7" stroke-linejoin="round"/></svg>')


def miniatura(nazwa, wiersze, podtytul, pigulka, rozmiar, rysunek, cx=1960):
    """Tytuł po lewej, bohater po prawej na wielkim kole lila. Prawy dolny róg (czas filmu) bez napisów."""
    w, h = 1920, 1080
    et = f'<span class="pigulka">{pigulka}</span>' if pigulka else ""
    return Plansza(f"social/youtube/miniatury/{nazwa}.png", w, h, boisko(w, h, cx=.0, cy=.5, r=.36, pola=False) + kolo(cx, 540, 900) + rysunek +
                   f'<div class="abs gora"><img src="logo/kiwajmy-logo-jasne.svg" width="300">{et}</div>'
                   f'<div class="abs blok"><div class="tytul" style="font-size:{rozmiar}px">{"<br>".join(wiersze)}</div><p>{podtytul}</p></div>',
                   css=".gora{left:84px;top:84px;display:flex;align-items:center;gap:44px}.pigulka{font-size:42px}"
                       ".blok{left:84px;top:190px;height:810px;width:960px;display:flex;flex-direction:column;justify-content:center}.tytul{line-height:.98;margin-left:-6px;white-space:nowrap}"
                       ".blok p{font-size:58px;font-weight:700;line-height:1.15;color:var(--kolor-zolty);margin-top:36px;text-wrap:balance}",
                   pola=((96, 54, 1728, 972),))


def odc(n):
    return f"Poziom 1 • Odcinek {n}"


def rzad(srodki, dol, szer):
    """Pachołki stojące w rzędzie: środki x, wspólna linia podstawy."""
    return "".join(obraz(IL + "stozek.png", x - szer // 2, round(dol - szer * .956), szer) for x in srodki)


MINIATURY = [
    miniatura("01-zonglerka", ["Żonglerka"], "Podbijanie piłki", odc(1), 164,
              obraz(IL + "zawodnik-zonglerka-z-pilka.png", 1376, 44, 396), cx=2084),
    miniatura("02-przez-linie", ["Przez", "linię"], "Zewnętrzną i wewnętrzną częścią stopy", odc(2), 236,
              linia(1553, 1583, 1450, 1376, 625, 1100) + obraz(IL + "zawodnik-przez-linie.png", 1230, 60, 464)),
    miniatura("03-z-nogi-na-noge", ["Z nogi", "na nogę"], "Wewnętrzną częścią stopy", odc(3), 192,
              obraz(IL + "zawodnik-z-nogi-na-noge.png", 1200, 60, 590)),
    miniatura("04-zwod-bez-pilki", ["Zwód", "bez piłki"], "Wykrok w bok i szybki start", odc(4), 180,
              obraz(IL + "zawodnik-zwod-bez-pilki.png", 1190, 60, 606)),
    miniatura("05-zwod-z-pilka", ["Zwód", "z piłką"], "Wykrok w jedną stronę,<br>piłka w drugą", odc(5), 206,
              obraz(IL + "zawodnik-zwod.png", 1150, 60, 645)),
    miniatura("06-dlugi-slalom", ["Długi", "slalom"], "Pięć pachołków co jeden krok", odc(6), 208,
              rzad([1135, 1305, 1475, 1645, 1815], 876, 136) + obraz(IL + "zawodnik-bieg.png", 1200, 60, 548)),
    miniatura("trening-poziom-1", ["Trening"], "Poziom 1", "", 196,
              rzad([1222, 1786], 860, 180) + obraz(IL + "zawodnik-przod.png", 1276, 60, 470)),
]


# ---------- playlisty ----------
POZY = {1: ("zawodnik-zonglerka-z-pilka", 700, 440), 2: ("zawodnik-przez-linie", 640, 550), 3: ("zawodnik-z-nogi-na-noge", 590, 650),
        4: ("zawodnik-przod", 660, 560), 5: ("zawodnik-bieg", 600, 640), 6: ("zawodnik-zwod-bez-pilki", 590, 650), 7: ("zawodnik-macha", 640, 600)}
PROPORCJE = {1: 1987 / 786, 2: 1993 / 998, 3: 1990 / 1350, 4: 1991 / 1039, 5: 1992 / 1191, 6: 1985 / 1383, 7: 1991 / 1166}


def poziom(n):
    plik, x, szer = POZY[n]
    y = round(1196 - szer * PROPORCJE[n])   # wszystkie stopy na jednej linii
    kropki = "".join(f'<i class="{"on" if i <= n else ""}"></i>' for i in range(1, 8))
    return Plansza(f"social/youtube/playlisty/poziom-{n}.png", 1280, 1280, kolo(1262, 640, 700) + obraz(f"{IL}{plik}.png", x, y, szer) +
                   f'<img class="abs" style="left:84px;top:84px" src="logo/kiwajmy-logo-jasne.svg" width="330">'
                   f'<div class="abs tytul">Poziom</div><div class="abs numer">{n}</div><div class="abs kropki">{kropki}</div>',
                   css=".tytul{left:80px;top:300px;font-size:104px}.numer{left:70px;top:400px;font-size:820px}"
                       ".kropki{left:84px;bottom:84px;display:flex;gap:20px}.kropki i{width:44px;height:44px;border-radius:50%;"
                       "border:6px solid var(--kolor-biel)}.kropki i.on{background:var(--kolor-zolty);border-color:var(--kolor-zolty)}",
                   pola=((64, 64, 1152, 1152),))


def wyzwania():
    return Plansza("social/youtube/playlisty/wyzwania.png", 1280, 1280, kolo(640, 1180, 780) +
                   obraz(IL + "medal-srebro.png", 84, 668, 370) + obraz(IL + "medal-braz.png", 826, 668, 370) +
                   obraz(IL + "medal-zloto.png", 385, 490, 510) +
                   '<img class="abs" style="left:475px;top:84px" src="logo/kiwajmy-logo-jasne.svg" width="330"><div class="abs tytul">Wyzwania</div>',
                   css=".tytul{left:0;width:1280px;top:220px;text-align:center;font-size:168px}", pola=((64, 64, 1152, 1152),))


PLANSZE = [baner(), *MINIATURY, *(poziom(n) for n in range(1, 8)), wyzwania()]

if __name__ == "__main__":
    zapisz(PLANSZE)
