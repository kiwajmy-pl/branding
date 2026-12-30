# /// script
# dependencies = ["pillow", "uharfbuzz", "numpy", "scipy"]
# ///
"""Ilustracje marki (PNG z przezroczystym tłem) z kodu rysunków, z którego powstają filmy.

    KIWAJMY_FILMY=<katalog z narzędziami filmów> uv run tools/ilustracje.py [KATALOG_WYJŚCIOWY]

Skrypt niczego nie rysuje od nowa: ustawia pozę, woła funkcje rysujące z filmów bez tła i cieni,
przycina wynik i zostawia 20 px marginesu. Katalogu filmów nie zmienia.
"""
import os
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy.ndimage import distance_transform_edt

if not os.environ.get("KIWAJMY_FILMY"):
    sys.exit("Ustaw zmienną KIWAJMY_FILMY na katalog z narzędziami filmów.")
sys.dont_write_bytecode = True   # nie zostawia __pycache__ w katalogu filmów
sys.path.insert(0, str(Path(os.environ["KIWAJMY_FILMY"]) / "tools"))

import gfx  # noqa: E402
import gfx_front as gf  # noqa: E402
import gfx_player as gp  # noqa: E402
from brand import BRAZ, NOC, SREBRO, ZLOTO  # noqa: E402

OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "ilustracje"
DLUGI_BOK, MARGINES = 2000, 20


def przytnij(im: Image.Image) -> Image.Image:
    im = im.crop(im.getchannel("A").getbbox())
    out = Image.new("RGBA", (im.width + 2 * MARGINES, im.height + 2 * MARGINES), (0, 0, 0, 0))
    out.paste(im, (MARGINES, MARGINES))
    return out


def dopasuj(rysuj) -> Image.Image:
    """rysuj(skala) -> obraz; skala dobrana tak, żeby dłuższy bok miał około DLUGI_BOK px."""
    proba = rysuj(1.0)
    box = proba.getchannel("A").getbbox()
    return przytnij(rysuj((DLUGI_BOK - 2 * MARGINES) / max(box[2] - box[0], box[3] - box[1])))


def scena(sprite, lewy, gora, s, pilka=None, obrot=0.0) -> Image.Image:
    """Postać i piłka na przezroczystym płótnie, bez cieni. lewy, gora, pilka: jednostki świata, y w górę."""
    pol = 700
    im = Image.new("RGBA", (int(2 * pol * s), int(1000 * s)), (0, 0, 0, 0))
    ox, gy = pol * s, 880 * s
    im.alpha_composite(sprite, (round(ox + lewy * s), round(gy - gora * s)))
    if pilka:
        b = gfx.rotated(gfx.ball_sprite(round(gp.BALL_R * s)), obrot)
        gfx.paste(im, b, ox + pilka[0] * s, gy - pilka[1] * s)
    return im


def z_przodu(poza, pilka=None, obrot=0.0) -> Image.Image:
    """pilka = (x, z) na trawie, jak w gfx_front."""
    srodek = pilka and (pilka[0], gp.BALL_R + pilka[1] * gf.DEPTH)
    return dopasuj(lambda s: scena(gf.figure_sprite(poza, s), poza["box"][0], poza["box"][3], s, srodek, obrot))


def zonglerka(z_pilka: bool) -> Image.Image:
    """Z piłką: chwila po dotknięciu, u = część drogi piłki do następnego. Bez piłki: stopa w górze."""
    u = 0.17 if z_pilka else 0.06
    miejsce = gp.ball_seat(gp.juggle_pose(0.0))
    pilka = (miejsce[0], miejsce[1] + gp.low_height() * 4 * u * (1 - u))
    poza = gp.juggle_pose(u, look=pilka)
    return dopasuj(lambda s: scena(gp.player_sprite(poza, s), gp.BOX[0], gp.BOX[3], s, pilka if z_pilka else None, 20))


def z_nogi_na_noge() -> Image.Image:
    st = gf.foot_to_foot(1.1, gf.touch_times(6.0, 1.15))
    return z_przodu(st["pose"], st["ball"], st["spin"])


def zwod() -> Image.Image:
    """Chwila tuż po dotknięciu: ciało jeszcze po stronie wykroku, piłka ucieka w drugą."""
    st = gf.feint(gf.feint_times(ball="after")["touch"] + 0.12, ball="after", facing="front", glow=False)
    st["pose"]["look"] = -1.0   # patrzy na piłkę
    x, z, obrot = st["ball"]
    return z_przodu(st["pose"], (x, z - st["z"]), obrot)


def zwod_bez_pilki() -> Image.Image:
    """Najniższa chwila zwodu: ciężar na nodze wykroku, wzrok jeszcze po stronie wykroku."""
    t = gf.feint_times()
    st = gf.feint((t["low"] + t["push"]) / 2, facing="front", glow=False)
    st["pose"]["look"] = 0.7
    return z_przodu(st["pose"])


def przez_linie() -> Image.Image:
    """Chwila tuż po dotknięciu: piłka i ciało przechodzą przez linię (samej linii na rysunku nie ma)."""
    st = gf.line_sway(1.3, gf.touch_times(6.0, 1.2))
    return z_przodu(st["pose"], st["ball"], 20)


def bieg() -> Image.Image:
    return z_przodu(gf.pose(hip=(0.0, 300.0), l_ankle=(-40.0, 95.0, 60.0), r_ankle=(45.0, 0.0), lean=4, l_arm=(40, 60), r_arm=(35, -40),
                            look=0.4), (130.0, -40.0), 20)


def powieksz(funkcja, k: int, *args) -> Image.Image:
    """Rysunek o stałej wielkości narysowany k razy większy (więcej próbek, nie rozciąganie gotowego obrazu)."""
    ss, zmniejsz, tekst = gfx.SS, Image.Image.resize, gfx.text_sprite
    gfx.SS = ss * k

    def wiekszy(im, size, *a, **kw):
        Image.Image.resize = zmniejsz   # resize() dla RGBA woła samo siebie; mnożymy tylko raz
        return zmniejsz(im, (size[0] * k, size[1] * k), *a, **kw)

    Image.Image.resize = wiekszy
    gfx.text_sprite = lambda *a, **kw: Image.new("RGBA", (1, 1), (0, 0, 0, 0))   # medal bez liczby
    try:
        return funkcja.__wrapped__(*args)
    finally:
        gfx.SS, Image.Image.resize, gfx.text_sprite = ss, zmniejsz, tekst


def obrys(im: Image.Image, px: float) -> Image.Image:
    """Obrys w kolorze noc dookoła kształtu: bez niego fioletowe części znikają na fiolecie, a białe na bieli."""
    m = int(px) + 4
    duzy = Image.new("RGBA", (im.width + 2 * m, im.height + 2 * m), (0, 0, 0, 0))
    duzy.paste(im, (m, m))
    odl = distance_transform_edt(np.asarray(duzy.getchannel("A")) < 128)
    tlo = Image.new("RGBA", duzy.size, (*NOC, 0))
    tlo.putalpha(Image.fromarray((np.clip(px + 0.5 - odl, 0, 1) * 255).astype("uint8")))
    tlo.alpha_composite(duzy)
    return tlo


def rowno(im: Image.Image) -> Image.Image:
    """Przycięcie i zmniejszenie do DLUGI_BOK."""
    im = im.crop(im.getchannel("A").getbbox())
    k = (DLUGI_BOK - 2 * MARGINES) / max(im.size)
    return przytnij(im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS) if k < 1 else im)


def medal(kolor) -> Image.Image:
    return rowno(obrys(powieksz(gfx.medal_sprite, 10, kolor, ""), 24))


ILUSTRACJE = {
    "zawodnik-zonglerka": lambda: zonglerka(False),
    "zawodnik-zonglerka-z-pilka": lambda: zonglerka(True),
    "zawodnik-przod": lambda: z_przodu(gf.pose(l_arm=(38, -30), r_arm=(22, 10)), (150.0, -20.0), 15),
    "zawodnik-zwod": zwod,
    "zawodnik-zwod-bez-pilki": zwod_bez_pilki,
    "zawodnik-przez-linie": przez_linie,
    "zawodnik-bieg": bieg,
    "zawodnik-z-nogi-na-noge": z_nogi_na_noge,
    "zawodnik-macha": lambda: z_przodu(gf.pose(l_ankle=(-55.0, 0.0), r_ankle=(80.0, 0.0), l_arm=(125, 170), r_arm=(24, 14)),
                                       (155.0, -20.0), 15),
    "pilka": lambda: przytnij(gfx.ball_sprite(DLUGI_BOK // 2 - MARGINES)),
    "but": lambda: rowno(obrys(powieksz(gfx.shoe_sprite, 4), 22)),
    "stozek": lambda: rowno(gf.cone_sprite(DLUGI_BOK)),
    "medal-braz": lambda: medal(BRAZ),
    "medal-srebro": lambda: medal(SREBRO),
    "medal-zloto": lambda: medal(ZLOTO),
}

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for nazwa, rob in ILUSTRACJE.items():
        im = rob()
        im.save(OUT / f"{nazwa}.png", optimize=True)
        print(f"{nazwa}.png  {im.width} × {im.height}")
