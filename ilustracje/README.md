# Ilustracje

Rysunki z filmów jako pliki PNG z przezroczystym tłem, z marginesem 20 px, bez cienia i bez tła boiska.

| Plik | Co przedstawia | Rozmiar | Do czego |
|---|---|---|---|
| `zawodnik-zonglerka.png` | Zawodnik z boku, stopa uniesiona do podbicia, bez piłki | 818 × 1989 | Kompozycje, w których piłka leży osobno (`pilka.png`) |
| `zawodnik-zonglerka-z-pilka.png` | Zawodnik z boku, żongluje piłką | 786 × 1987 | Posty o żonglerce, wąskie pionowe miejsca |
| `zawodnik-przod.png` | Zawodnik z przodu, ręka na biodrze, piłka przy stopie | 1039 × 1991 | Banery, okładki, przedstawienie bohatera |
| `zawodnik-zwod.png` | Zwód z piłką, z przodu: szeroki wykrok w bok, piłka ucieka w drugą stronę | 1478 × 1990 | Banery i posty, w których ma być ruch |
| `zawodnik-zwod-bez-pilki.png` | Zwód bez piłki, z przodu: szeroki wykrok w bok, najniższa chwila ruchu | 1383 × 1985 | Materiały do odcinka 4 i inne ćwiczenia bez piłki |
| `zawodnik-przez-linie.png` | Zawodnik z przodu przeprowadza piłkę w bok; samej linii na rysunku nie ma | 998 × 1993 | Materiały do odcinka 2 |
| `zawodnik-bieg.png` | Zawodnik z przodu biegnie z piłką przy stopie | 1191 × 1992 | Materiały do odcinka 6, slalom, prowadzenie piłki |
| `zawodnik-z-nogi-na-noge.png` | Zawodnik z przodu, nisko na nogach, piłka między stopami | 1350 × 1990 | Posty o prowadzeniu piłki, małe rozmiary |
| `zawodnik-macha.png` | Zawodnik z przodu macha ręką, piłka przy stopie | 1166 × 1991 | Powitania, zapowiedzi |
| `pilka.png` | Piłka | 2004 × 2004 | Akcent, tło, osobny element |
| `but.png` | But z getrą, z boku | 1803 × 2000 | Posty o ułożeniu stopy |
| `stozek.png` | Pachołek | 2000 × 1912 | Posty o slalomie i przygotowaniu ćwiczenia |
| `medal-braz.png` | Brązowy medal, bez liczby | 1442 × 2000 | Pierwszy próg zadania |
| `medal-srebro.png` | Srebrny medal, bez liczby | 1442 × 2000 | Drugi próg zadania |
| `medal-zloto.png` | Złoty medal, bez liczby | 1442 × 2000 | Trzeci próg zadania |

Rozmiary w pikselach: szerokość × wysokość.

## Zasady

- Rysunków nie przekolorowujemy.
- Nie odbijamy ich w poziomie, jeśli odwróciłby się przez to napis lub numer.
- Nie dodajemy cienia, poświaty ani gradientu.
- Skalujemy tylko proporcjonalnie i nie powiększamy ponad rozmiar z tabeli.
- Najlepsze tła to fiolet, lila i biały. Na tle w kolorze noc obrys rysunku zlewa się z tłem,
  a ciemne łaty na brzegu piłki wyglądają jak wycięcia.

## Jak je odtworzyć

Pliki powstają z kodu rysunków używanego w filmach. Zmienna `KIWAJMY_FILMY` wskazuje katalog z narzędziami filmów:

```
KIWAJMY_FILMY=<katalog> uv run tools/ilustracje.py
```
