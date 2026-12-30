# Kiwajmy! Identyfikacja wizualna

Wersja 1.1 z 30 grudnia 2026. Ten dokument opisuje, jak wygląda marka i dlaczego. Obowiązuje
w filmach, na stronie kiwajmy.pl, w mediach społecznościowych i na koszulkach.

Wersja z obrazkami: `identyfikacja.html` (ten sam zakres, mniej tekstu).

## 1. Jak z tego korzystać

- **Jedno źródło prawdy to `tokens.json`.** Kolory, kroje pisma i ustawienia logo są zapisane
  tam i tylko tam. Z tego pliku powstają `tokens.css` (strona), pliki logo i wygląd filmów.
  Zmiana koloru zaczyna się od `tokens.json`, nigdy od poprawki w jednym filmie albo na jednej podstronie.
- **Logo bierzemy z plików**, nie przepisujemy go krojem pisma. Kropki w logo są powiększone
  i przesunięte, czego zwykły tekst nie odtworzy.
- Gdy czegoś w tym dokumencie nie ma, wybieramy rozwiązanie prostsze i bliższe temu, co już
  jest w filmie, a potem dopisujemy tu regułę.

## 2. Czym jest Kiwajmy!

Kiwajmy! to projekt edukacyjny: krótkie filmy, z których dzieci od 7 lat uczą się techniki
piłki nożnej, same albo z rodzicem. Do tego strona, kanały społecznościowe i własne koszulki.

**To nie jest klub.** Marka ma wyglądać jak drużyna, do której chce się należeć, ale nie może
udawać klubu ani konkurować ze strojem klubu, w którym dziecko trenuje. Stąd trzy stałe zasady:

1. Kolor główny spoza barw polskich klubów.
2. Okrągły znak „K!” zamiast tarczy herbowej. Bez skrótów KS i FC, gwiazdek, roku założenia.
3. Adres kiwajmy.pl widoczny na koszulce i w materiałach: widać, że to projekt.

Charakter: drużynowy, prosty, wesoły, bez dziecinnych ozdobników. Dziecko ma czuć, że to
poważny trening podany przystępnie.

## 3. Decyzje i ich powody

| Decyzja | Powód |
|---|---|
| Kolor główny: fiolet, akcent: żółty | Fioletu w polskiej piłce praktycznie nie ma (przegląd barw 51 klubów szczebla centralnego, M. Trela, Weszło, 2024), więc marka nie wygląda jak żaden klub. Żółty to kolor piłki w logo i wszystkiego, na co trzeba spojrzeć |
| Znak z kierunku A: szeroki napis z trzema kropkami | Trzy kropki to jedna piłka w trzech dotknięciach: raz, dwa, trzy. Proste kształty działają w jednym kolorze, w hafcie i w animacji |
| Dwa kroje: Anybody do tytułów i numerów, Instrument Sans do czytania | Krój tytułowy daje charakter, ale tekst do czytania musi mieć wyraźnie różne litery. Oba mają pełne polskie znaki i otwartą licencję OFL, więc można ich używać w filmach, na stronie i na produktach |
| Krój tytułowy zawsze wersalikami | W Anybody wielkie litery są tylko trochę wyższe od małych. „Żonglerka” wyglądałaby jak „żonglerka”, czyli jak błąd |
| Bohater filmu nosi koszulkę Kiwajmy! | Dziecko widzi w filmie tę samą koszulkę, którą może mieć. Film i koszulki pokazują jedną drużynę |
| Płasko: bez gradientów, cieni i połysku | Tak samo wygląda na ekranie, w sitodruku i w hafcie. Sitodruk liczy każdy kolor osobno i nie robi przejść tonalnych |
| Dwa paski, nigdy trzy | Trzy równoległe paski są znakiem innej marki sportowej |
| Na jasnym tle logo jest całe fioletowe | Żółta kropka na białym ma kontrast 1,4:1 i znika |

## 4. Logo

### Budowa

Napis „Kiwajmy!” krojem Anybody (grubość 900, szerokość 125). Kropki nad „i” i „j” oraz kropka
wykrzyknika są powiększone i przesunięte: pierwsza nisko, druga wysoko, trzecia na dole. To
jedna piłka w trzech chwilach. W czołówce filmu kropki pojawiają się po kolei.

Proporcje: szerokość do wysokości 4,56 : 1.

### Wersje i kiedy której używać

| Plik (`logo/`) | Wygląd | Na jakim tle |
|---|---|---|
| `kiwajmy-logo-jasne.svg` | białe litery, żółte kropki | fiolet, noc. **Wersja podstawowa** |
| `kiwajmy-logo-fiolet.svg` | całe fioletowe | biały, lila, żółty |
| `kiwajmy-logo-noc.svg` | całe w kolorze noc | jasne tło, gdy druk ma jeden ciemny kolor (pieczątka, faktura, grawer) |
| `kiwajmy-logo-biale.svg` | całe białe | ciemne lub kolorowe tło, gdy druk ma jeden kolor |

Każda wersja ma też plik PNG z przezroczystym tłem w `logo/png/` (szerokość 2400 px).

### Znak „K!”

Okrągły znak do miejsc, w których napis się nie mieści: zdjęcie profilowe, ikona strony,
pierś koszulki, naszywka.

| Plik (`logo/`) | Wygląd |
|---|---|
| `kiwajmy-znak-fiolet.svg` | fioletowe koło, białe „K” i pierścień, żółta kropka. **Podstawowy** |
| `kiwajmy-znak-zolty.svg` | żółte koło, fioletowe „K!” i pierścień |
| `kiwajmy-znak-noc.svg`, `kiwajmy-znak-bialy.svg` | jeden kolor |

### Pole ochronne

Wokół logo zostaje wolne miejsce równe wysokości małej litery, czyli około 1/10 szerokości
logo z każdej strony. Wokół znaku „K!”: 1/8 jego średnicy. W tym polu nie ma tekstu, krawędzi
kadru ani innych znaków.

### Najmniejsze wielkości

| | Ekran | Druk | Haft |
|---|---|---|---|
| Napis „Kiwajmy!” | 120 px szerokości | 30 mm | 55 mm |
| Znak „K!” | 24 px | 10 mm | 30 mm |

Poniżej tych wielkości zamiast napisu stosujemy znak „K!”. Wartości dla haftu wynikają
z ogólnych ograniczeń hafciarni (litery od około 5 mm wysokości, linie od około 0,5 mm)
i trzeba je potwierdzić u wykonawcy.

### Czego nie robić

- Nie przepisywać logo zwykłym tekstem i nie zmieniać kroju.
- Nie rozciągać, nie pochylać, nie obracać.
- Nie zmieniać kolorów poza czterema wersjami z tabeli. Żółte kropki tylko na fiolecie i nocy.
- Nie dodawać cienia, obrysu, gradientu ani połysku.
- Nie kłaść na zdjęciu ani na wzorze bez jednolitego tła pod spodem.
- Nie przesuwać kropek i nie zamieniać ich na rysunek piłki.
- Nie dopisywać do logo haseł ani nazw (na przykład „Akademia”, „FC”).

## 5. Kolory

### Kolory marki

| Nazwa | HEX | RGB | Rola |
|---|---|---|---|
| Fiolet | `#6A3DF0` | 106 · 61 · 240 | Kolor główny: tła, koszulka, przyciski, logo na jasnym tle |
| Żółty | `#FFD23F` | 255 · 210 · 63 | Piłka i akcent: kropki logo, etykiety, oznaczenia w filmie |
| Noc | `#14183A` | 20 · 24 · 58 | Tekst, obrysy rysunków, ciemne tła i panele |
| Biały | `#FFFFFF` | 255 · 255 · 255 | Litery na fiolecie i nocy, tło strony |
| Lila | `#F1EDFF` | 241 · 237 · 255 | Jasne tło sekcji i kart na stronie |
| Fiolet ciemny | `#4B24C4` | 75 · 36 · 196 | Stan naciśnięcia przycisku, cień koszulki w rysunku. Nie jest tłem marki |

To wartości ekranowe. Odpowiedniki Pantone i CMYK dobiera drukarnia
z wzornika, na podstawie wydruku próbnego.

### Proporcje

Fiolet prowadzi, żółty jest przyprawą. W jednym widoku: około 60% fioletu lub bieli jako tło,
30% drugiego z nich albo nocy, najwyżej 10% żółtego. Wyjątek: żółta koszulka i żółte tło
pojedynczej planszy w filmie pionowym.

### Dozwolone pary (kontrast według WCAG)

| Tekst | Tło | Kontrast | Do czego |
|---|---|---|---|
| Biały | Fiolet | 5,9 : 1 | każdy tekst |
| Biały | Noc | 17,2 : 1 | każdy tekst |
| Noc | Żółty | 11,9 : 1 | każdy tekst (etykiety, przyciski) |
| Noc | Biały, Lila | 15 : 1 i więcej | każdy tekst |
| Fiolet | Biały | 5,9 : 1 | każdy tekst, linki |
| Fiolet | Lila | 5,2 : 1 | każdy tekst |
| Żółty | Noc | 11,9 : 1 | każdy tekst |
| Żółty | Fiolet | 4,1 : 1 | tylko duży tekst (od 24 px) i kształty |
| Fiolet | Żółty | 4,1 : 1 | tylko duży tekst i logo |

### Zakazane pary

- Żółty tekst lub żółte kropki na białym i na lila (1,4 : 1).
- Fioletowy tekst na nocy (2,9 : 1).
- Biały tekst na żółtym.

### Kolory ze stałym znaczeniem

Tylko w lekcjach i tylko w tej roli. Nie zdobią strony ani koszulek.

| Nazwa | HEX | Znaczenie |
|---|---|---|
| Dobrze | `#2ECC71` | poprawny ruch: znaczek ✓, strzałka, podpis |
| Źle | `#EB4D4B` | błąd: znaczek ✗, kółko, strzałka |
| Brąz, Srebro, Złoto | `#CD7F32`, `#C6CDD8`, `#FFC828` | trzy progi zadania na końcu odcinka |

Zielony i czerwony zawsze idą w parze ze znaczkiem ✓ albo ✗, bo część dzieci tych kolorów nie rozróżnia.

### Kolory świata filmu

Niebo, trawa, żywopłot, skóra i włosy bohatera są zapisane w `tokens.json` w grupie `world`.
To kolory rysunku, a nie marki: nie trafiają do logo, na stronę ani na koszulki.

## 6. Pismo

| Rola | Krój | Plik (`fonts/static/`) | Gdzie |
|---|---|---|---|
| Tytuł | Anybody, grubość 900, szerokość 100 | `Anybody-Black.ttf` | tytuły odcinków, nagłówki plansz i strony. **Zawsze wersalikami** |
| Numer | Anybody, grubość 900, szerokość 70 | `Anybody-BlackNarrow.ttf` | liczniki, medale, numer na koszulce |
| Logo | Anybody, grubość 900, szerokość 125 | `Anybody-BlackWide.ttf` | wyłącznie logo (i tak bierzemy je z pliku) |
| Napis | Instrument Sans, grubość 700 | `InstrumentSans-Bold.ttf` | napisy w filmie, etykiety, przyciski |
| Tekst | Instrument Sans, grubość 500 i 600 | `InstrumentSans-Medium.ttf`, `InstrumentSans-SemiBold.ttf` | opisy, akapity, tekst pomocniczy |

Na stronę: `fonts/web/Anybody-Variable.woff2` i `fonts/web/InstrumentSans-Variable.woff2`.
Licencja obu krojów: SIL Open Font License (pliki `OFL.txt` w `fonts/anybody/` i `fonts/instrumentsans/`).

Zasady:

- Krój tytułowy tylko do krótkich tekstów: najwyżej około 5 słów. Dłuższy tekst zawsze Instrument Sans.
- Krój tytułowy zawsze wersalikami. Instrument Sans normalnie: wielka litera na początku zdania.
- Nie pogrubiamy sztucznie, nie pochylamy, nie rozstrzelamy małych liter.
- Tekst do czytania wyrównany do lewej. Wyśrodkowane mogą być tytuły i plansze.
- Polskie znaki zawsze pełne (ą ę ł ó ś ż ź ć ń). Cudzysłów „taki”, myślnik – ze spacjami, nie dywiz.
- Liczby w tekście lektora słownie, na ekranie cyframi.

Wielkości na stronie (punkt wyjścia):

| Element | Krój | Wielkość |
|---|---|---|
| Nagłówek strony (h1) | tytuł | 40–72 px, interlinia 1,0 |
| Nagłówek sekcji (h2) | tytuł | 28–40 px |
| Nagłówek karty (h3) | napis | 22–24 px |
| Tekst | tekst 500 | 18 px, interlinia 1,5 (nie mniej niż 16 px) |
| Drobny tekst | tekst 500 | 14 px |

## 7. Kształty i rysunek

- **Płasko.** Bez gradientów, cieni rzucanych pod elementy strony, połysku i efektu 3D.
  Jedyny cień to plama pod bohaterem i pod piłką w filmie.
- **Obrys rysunków w kolorze noc**, grubość około 5 px przy 1080p. Postać, piłka i but mają
  obrys; tła i panele nie.
- **Zaokrąglenia:** karty 24 px, małe elementy 12 px, etykiety i przyciski w pełni zaokrąglone („pigułka”).
- **Koło i kropka** to motyw marki (piłka, kropki logo, znak „K!”). Nie wprowadzamy tarcz,
  wstęg, gwiazdek ani laurów.
- **Piłka** jest zawsze biała z łatami w kolorze noc. Żółta kropka zastępuje piłkę tylko w logo.
- **Zdjęć nie używamy**: wszystko jest rysowane. Gdy kiedyś pojawią się zdjęcia dzieci
  w koszulkach, logo leży na jednolitym polu, nie na zdjęciu.
- **Oznaczenia w rysunku** (linie, strzałki, podpisy) są żółte. Na jasnym tle, na przykład na
  niebie, dostają ciemny obrys w kolorze noc.

## 8. Film (poziomy, 1920×1080)

| Element | Wygląd |
|---|---|
| Plansze (tytułowa, zasada w zbliżeniu, „Twoje zadanie”) | tło fiolet z ledwie widocznymi liniami boiska, panele w kolorze noc |
| Plansza tytułowa | u góry żółta pigułka „Odcinek N” i logo (kropki pojawiają się po kolei); tytuł krojem tytułowym, biały; podtytuł żółty; poziom gwiazdkami; po prawej podskakująca piłka |
| Napis w scenie | zawsze u góry kadru: pasek w kolorze noc (88% krycia), biały tekst Instrument Sans Bold 64 px, najwyżej około 5 słów |
| Etykieta przed napisem („Zasada 1”) | żółta pigułka, tekst noc |
| Podpisy w rysunku („kolana”, „patrz na piłkę”) | żółta pigułka, tekst noc, 36–50 px, najwyżej 3 słowa |
| Licznik | koło w kolorze noc, biała cyfra krojem numerów |
| Dobrze i źle | zielony ✓ i czerwony ✗, podpis w pigułce tego samego koloru |
| Medale | brąz, srebro, złoto na wstążce fioletowo-żółtej |
| Bohater | koszulka Kiwajmy!: fiolet z żółtą lamówką rękawa, białe spodenki, fioletowe getry z białym paskiem, żółte buty z dwoma fioletowymi paskami |
| Świat | to samo boisko w każdym odcinku: niebo, chmury, żywopłot, trawa w pasy, mała bramka |

Stałe zasady, które wynikają z poprawek do pierwszego odcinka: napisy nigdy na dole kadru
(tam są stopy i piłka), jedna rzecz porusza się naraz, po każdym zdaniu jest czas na patrzenie.

Logo w filmie jest na planszy tytułowej. Nie ma stałego znaku wodnego w rogu kadru: u góry
są napisy, na dole stopy.

Miniatura odcinka na YouTube: patrz `social/youtube/`.

## 9. Filmy pionowe (1080×1920)

- Ten sam wygląd co film poziomy: tło fiolet, panele noc, żółte akcenty, te same kroje.
- Wszystko, co ważne, mieści się w polu wolnym od przycisków danej platformy
  (pola: `social/wymagania-platform.md`).
- **Każdy materiał jest kompletny tam, gdzie go widać.** Film ani grafika nie odsyła na inną
  platformę i nie prosi o kliknięcie, komentarz ani subskrypcję. Film kończy się zadaniem.

## 10. Media społecznościowe

Gotowe pliki są w `social/`, po jednym katalogu na platformę. Każdy katalog ma README z tabelą:
który plik, gdzie go wgrać i jaki ma rozmiar. Wymiary i pola bezpieczne z linkami do źródeł:
`social/wymagania-platform.md`. Nazwy, opisy profili i teksty: `social/teksty-profili.md`.

- **Nazwa wszędzie ta sama:** Kiwajmy!, identyfikator `kiwajmy` (na Instagramie `kiwajmy.pl`).
- **Zdjęcie profilowe wszędzie to samo:** znak „K!” na fiolecie (`social/wspolne/profil-1080.png`).
  Platformy przycinają je do koła; znak jest na to przygotowany.
- **Baner i okładka:** tło fiolet z ledwie widocznymi liniami boiska, logo w wersji jasnej, jedno
  zdanie pod logo, bohater albo piłka z boku. Bez dat, promocji i list funkcji: baner ma się nie starzeć.
- **Grafika do posta:** tło fiolet, lila albo biały; jeden nagłówek krojem tytułowym; logo
  w odpowiedniej wersji; najwyżej jedna żółta etykieta.
- **Okładka rolki:** numer odcinka w żółtej pigułce, tytuł wersalikami, jeden rysunek. Tytuł musi
  być czytelny w siatce profilu, czyli przy szerokości około 130 px na telefonie.
- **Rysunki** bierzemy z `ilustracje/`. Nie przemalowujemy ich i nie dodajemy cieni.
- Na fiolecie bohater stoi na tle koła w kolorze lila, bo inaczej fioletowa koszulka zlewa się z tłem.
- Bohater nie zasłania logo i nie wchodzi w jego pole ochronne.

## 11. Strona kiwajmy.pl

Strona wczytuje `tokens.css` i używa zmiennych, nie wpisuje kolorów ręcznie.

| Zmienna | Wartość |
|---|---|
| `--kolor-fiolet`, `--kolor-zolty`, `--kolor-noc`, `--kolor-biel`, `--kolor-lila`, `--kolor-fiolet-ciemny` | kolory marki |
| `--sygnal-dobrze`, `--sygnal-zle`, `--sygnal-braz`, `--sygnal-srebro`, `--sygnal-zloto` | kolory ze stałym znaczeniem |
| `--font-tytul`, `--font-tekst` | Anybody, Instrument Sans |
| `--promien-maly`, `--promien-karta`, `--promien-pigulka` | 12 px, 24 px, pełne |

- **Tło:** biały albo lila. Sekcja otwierająca i stopka mogą być fioletowe.
- **Przycisk główny:** tło fiolet, tekst biały, pigułka; po najechaniu i naciśnięciu fiolet ciemny.
- **Przycisk wyróżniony** (jeden na widok, na fioletowym tle): tło żółty, tekst noc.
- **Linki:** fiolet, podkreślone. Sam kolor nie wystarcza do rozpoznania linku.
- **Karta odcinka:** tło lila albo noc, zaokrąglenie 24 px, numer odcinka krojem numerów, tytuł krojem napisów.
- **Fokus klawiatury:** obrys 3 px w kolorze noc na jasnym tle, żółty na fiolecie i nocy.
- **Ikona strony:** `web/favicon.svg`, `web/favicon-32.png`, `web/apple-touch-icon-180.png`, `web/icon-512.png`.
- Nagłówki krojem tytułowym dostają w CSS `text-transform: uppercase`, żeby zasada wersalików
  nie zależała od tego, jak ktoś wpisał tekst.

## 12. Koszulki i gadżety

Koszulka Kiwajmy! to koszulka do ćwiczeń w domu i na podwórku, obok stroju klubu, nie zamiast niego.

| Element | Zasada |
|---|---|
| Przód | znak „K!” na sercu, napis „Kiwajmy!” na piersi |
| Tył | trzy żółte kropki pod kołnierzem, imię (krój tytułowy, wersaliki), numer (krój numerów), adres kiwajmy.pl przy dolnym brzegu |
| Rękawy | jeden szeroki i jeden wąski pasek |
| Koszulka główna | fiolet; nadruk biały i żółty (2 kolory z przodu, 2 z tyłu) |
| Wersja żółta | żółta; nadruk fioletowy (1 kolor). Żółty nosi część klubów, dlatego to wersja dodatkowa |
| Wersja nocna | noc; nadruk biały i żółty |

- Tylko płaskie kolory, bez przejść tonalnych. W sitodruku każdy kolor to osobne sito, więc
  liczba kolorów wpływa na cenę.
- Imię i numer są na każdej koszulce inne, więc nanosi się je osobno.
- Kolorowy kołnierz i paski na rękawach to część kroju koszulki, a nie nadruk: wymagają
  szycia na zamówienie. Na gotowej koszulce zostają znak, napis, imię i numer.
- Na innych gadżetach (bidon, worek, naklejka, przypinka) te same zasady co dla logo:
  wersja dobrana do tła, pole ochronne, najmniejsza wielkość.
- Nie robimy szalików w barwach, proporczyków ani niczego, co udaje pamiątkę klubową.

## 13. Język na ekranie

- Mówimy do dziecka na „ty”, krótko i konkretnie: „Podbijaj piłkę stopą”.
- Na ekranie mało słów: jeden napis na scenę.
- Nazwa zawsze z wykrzyknikiem: „Kiwajmy!”. W zdaniu, które samo kończy się znakiem
  interpunkcyjnym, układamy tekst tak, żeby nazwa nie stała na końcu.

## 14. Lista kontrolna przed publikacją

1. Logo pochodzi z pliku i jest w wersji pasującej do tła.
2. Wokół logo jest pole ochronne i logo nie jest mniejsze, niż wolno.
3. Kolory są wyłącznie z tabeli. Żółty nie jest tekstem na białym.
4. Tytuły krojem tytułowym są wersalikami; reszta to Instrument Sans.
5. Polskie znaki i interpunkcja są poprawne.
6. Nie ma gradientów, cieni, trzech pasków, tarcz herbowych, skrótów KS i FC.
7. W filmie: napis u góry, nic nie zasłania stóp ani piłki, zielony i czerwony mają znaczki ✓ i ✗.
8. Grafika do mediów społecznościowych: wszystko, co ważne, jest w polu bezpiecznym danej platformy.

## 15. Pliki

| Ścieżka | Co |
|---|---|
| `tokens.json` | źródło prawdy: kolory, kroje, ustawienia logo, strój bohatera |
| `tokens.css` | zmienne CSS dla strony (powstaje z `tokens.json`) |
| `identyfikacja.md`, `identyfikacja.html`, `identyfikacja.png` | ten dokument i jego wersja z obrazkami |
| `logo/*.svg`, `logo/png/*.png` | logo i znak „K!” we wszystkich wersjach |
| `logo/geometry.json` | położenie kropek logo (dla animacji) |
| `fonts/static/`, `fonts/web/` | kroje do filmów i druku, kroje na stronę |
| `ilustracje/` | bohater, piłka, but, pachołek i medale na przezroczystym tle |
| `social/` | grafiki do profili i postów, po katalogu na platformę |
| `web/` | ikony strony |
| `img/` | kadry z filmu użyte w wersji z obrazkami |
| `tools/` | skrypty, które odtwarzają te pliki (opis w `README.md`) |
