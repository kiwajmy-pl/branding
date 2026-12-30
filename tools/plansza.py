"""Wspólne elementy grafik do mediów społecznościowych i ich zapis do PNG.

Każda platforma ma swój skrypt tools/social_<platforma>.py z listą plansz; uruchomienie z katalogu repo:
  uv run --no-project python -I tools/social_youtube.py [--pola] [fragment-nazwy ...]
`--pola` zapisuje dodatkowo podgląd z zaznaczonym polem bezpiecznym w build/pola/ (poza gitem).
Kolory i kroje pochodzą z tokens.css, logo z logo/, rysunki z ilustracje/. Nic nie jest wpisane ręcznie.
Wymaga Google Chrome.
"""
import os
import shutil
import struct
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{overflow:hidden}
body{position:relative;font:500 32px/1.35 var(--font-tekst);color:var(--kolor-biel);background:var(--kolor-fiolet)}
img,svg{display:block}
.abs{position:absolute}
.tytul{font-family:var(--font-tytul);font-weight:900;font-stretch:100%;line-height:1;text-transform:uppercase}
.numer{font-family:var(--font-tytul);font-weight:900;font-stretch:70%;line-height:1}
.pigulka{display:inline-block;font-weight:700;line-height:1.2;padding:.28em .8em;border-radius:999px;background:var(--kolor-zolty);color:var(--kolor-noc);white-space:nowrap}
.pigulka.noc{background:var(--kolor-noc);color:var(--kolor-biel)}
"""


@dataclass
class Plansza:
    plik: str                       # ścieżka od katalogu repo, np. social/youtube/baner-2560x1440.png
    w: int
    h: int
    html: str                       # zawartość <body>; ścieżki do plików od katalogu repo, np. logo/x.svg
    css: str = ""
    pola: tuple = ()                # pola bezpieczne: (x, y, szerokość, wysokość[, "kolo"])
    przezroczyste: bool = False


def boisko(w, h, cx=0.5, cy=0.5, r=0.42, pola=True):
    """Ledwie widoczne linie boiska, jak na planszy tytułowej filmu. cx, cy: środek koła jako ułamek planszy."""
    x, y, s = w * cx, h * cy, max(3, min(w, h) // 200)
    boxes = (f'<rect x="{-s * 2}" y="{h * .22:.0f}" width="{w * .08:.0f}" height="{h * .56:.0f}"/>'
             f'<rect x="{w - w * .08 + s * 2:.0f}" y="{h * .22:.0f}" width="{w * .08:.0f}" height="{h * .56:.0f}"/>') if pola else ""
    return (f'<svg class="abs" style="inset:0" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" stroke="#FFFFFF" '
            f'stroke-opacity=".13" stroke-width="{s}"><circle cx="{x:.0f}" cy="{y:.0f}" r="{min(w, h) * r:.0f}"/>'
            f'<line x1="{x:.0f}" y1="0" x2="{x:.0f}" y2="{h}"/>{boxes}</svg>')


def obraz(plik, x, y, w, extra=""):
    """Plik z repo położony w punkcie (lewy górny róg), o zadanej szerokości."""
    if not os.path.exists(os.path.join(ROOT, plik)):
        raise SystemExit(f"brak pliku: {plik}")
    return f'<img class="abs" src="{plik}" style="left:{x}px;top:{y}px;width:{w}px;{extra}">'


def kolo(cx, cy, r, kolor="lila"):
    """Pełne koło w kolorze marki. Bohater ma fioletową koszulkę, więc na fiolecie staje na tle koła lila."""
    return f'<div class="abs" style="left:{cx - r}px;top:{cy - r}px;width:{2 * r}px;height:{2 * r}px;border-radius:50%;background:var(--kolor-{kolor})"></div>'


def _chrome(body, css, w, h, out, clear):
    html = (f'<!doctype html><html lang="pl"><meta charset="utf-8"><base href="file://{ROOT}/">'
            f'<link rel="stylesheet" href="tokens.css"><style>{CSS}body{{width:{w}px;height:{h}px;'
            f'{"background:transparent" if clear else ""}}}{css}</style><body>{body}</body></html>')
    tmp = tempfile.mkdtemp(prefix="kiwajmy-plansza-")
    try:
        page = os.path.join(tmp, "p.html")
        with open(page, "w", encoding="utf-8") as f:
            f.write(html)
        os.makedirs(os.path.dirname(out), exist_ok=True)
        # bez --run-all-compositor-stages-before-draw Chrome czasem zapisuje niedorysowany dół
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                        "--allow-file-access-from-files", f"--user-data-dir={tmp}/profil", "--default-background-color=00000000",
                        "--virtual-time-budget=4000", "--run-all-compositor-stages-before-draw", f"--window-size={w},{h}", f"--screenshot={tmp}/p.png", f"file://{page}"],
                       check=True, timeout=90, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        with open(f"{tmp}/p.png", "rb") as f:
            got = struct.unpack(">II", f.read(24)[16:24])
        if got != (w, h):
            raise RuntimeError(f"{out}: rozmiar {got}, miało być {(w, h)}")
        shutil.move(f"{tmp}/p.png", out)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def _pola(p):
    s = max(3, min(p.w, p.h) // 200)
    return "".join(f'<div class="abs" style="left:{b[0]}px;top:{b[1]}px;width:{b[2]}px;height:{b[3]}px;outline:{s}px dashed #00E5FF;'
                   f'{"border-radius:50%" if len(b) > 4 else ""}"></div>' for b in p.pola)


def zapisz(plansze):
    args = sys.argv[1:]
    pola = "--pola" in args
    szukane = [a for a in args if not a.startswith("--")]
    wybrane = [p for p in plansze if not szukane or any(s in p.plik for s in szukane)]
    prace = [(p.html, p.css, p.w, p.h, os.path.join(ROOT, p.plik), p.przezroczyste) for p in wybrane]
    if pola:
        prace += [(p.html + _pola(p), p.css, p.w, p.h, os.path.join(ROOT, "build", "pola", p.plik), p.przezroczyste) for p in wybrane if p.pola]
    with ThreadPoolExecutor(4) as ex:
        list(ex.map(lambda a: _chrome(*a), prace))
    for p in wybrane:
        kb = os.path.getsize(os.path.join(ROOT, p.plik)) / 1024
        print(f"{p.plik}  {p.w}x{p.h}  {kb:.0f} KB")
