"""Instagram: okładki wyróżnionych relacji, szablony postów i relacji z przykładami, karuzela powitalna."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from klocki import ikona_karta, ikona_rodzic, schemat
from plansza import Plansza, boisko, kolo, obraz, zapisz

KAT = "social/instagram"
POST = ((64, 64, 952, 1222), (34, 0, 1012, 1350))
RELACJA = ((65, 269, 950, 979),)


def tlo(kolor):
    return f'<div class="abs" style="inset:0;background:var(--kolor-{kolor})"></div>'


def logo(wersja, x, y, w):
    return obraz(f"logo/kiwajmy-logo-{wersja}.svg", x, y, w)


def karta(x, y, w, h, kolor="lila", r=24):
    return f'<div class="abs" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:{r}px;background:var(--kolor-{kolor})"></div>'


def tekst(x, y, w, px, tresc, kolor="biel", tytul=False, extra=""):
    kroj = 'class="abs tytul"' if tytul else 'class="abs"'
    styl = f"font-size:{px}px;line-height:.96;" if tytul else f"font-size:{px}px;line-height:1.3;font-weight:600;"
    return f'<div {kroj} style="left:{x}px;top:{y}px;width:{w}px;color:var(--kolor-{kolor});{styl}{extra}">{tresc}</div>'


def pigulka(x, y, tresc, px=40, noc=False):
    return f'<span class="abs pigulka{" noc" if noc else ""}" style="left:{x}px;top:{y}px;font-size:{px}px">{tresc}</span>'


def wyrozniona(nazwa, ikona):
    return Plansza(f"{KAT}/wyroznione/{nazwa}.png", 1080, 1920, kolo(540, 960, 412) + ikona, pola=((180, 600, 720, 720), (0, 420, 1080, 1080, "kolo")))


WYROZNIONE = [
    wyrozniona(f"poziom-{n}", '<div class="abs numer" style="left:0;top:742px;width:1080px;height:500px;display:flex;align-items:center;justify-content:center;'
               f'font-size:660px;color:var(--kolor-fiolet)">{n}</div>') for n in range(1, 8)
] + [
    wyrozniona("wyzwania", obraz("ilustracje/medal-zloto.png", 337, 674, 406)),
    wyrozniona("karty", ikona_karta(345, 702, 390)),
    wyrozniona("dla-rodzicow", ikona_rodzic(240, 675, 600)),
]

# Szablony: puste pole jest w tym samym miejscu, w którym przykład ma treść.
FIOLET = boisko(1080, 1350, .5, .5, .47, pola=False) + logo("jasne", 64, 72, 330) + karta(64, 226, 952, 1060)
LILA = tlo("lila") + '<div class="abs" style="left:0;top:0;width:1080px;height:470px;background:var(--kolor-fiolet)"></div>' + logo("fiolet", 64, 1202, 330)
ZOLTY = tlo("zolty") + logo("fiolet", 64, 72, 330) + kolo(540, 910, 376, "fiolet")
RELACJA_TLO = boisko(1080, 1920, .5, .2, .3, pola=False) + logo("jasne", 80, 290, 380) + \
    '<div class="abs" style="left:0;top:450px;width:1080px;height:1470px;border-radius:72px 72px 0 0;background:var(--kolor-lila)"></div>'

SZABLONY = [
    Plansza(f"{KAT}/szablony/post-fiolet.png", 1080, 1350, FIOLET, pola=POST),
    Plansza(f"{KAT}/szablony/post-lila.png", 1080, 1350, LILA, pola=POST),
    Plansza(f"{KAT}/szablony/post-zolty.png", 1080, 1350, ZOLTY, pola=POST),
    Plansza(f"{KAT}/szablony/relacja.png", 1080, 1920, RELACJA_TLO, pola=RELACJA),
    Plansza(f"{KAT}/szablony/przyklady/post-fiolet-przyklad.png", 1080, 1350, FIOLET +
            pigulka(112, 274, "Poziom 1 • Odcinek 5") + tekst(108, 368, 600, 124, "Zwód<br>z piłką", "fiolet", True) +
            tekst(112, 626, 480, 44, "Wykrok w jedną stronę, piłka w drugą", "noc") + obraz("ilustracje/zawodnik-zwod.png", 482, 588, 486), pola=POST),
    Plansza(f"{KAT}/szablony/przyklady/post-lila-przyklad.png", 1080, 1350, LILA +
            tekst(60, 116, 960, 136, "Wystarczy<br>piłka", "biel", True) + tekst(64, 534, 952, 68, "i kawałek wolnego miejsca.", "noc") +
            obraz("ilustracje/pilka.png", 440, 672, 576), pola=POST),
    Plansza(f"{KAT}/szablony/przyklady/post-zolty-przyklad.png", 1080, 1350, ZOLTY +
            '<span class="abs pigulka noc" style="right:64px;top:74px;font-size:40px">Wyzwanie</span>' +
            tekst(60, 206, 960, 122, "Długi<br>slalom", "fiolet", True) + schemat(6, 164, 534, 752), pola=POST),
]

# Karuzela: treść pierwszego posta z social/teksty-profili.md
POWITANIE = [
    Plansza(f"{KAT}/post-powitalny/1-czesc.png", 1080, 1350, boisko(1080, 1350, .5, .66, .47, pola=False) +
            tekst(60, 76, 960, 148, "Cześć! Tu", "biel", True) + logo("jasne", 64, 300, 820) +
            kolo(540, 928, 358) + obraz("ilustracje/zawodnik-macha.png", 349, 604, 382), pola=POST),
    Plansza(f"{KAT}/post-powitalny/2-jeden-ruch.png", 1080, 1350, tlo("lila") +
            tekst(60, 80, 960, 128, "Krótkie filmy,", "fiolet", True, "white-space:nowrap;font-size:114px;") +
            tekst(64, 226, 950, 54, "z których dzieci od 7 lat uczą się techniki piłki nożnej. Każdy pokazuje jeden ruch i kończy się zadaniem na brąz, srebro i złoto.", "noc"), pola=POST),
    Plansza(f"{KAT}/post-powitalny/3-wystarczy-pilka.png", 1080, 1350, boisko(1080, 1350, .5, .66, .47, pola=False) +
            tekst(60, 80, 960, 136, "Wystarczy<br>piłka", "biel", True) + tekst(64, 368, 952, 54, "i kawałek wolnego miejsca.<br>Zaczynamy od żonglerki!", "biel") +
            kolo(540, 914, 372) + obraz("ilustracje/zawodnik-zonglerka-z-pilka.png", 404, 566, 272), pola=POST),
]


def medale(y, w, x0, krok):
    """Trzy medale: kolejne progi zadania."""
    return "".join(obraz(f"ilustracje/medal-{n}.png", x0 + i * krok, y, w) +
                   f'<span class="abs pigulka noc" style="left:{x0 + i * krok + w / 2}px;top:{y + w * 1.387 + 34:.0f}px;transform:translateX(-50%);font-size:44px">{t}</span>'
                   for i, (n, t) in enumerate((("braz", "Brąz"), ("srebro", "Srebro"), ("zloto", "Złoto"))))


POWITANIE[1].html += medale(690, 290, 64, 331)

PLANSZE = WYROZNIONE + SZABLONY + POWITANIE

if __name__ == "__main__":
    zapisz(PLANSZE)
