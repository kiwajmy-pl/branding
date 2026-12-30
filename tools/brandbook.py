# /// script
# requires-python = ">=3.11"
# dependencies = ["fonttools", "uharfbuzz"]
# ///
"""The illustrated brand guide: identyfikacja.html (rules in words: identyfikacja.md).

Run from the repo root after build_brand.py:  uv run tools/brandbook.py   then  bash tools/boards.sh ../identyfikacja
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from brandlib import contrast
from build_brand import COL, TOK, LOGOS, SIGNS, logo_geometry, logo_svg
from shirts import shirt_a, pair, ink_line

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
GEO = json.load(open(os.path.join(ROOT, "logo", "geometry.json"), encoding="utf-8"))
C = COL


def rgb(h):
    return " · ".join(str(int(h[i:i + 2], 16)) for i in (1, 3, 5))


def on(h):
    """Readable text colour on a swatch."""
    return C["noc"] if contrast(C["noc"], h) > contrast(C["biel"], h) else C["biel"]


def swatch(name, h, role, big=True):
    cls = "sw" if big else "sw small"
    return f'<div class="{cls}" style="background:{h};color:{on(h)}"><b>{name}</b><span>{h.upper()}</span>' + (f"<span>RGB {rgb(h)}</span><em>{role}</em>" if big else "") + "</div>"


def tile(bg, file, cap, w=330):
    return f'<figure class="tile"><div style="background:{bg}"><img src="logo/{file}.svg" width="{w}"></div><figcaption><code>{file}.svg</code><br>{cap}</figcaption></figure>'


def pair_row(fg, bg, use):
    c = contrast(C[fg], C[bg])
    ok = "tak" if c >= 4.5 else "tylko duży" if c >= 3 else "nie"
    cls = "ok" if c >= 4.5 else "mid" if c >= 3 else "bad"
    return (f'<tr><td><i style="background:{C[bg]};color:{C[fg]}">Aa</i></td><td>{TOK["color"][fg]["name"]} na: {TOK["color"][bg]["name"].lower()}</td>'
            f'<td>{c:.1f} : 1</td><td class="{cls}">{ok}</td><td>{use}</td></tr>')


def dont(inner, cap):
    return f'<figure class="dont"><div>{inner}<b>✗</b></div><figcaption>{cap}</figcaption></figure>'


def clearspace():
    """Logo with its protected area: one x-height on every side."""
    w = 520
    x = GEO["x_height"] * w
    h = GEO["height"] * w
    W, H = w + 2 * x, h + 2 * x
    return (f'<div style="position:relative;width:{W:.0f}px;height:{H:.0f}px;background:{C["fiolet"]};border-radius:12px">'
            f'<div style="position:absolute;left:{x:.0f}px;top:{x:.0f}px;width:{w}px;height:{h:.0f}px;outline:2px dashed #ffffff88"></div>'
            f'<div style="position:absolute;left:0;top:0;width:{x:.0f}px;height:{x:.0f}px;background:#ffffff33;color:#fff;font:700 15px var(--font-tekst);display:flex;align-items:center;justify-content:center">x</div>'
            f'<div style="position:absolute;right:0;bottom:0;width:{x:.0f}px;height:{x:.0f}px;background:#ffffff33;color:#fff;font:700 15px var(--font-tekst);display:flex;align-items:center;justify-content:center">x</div>'
            f'<img src="logo/kiwajmy-logo-jasne.svg" width="{w}" style="position:absolute;left:{x:.0f}px;top:{x:.0f}px"></div>')


WORLD_PL = {"niebo_gora": "Niebo, góra", "niebo_dol": "Niebo, dół", "chmura": "Chmura", "zywoplot": "Żywopłot", "trawa": "Trawa",
            "trawa_pas": "Trawa, pas", "linia": "Linia boiska", "cien": "Cień", "pilka": "Piłka", "skora": "Skóra", "skora_cien": "Skóra, cień",
            "wlosy": "Włosy", "policzek": "Policzek"}

CSS = """
@import url("tokens.css");
*{box-sizing:border-box}
html,body{margin:0}
body{width:1800px;background:#fff;color:var(--kolor-noc);font:500 18px/1.5 var(--font-tekst)}
header{background:var(--kolor-fiolet);color:#fff;padding:80px 70px 64px;display:grid;grid-template-columns:1fr 640px;gap:70px;align-items:end}
header .k,.k{font:700 14px var(--font-tekst);letter-spacing:2.5px;text-transform:uppercase;opacity:.7}
header p{font-size:22px;margin:26px 0 0;max-width:760px}
header ul{margin:0;padding-left:20px;font-size:17px}header li{margin:6px 0}
section{padding:54px 70px 0}
h2{font:900 44px/1 var(--font-tytul);text-transform:uppercase;margin:0 0 6px}
h3{font:700 15px var(--font-tekst);letter-spacing:2px;text-transform:uppercase;opacity:.65;margin:30px 0 12px}
.lead{font-size:20px;max-width:1100px;margin:0 0 8px}
.row{display:flex;gap:20px;flex-wrap:wrap;align-items:flex-start}
figure{margin:0}
figcaption{font-size:14px;line-height:1.35;margin-top:8px;opacity:.85}
code{font:600 13px ui-monospace,Menlo,monospace;background:var(--kolor-lila);padding:1px 6px;border-radius:6px}
.tile div{width:400px;height:170px;border-radius:16px;display:flex;align-items:center;justify-content:center;box-shadow:inset 0 0 0 1px #14183a22}
.sign div{width:190px;height:190px;border-radius:16px;display:flex;align-items:center;justify-content:center;background:#e9e9ee}
.dont div{width:258px;height:130px;border-radius:14px;background:var(--kolor-lila);display:flex;align-items:center;justify-content:center;position:relative;overflow:hidden}
.dont b{position:absolute;right:8px;top:6px;width:30px;height:30px;border-radius:50%;background:var(--sygnal-zle);color:#fff;font-size:17px;line-height:30px;text-align:center}
.dont figcaption{max-width:258px}
.sws{display:grid;grid-template-columns:repeat(6,1fr);gap:14px}
.sw{border-radius:16px;padding:16px 16px 14px;min-height:200px;display:flex;flex-direction:column;justify-content:flex-end;font-size:14px;line-height:1.35;box-shadow:inset 0 0 0 1px #14183a22}
.sw b{font-size:20px}.sw em{font-style:normal;margin-top:8px;font-size:13px;opacity:.9}
.sw.small{min-height:84px;width:150px;padding:10px 12px}.sw.small b{font-size:15px}
table{border-collapse:collapse;font-size:16px}
td,th{padding:7px 16px 7px 0;text-align:left;border-bottom:1px solid #14183a1f;vertical-align:middle}
td i{display:inline-block;width:52px;text-align:center;border-radius:8px;font-style:normal;font-weight:700;padding:2px 0;box-shadow:inset 0 0 0 1px #14183a22}
.ok{color:#0b7a3e;font-weight:700}.mid{color:#8a5a00;font-weight:700}.bad{color:#c0271f;font-weight:700}
.two{display:grid;grid-template-columns:1fr 1fr;gap:50px}
.disp{font:900 96px/1 var(--font-tytul);text-transform:uppercase;margin:0}
.num{font:900 84px/1 var(--font-tytul);font-stretch:70%;margin:8px 0 0;letter-spacing:2px}
.frames{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.frames img{width:100%;border-radius:12px;display:block}
.tz img{height:318px;border-radius:12px;display:block}
.web{border-radius:20px;overflow:hidden;box-shadow:0 0 0 2px #14183a22;width:1000px}
.web nav{display:flex;align-items:center;justify-content:space-between;padding:18px 28px;background:#fff}
.web nav span{font-weight:600;margin-left:26px}
.web .hero{background:var(--kolor-fiolet);color:#fff;padding:46px 28px 50px}
.web .hero h4{font:900 54px/1 var(--font-tytul);text-transform:uppercase;margin:0 0 14px}
.web .hero p{margin:0 0 24px;font-size:20px;max-width:560px}
.btn{display:inline-block;font:700 17px var(--font-tekst);padding:12px 26px;border-radius:999px}
.cards{display:flex;gap:18px;padding:28px;background:var(--kolor-lila)}
.card{background:#fff;border-radius:24px;padding:18px 20px;display:flex;gap:16px;align-items:center;flex:1}
.card .n{font:900 60px/1 var(--font-tytul);font-stretch:70%;color:var(--kolor-fiolet)}
.card b{display:block;font-size:19px}.card small{font-size:15px;opacity:.75}
.shirts{display:flex;gap:26px;align-items:flex-start;flex-wrap:wrap}
.shirt{background:#e3e5ea;border-radius:20px;padding:14px 14px 16px}
.shirt>div:first-child{display:flex;gap:4px}
.shirt>span{display:block;font-weight:700;margin:4px 6px 2px}
.inks{display:flex;flex-wrap:wrap;gap:4px 10px;align-items:center;font-size:14px;margin:3px 6px 0}
.inks b{min-width:98px}.ink{display:inline-flex;align-items:center;gap:5px}
.ink i{width:14px;height:14px;border-radius:50%;box-shadow:inset 0 0 0 1px #00000040;display:inline-block}
.av{display:flex;gap:18px;align-items:flex-end}
.av img{border-radius:50%;display:block}
footer{margin:60px 70px 0;padding:26px 0 70px;border-top:2px solid #14183a22;display:grid;grid-template-columns:1fr 1fr;gap:50px;font-size:16.5px}
footer ol,footer ul{margin:0;padding-left:22px}footer li{margin:5px 0}
"""


def build():
    g = logo_geometry()
    bad_dots = logo_svg(g, C["fiolet"], C["zolty"]).replace("<svg ", '<svg width="200" ')
    bad_col = logo_svg(g, TOK["signal"]["zle"]["hex"], C["noc"]).replace("<svg ", '<svg width="200" ')
    logo_tiles = "".join([
        tile(C["fiolet"], "kiwajmy-logo-jasne", "Podstawowa: na fiolecie"),
        tile(C["noc"], "kiwajmy-logo-jasne", "Ta sama wersja na nocy"),
        tile(C["biel"], "kiwajmy-logo-fiolet", "Na białym i lila: całe fioletowe"),
        tile(C["zolty"], "kiwajmy-logo-fiolet", "Na żółtym: całe fioletowe"),
    ]) + "".join([
        tile(C["biel"], "kiwajmy-logo-noc", "Jeden ciemny kolor: pieczątka, faktura, grawer"),
        tile("#8A8F98", "kiwajmy-logo-biale", "Jeden jasny kolor na dowolnym ciemnym tle"),
    ])
    signs = "".join(f'<figure class="sign"><div><img src="logo/{n}.svg" width="150"></div><figcaption><code>{n}.svg</code></figcaption></figure>' for n in SIGNS)
    donts = "".join([
        dont('<img src="logo/kiwajmy-logo-fiolet.svg" width="200" style="transform:scaleX(1.25) scaleY(.7)">', "Nie rozciągać"),
        dont('<img src="logo/kiwajmy-logo-fiolet.svg" width="200" style="transform:rotate(-12deg)">', "Nie obracać"),
        dont(bad_dots, "Żółte kropki nie na jasnym tle"),
        dont(bad_col, "Nie zmieniać kolorów"),
        dont('<img src="logo/kiwajmy-logo-fiolet.svg" width="200" style="filter:drop-shadow(5px 6px 0 #14183a)">', "Bez cienia i obrysu"),
        dont('<span style="font:900 40px Arial Black,Arial;color:#6A3DF0">Kiwajmy!</span>', "Nie przepisywać innym krojem"),
    ])
    sws = "".join(swatch(v["name"], v["hex"], v["role"]) for v in TOK["color"].values())
    sig = "".join(swatch(v["name"], v["hex"], "", big=False) for v in TOK["signal"].values())
    world = "".join(swatch(WORLD_PL.get(k, k), v, "", big=False) for k, v in TOK["world"].items())
    pairs = "".join([
        pair_row("biel", "fiolet", "każdy tekst"), pair_row("biel", "noc", "każdy tekst"), pair_row("noc", "zolty", "etykiety, przycisk wyróżniony"),
        pair_row("noc", "lila", "tekst na stronie"), pair_row("fiolet", "biel", "linki, logo"), pair_row("fiolet", "lila", "tekst, logo"),
        pair_row("zolty", "noc", "każdy tekst"), pair_row("zolty", "fiolet", "kropki logo, podtytuł, kształty"), pair_row("fiolet", "zolty", "logo, duży tytuł"),
        pair_row("zolty", "biel", "zakazane"), pair_row("fiolet", "noc", "zakazane dla tekstu"),
    ])
    frames = "".join(f'<figure><img src="img/film-{n}.jpg"><figcaption>{cap}</figcaption></figure>' for n, cap in [
        ("title", "Plansza tytułowa: żółta pigułka z numerem, logo, tytuł wersalikami, żółty podtytuł."),
        ("napis", "Napis zawsze u góry, na pasku w kolorze noc. Licznik: koło noc, cyfra krojem numerów."),
        ("zblizenie", "Plansza zasady: tło fiolet, panele noc, podpisy w żółtych pigułkach."),
        ("porownanie", "Dobrze i źle: zielony ✓ i czerwony ✗, zawsze ze znaczkiem."),
        ("oznaczenia", "Oznaczenia żółte; na niebie z ciemnym obrysem. Bohater nosi koszulkę Kiwajmy! z żółtą lamówką."),
        ("zadanie", "„Twoje zadanie”: brąz, srebro, złoto na wstążce fioletowo-żółtej."),
    ])
    tz = "".join(f'<figure><img src="img/zapowiedz-{n}.jpg"><figcaption>{cap}</figcaption></figure>' for n, cap in [
        ("haczyk", "Pytanie"), ("wskazowka", "Jedna wskazówka"), ("wyzwanie", "Wyzwanie")])
    c = C
    kits = [
        ("Główna: fiolet", shirt_a(c["fiolet"], c["biel"], c["zolty"], (c["fiolet"], c["biel"], c["biel"]), c["zolty"], c["zolty"], c["biel"], "ZOSIA", "7"), 290),
        ("Żółta", shirt_a(c["zolty"], c["fiolet"], c["fiolet"], (c["zolty"], c["fiolet"], c["fiolet"]), c["fiolet"], c["fiolet"], c["biel"], "FRANEK", "10"), 200),
        ("Nocna", shirt_a(c["noc"], c["biel"], c["zolty"], (c["noc"], c["biel"], c["biel"]), c["zolty"], c["zolty"], c["biel"], "ŁUCJA", "4"), 200),
    ]
    shirts = ""
    for cap, s, w in kits:
        f, b = pair(s, w)
        shirts += f'<div class="shirt"><div>{f}{b}</div><span>{cap}</span>{ink_line("Przód", s["front"], s["body"])}{ink_line("Tył", s["back"], s["body"])}</div>'
    return f"""<!doctype html><html lang="pl"><meta charset="utf-8"><title>Kiwajmy! — identyfikacja wizualna</title>
<style>{CSS}</style>
<header><div><div class="k">Identyfikacja wizualna · wersja {TOK['brand']['version']} · {TOK['brand']['date']}</div>
<img src="logo/kiwajmy-logo-jasne.svg" width="820" style="display:block;margin-top:34px">
<p>{TOK['brand']['what']} Marka ma wyglądać jak drużyna, do której chce się należeć, ale nie udaje klubu.</p></div>
<ul><li>Pełne zasady słowami: <b>identyfikacja.md</b>.</li><li>Kolory, kroje i ustawienia logo: <b>tokens.json</b> (jedyne źródło prawdy).</li>
<li>Film, strona i koszulki czytają te same wartości.</li><li>Imiona, numery i teksty na stronie są przykładowe.</li></ul></header>

<section><h2>Logo</h2><p class="lead">Trzy kropki to jedna piłka w trzech dotknięciach: raz, dwa, trzy. Logo zawsze z pliku, nigdy przepisane.</p>
<h3>Wersje</h3><div class="row">{logo_tiles}</div>
<h3>Znak „K!”: profil, ikona, pierś koszulki</h3><div class="row">{signs}</div>
<div class="two"><div><h3>Pole ochronne: x = wysokość małej litery, około 1/10 szerokości</h3>{clearspace()}</div>
<div><h3>Najmniejsze wielkości na ekranie</h3><div class="row" style="align-items:center;gap:34px"><figure><img src="logo/kiwajmy-logo-fiolet.svg" width="120"><figcaption>napis: 120 px</figcaption></figure>
<figure><img src="logo/kiwajmy-znak-fiolet.svg" width="24"><figcaption>znak: 24 px</figcaption></figure></div>
<p style="font-size:15.5px;margin:14px 0 0">Druk: napis 30 mm, znak 10 mm. Haft: napis 55 mm, znak 30 mm (do potwierdzenia u wykonawcy).</p></div></div>
<h3>Czego nie robić</h3><div class="row">{donts}</div></section>

<section><h2>Kolory</h2><p class="lead">Fiolet prowadzi, żółty jest akcentem. Fioletu w polskiej piłce praktycznie nie ma, więc marka nie wygląda jak żaden klub.</p>
<h3>Kolory marki</h3><div class="sws">{sws}</div>
<div class="two"><div><h3>Pary tekstu i tła (kontrast WCAG)</h3><table><tr><th></th><th>Para</th><th>Kontrast</th><th>Tekst?</th><th>Do czego</th></tr>{pairs}</table></div>
<div><h3>Kolory ze stałym znaczeniem (tylko w lekcjach)</h3><div class="row" style="gap:10px">{sig}</div>
<h3>Kolory świata filmu (nie są kolorami marki)</h3><div class="row" style="gap:10px">{world}</div></div></div></section>

<section><h2>Pismo</h2><div class="two"><div><h3>Tytuł: Anybody 900, zawsze wersalikami</h3><p class="disp">Żonglerka</p><p class="disp" style="font-size:44px;margin-top:10px">Zażółć gęślą jaźń</p>
<h3>Numer: Anybody 900, wąski</h3><p class="num">0 1 2 3 4 5 6 7 8 9</p></div>
<div><h3>Napis i tekst: Instrument Sans</h3><p style="font:700 34px/1.2 var(--font-tekst);margin:0 0 12px">Nisko – najwyżej do kolan</p>
<p style="font-size:20px;margin:0 0 10px">Podbijaj piłkę stopą. Stopa twarda jak deska, palce lekko do góry. Liczy się równo, a nie szybko: raz, dwa, trzy!</p>
<p style="font-size:16px;margin:0;opacity:.8">Krój tytułowy tylko do krótkich tekstów (do około 5 słów). Wszystko, co się czyta, składamy Instrument Sans: 18 px na stronie, 64 px w napisach filmu.</p></div></div></section>

<section><h2>Film</h2><p class="lead">Kadry z odcinka 1 po przejściu na ten wygląd.</p><div class="frames">{frames}</div></section>

<section><h2>Filmy pionowe i media społecznościowe</h2><div class="two"><div><h3>Wyzwanie 9:16 (kadry z wersji na Instagram)</h3><div class="row tz">{tz}</div></div>
<div><h3>Zdjęcie profilowe: platformy przycinają do koła</h3><div class="av"><img src="social/wspolne/profil-1080.png" width="180"><img src="social/wspolne/profil-1080.png" width="98"><img src="social/wspolne/profil-1080.png" width="48"><img src="social/wspolne/profil-1080.png" width="32"></div>
<h3>Baner YouTube: ramka pokazuje pole widoczne na każdym urządzeniu</h3><div style="position:relative;width:760px"><img src="social/youtube/baner-2560x1440.png" width="760" style="display:block;border-radius:12px">
<div style="position:absolute;left:{(2560 - 1542) / 2 / 2560 * 760:.0f}px;top:{(1440 - 422) / 2 / 2560 * 760:.0f}px;width:{1542 / 2560 * 760:.0f}px;height:{422 / 2560 * 760:.0f}px;outline:2px dashed #ffd23f"></div></div></div></div></section>

<section><h2>Strona</h2><p class="lead">Szkic komponentów zbudowany na zmiennych z <code>tokens.css</code>. Teksty przykładowe.</p>
<div class="row" style="gap:40px"><div class="web"><nav><img src="logo/kiwajmy-logo-fiolet.svg" width="170"><div><span>Odcinki</span><span>Dla rodziców</span><span>Koszulki</span></div></nav>
<div class="hero"><h4>Trenuj z piłką w domu</h4><p>Krótkie filmy dla dzieci 7+. Jedna piłka, kawałek podłogi i kilka minut dziennie.</p><span class="btn" style="background:var(--kolor-zolty);color:var(--kolor-noc)">Zobacz odcinek 1</span></div>
<div class="cards"><div class="card"><span class="n">1</span><div><b>Żonglerka</b><small>Podbijanie piłki · 1 min</small></div></div><div class="card"><span class="n">2</span><div><b>Wewnętrzna część stopy</b><small>1 min</small></div></div></div></div>
<div><h3 style="margin-top:0">Przyciski</h3><p><span class="btn" style="background:var(--kolor-fiolet);color:#fff">Główny</span> &nbsp; <span class="btn" style="background:var(--kolor-fiolet-ciemny);color:#fff">Naciśnięty</span></p>
<p style="background:var(--kolor-fiolet);padding:16px;border-radius:16px;width:fit-content"><span class="btn" style="background:var(--kolor-zolty);color:var(--kolor-noc)">Wyróżniony</span></p>
<h3>Link i fokus</h3><p><span style="color:var(--kolor-fiolet);text-decoration:underline;font-weight:600">Zobacz wszystkie odcinki</span></p>
<p><span class="btn" style="background:var(--kolor-fiolet);color:#fff;outline:3px solid var(--kolor-noc);outline-offset:3px">Fokus klawiatury</span></p>
<h3>Zaokrąglenia</h3><p style="font-size:16px;margin:0">karta 24 px · mały element 12 px · etykieta i przycisk: pigułka</p></div></div></section>

<section><h2>Koszulki</h2><p class="lead">Koszulka do ćwiczeń w domu i na podwórku, obok stroju klubu. Znak „K!” na sercu, napis na piersi, z tyłu imię, numer i adres strony.</p>
<div class="shirts">{shirts}</div></section>

<footer><div><h3 style="margin-top:0">Przed publikacją</h3><ol><li>Logo z pliku, w wersji pasującej do tła, z polem ochronnym.</li><li>Kolory tylko z tabeli; żółty nigdy jako tekst na białym.</li>
<li>Tytuły wersalikami krojem Anybody, reszta Instrument Sans.</li><li>Polskie znaki i interpunkcja poprawne.</li><li>Bez gradientów, cieni, trzech pasków, tarcz herbowych, KS i FC.</li>
<li>W filmie napis u góry; nic nie zasłania stóp ani piłki.</li></ol></div></footer>
<script>addEventListener('load', () => document.body.setAttribute('data-h', Math.ceil(document.body.getBoundingClientRect().height)))</script></html>"""


if __name__ == "__main__":
    out = os.path.join(ROOT, "identyfikacja.html")
    open(out, "w", encoding="utf-8").write(build())
    print("wrote", out)
