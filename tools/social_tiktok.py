"""TikTok: powitalny post ze zdjęciami. Okładki filmów są wspólne: tools/social_pionowe.py."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plansza import Plansza, boisko, kolo, obraz, zapisz
from social_instagram import logo, medale, tekst, tlo

KAT = "social/tiktok/post-powitalny"
PIERWSZY = ((80, 440, 920, 860), (0, 240, 1080, 1440))
KOLEJNY = ((80, 240, 920, 1360),)

# Treść pierwszego posta z social/teksty-profili.md
PLANSZE = [
    Plansza(f"{KAT}/1-czesc.png", 1080, 1920, boisko(1080, 1920, .5, 1240 / 1920, .47, pola=False) +
            tekst(76, 452, 920, 148, "Cześć! Tu", "biel", True) + logo("jasne", 80, 676, 800) +
            kolo(540, 1296, 360) + obraz("ilustracje/zawodnik-macha.png", 349, 970, 382), pola=PIERWSZY),
    Plansza(f"{KAT}/2-jeden-ruch.png", 1080, 1920, tlo("lila") +
            tekst(76, 300, 920, 110, "Krótkie filmy,", "fiolet", True, "white-space:nowrap;") +
            tekst(80, 450, 900, 58, "z których dzieci od 7 lat uczą się techniki piłki nożnej. Każdy pokazuje jeden ruch i kończy się zadaniem na brąz, srebro i złoto.", "noc") +
            medale(980, 270, 80, 325), pola=KOLEJNY),
    Plansza(f"{KAT}/3-wystarczy-pilka.png", 1080, 1920, boisko(1080, 1920, .5, 1160 / 1920, .47, pola=False) +
            tekst(76, 300, 920, 130, "Wystarczy<br>piłka", "biel", True) + tekst(80, 580, 920, 58, "i kawałek wolnego miejsca.<br>Zaczynamy od żonglerki!", "biel") +
            kolo(540, 1180, 396) + obraz("ilustracje/zawodnik-zonglerka-z-pilka.png", 396, 816, 290), pola=KOLEJNY),
]

if __name__ == "__main__":
    zapisz(PLANSZE)
