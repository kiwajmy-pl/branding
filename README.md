# Kiwajmy! – branding

Wszystko o wyglądzie marki w jednym miejscu: zasady, logo, kolory, kroje pisma, rysunki i gotowe
grafiki do mediów społecznościowych.

![Logo Kiwajmy!](social/wspolne/og-1200x630.png)

## Czego szukasz?

| Chcę… | Idź do |
|---|---|
| poznać zasady marki | [identyfikacja.md](identyfikacja.md), wersja z obrazkami: [identyfikacja.png](identyfikacja.png) |
| wziąć logo albo znak „K!” | [logo/](logo/) (SVG), [logo/png/](logo/png/) (PNG) |
| sprawdzić kolor albo krój | [tokens.json](tokens.json), [fonts/](fonts/) |
| wziąć rysunek bohatera, piłki, medalu | [ilustracje/](ilustracje/) |
| założyć lub uzupełnić profil | [social/](social/) |
| wkleić opis profilu albo pierwszy post | [social/teksty-profili.md](social/teksty-profili.md) |
| sprawdzić wymiary i pola bezpieczne | [social/wymagania-platform.md](social/wymagania-platform.md) |

## Najważniejsze zasady

| | |
|---|---|
| Kolory | fiolet `#6A3DF0` prowadzi, żółty `#FFD23F` to akcent (najwyżej 10%), noc `#14183A`, biały, lila `#F1EDFF` |
| Pismo | tytuły: Anybody 900, zawsze wersalikami, do 5 słów. Reszta: Instrument Sans |
| Logo | zawsze z pliku. Na fiolecie i nocy wersja jasna, na białym, lila i żółtym cała fioletowa |
| Kształty | płasko: bez gradientów, cieni i połysku. Bez tarcz herbowych, skrótów KS i FC, trzech pasków |
| Nazwa | zawsze z wykrzyknikiem: Kiwajmy! |
| Charakter | projekt edukacyjny, nie klub. Każdy materiał jest kompletny tam, gdzie go widać: nie odsyła na inną platformę |

## Jak coś zmienić

To repo jest źródłem prawdy. Strona i filmy używają kopii tych plików. Zmianę koloru, kroju albo
logo zaczyna się w `tokens.json`, potem odtwarza się pliki (macOS, [uv](https://docs.astral.sh/uv/), Google Chrome):

```
uv run tools/build_brand.py && bash tools/export.sh        # kroje, logo, tokens.css, ikony
for f in tools/social_*.py; do uv run --no-project python -I "$f"; done   # grafiki do profili
bash tools/brandbook.sh                                    # identyfikacja.html i .png
```

Jedną grafikę odtwarza się, podając fragment jej nazwy: `uv run --no-project python -I tools/social_youtube.py baner`.
Z opcją `--pola` powstaje też podgląd z polem bezpiecznym w `build/pola/`.

Rysunki z `ilustracje/` powstają z kodu filmów, którego tu nie ma (opis w `ilustracje/README.md`).

## Prawa

Nazwa, logo, rysunki i grafiki Kiwajmy! są udostępnione do wglądu. Wszelkie prawa zastrzeżone.
Kroje Anybody i Instrument Sans: licencja SIL Open Font License, pliki `OFL.txt` w `fonts/`.
