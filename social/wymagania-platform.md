# Wymagania graficzne platform: YouTube, Instagram, TikTok, Facebook

Stan na 30 grudnia 2026. Dokument mówi, w jakim rozmiarze przygotować każdy plik i gdzie wolno umieścić napis, logo i twarz.

Jak czytać tabele:

- **Pole bezpieczne** to prostokąt w pikselach pliku: `x, y, szerokość, wysokość`, liczony od lewego górnego rogu. Poza nim ma być tylko tło.
- **[P]** – liczba ze strony samej platformy.
- **[P*]** – liczba ze strony platformy, której nie dało się otworzyć bezpośrednio. Odczytana z artykułów, które ją cytują.
- **[Z]** – liczba tylko z zewnętrznych artykułów lub pomiarów.
- **[W]** – nasze wyliczenie albo nasz zapas. Platforma tego nie podaje.

## Zdjęcie profilowe: jeden plik na wszystkie platformy

Plik 1080 × 1080 px, PNG, kwadrat bez zaokrąglonych rogów. Na Instagramie, TikToku i Facebooku widać go jako koło, na YouTubie także przyjmujemy koło.

- Widoczne koło: środek 540, 540, promień 540.
- Pole bezpieczne: `180, 180, 720, 720` [W]. Największy kwadrat, który mieści się w kole, ma bok 763 px. Zostawiamy zapas.
- Znak musi być czytelny przy 32 px, bo tak mały bywa obok postów i komentarzy na Instagramie ([pomiar](https://www.breakreach.com/guides/instagram-profile-picture-size)) [Z].

## YouTube

| Element | Rozmiar pliku | Limit | Pole bezpieczne / kadrowanie | Źródło |
|---|---|---|---|---|
| Zdjęcie profilowe | 1080 × 1080 [W]; wyświetlane w 98 × 98 [P]. Minimum: nie znaleziono | 15 MB; JPG, PNG, BMP lub GIF bez animacji [P] | `180, 180, 720, 720` [W] | [YouTube: wygląd kanału](https://support.google.com/youtube/answer/10456525?hl=en) |
| Baner kanału | 2560 × 1440, minimum 2048 × 1152 [P] | 6 MB [P] | `509, 509, 1542, 422`. YouTube podaje 1235 × 338 dla pliku 2048 × 1152 [P]; to samo pole przeliczone ×1,25 i wyśrodkowane [W]. Telewizor pokazuje cały obraz. Komputer pokazuje pas `0, 509, 2560, 423`, tablet `353, 509, 1855, 423` [Z] | [YouTube: wygląd kanału](https://support.google.com/youtube/answer/10456525?hl=en), [kadry urządzeń](https://www.breakreach.com/guides/youtube-banner-size) |
| Miniatura filmu poziomego | 3840 × 2160 (16:9), minimum 640 px szerokości [P] | 50 MB; JPG lub PNG [P]. Konto musi być zweryfikowane [P] | `192, 108, 3456, 1944` [W]. Prawy dolny róg zostawić bez napisów, bo leży tam czas trwania filmu; jego rozmiaru nie znaleziono | [YouTube: miniatury](https://support.google.com/youtube/answer/72431?hl=en) |
| Miniatura Shorts | 2160 × 3840 (9:16), minimum 640 px wysokości [P] | 50 MB z komputera; JPG lub PNG [P] | `160, 880, 1840, 1720` [W], czyli wspólne pole okładek pionowych (niżej) razy 2. Siatka kanału pokazuje 2:3 = `0, 300, 2160, 3240`, część widoków 4:5 = `0, 570, 2160, 2700` [Z] | [YouTube: miniatury](https://support.google.com/youtube/answer/72431?hl=en), [kadr 2:3](https://www.twellow.com/custom-thumbnail-youtube-shorts-mobile-guide/), [kadr 4:5](https://www.pod2reels.com/tools/youtube-shorts-thumbnail-size) |
| Okładka playlisty | 1280 × 1280, kwadrat. Własna okładka istnieje, a proporcje 1:1 (tolerancja 5%) podaje dokumentacja dla programistów [P]. Rozmiar w pikselach: [Z] | 50 MB; JPG lub PNG [P] | `64, 64, 1152, 1152` [W] | [YouTube: okładka playlisty](https://support.google.com/youtube/answer/15400119?co=GENIE.Platform%3DDesktop&hl=en), [YouTube API](https://developers.google.com/youtube/data/reference/rest/v3/playlistImages/insert), [rozmiar](https://wthumb.co/blog/youtube-playlist-thumbnail) |
| Znak wodny | Kwadrat, minimum 150 × 150 [P] | poniżej 1 MB [P] | **Nie robimy**: nie działa na filmach dla dzieci [P] | [YouTube: wygląd kanału](https://support.google.com/youtube/answer/10456525?hl=en) |

## Instagram

| Element | Rozmiar pliku | Limit | Pole bezpieczne / kadrowanie | Źródło |
|---|---|---|---|---|
| Zdjęcie profilowe | 1080 × 1080 [Z]. Instagram nie podaje rozmiaru ani minimum; często powtarzane 320 × 320 dotyczy zdjęć w postach | nie znaleziono | `180, 180, 720, 720` [W] | [omówienie](https://www.breakreach.com/guides/instagram-profile-picture-size) |
| Okładka wyróżnionej relacji | 1080 × 1920 [Z]. Instagram nie podaje rozmiaru | nie znaleziono osobnego limitu | Widoczne koło: środek 540, 960, promień 540. Pole: `180, 600, 720, 720`. Góra i dół po 420 px znikają [Z]. Sama ikona najlepiej 400–500 px szerokości [Z] | [obliczenia koła](https://www.aisocialmedianow.com/blog/instagram-highlight-covers), [rozmiar ikony](https://selzee.com/blog/instagram-highlight-covers) |
| Okładka rolki | 1080 × 1920 (9:16) | 8 MB, JPEG, sRGB przy publikacji przez API [P] | `80, 440, 920, 860` [W]. Siatka profilu pokazuje 3:4 = `0, 240, 1080, 1440` [Z]; zakładka Rolki całe 9:16 [Z]. Według API rolka udostępniona na tablicy ma okładkę 1:1 = `0, 420, 1080, 1080` [P]. Okładki nie da się zmienić po publikacji [P] | [Meta API](https://developers.facebook.com/documentation/instagram-platform/instagram-graph-api/reference/ig-user/media), [Instagram: rozmiar rolek](https://help.instagram.com/1038071743007909), [pomiar siatki](https://www.markstudios.com/tools/instagram-reel-cover-template), [zakładka Rolki](https://fooh.com/tools/safe-zones/instagram-grid) |
| Post i karuzela | 1080 × 1350 (4:5), ten sam plik dla Facebooka. W aplikacji można też 1080 × 1440 (3:4) [P] | Aplikacja: do 1080 px szerokości, proporcje od 1,91:1 do 3:4 [P]. API: 8 MB, JPEG, od 1,91:1 do 4:5 [P]. Karuzela: do 20 plików w jednej proporcji [P*] | `64, 64, 952, 1222` [W]. Siatka 3:4 obcina po 34 px z boków = widać `34, 0, 1012, 1350` [Z]. Na siatce widać tylko pierwszy slajd [P*] | [Instagram: rozdzielczość zdjęć](https://help.instagram.com/1631821640426723), [Meta API](https://developers.facebook.com/documentation/instagram-platform/instagram-graph-api/reference/ig-user/media), [siatka i karuzela](https://selzee.com/blog/instagram-carousel) |
| Relacja | 1080 × 1920 [P*] | 8 MB, JPEG przy publikacji przez API [P] | `65, 269, 950, 979`: wolne 14% góry, 35% dołu i po 6% z boków. To zalecenie Mety dla reklam [P*]; dla zwykłych relacji nie znaleziono | [Meta API](https://developers.facebook.com/documentation/instagram-platform/instagram-graph-api/reference/ig-user/media), [omówienie zaleceń Mety](https://www.breakreach.com/guides/instagram-story-size) |

## TikTok

| Element | Rozmiar pliku | Limit | Pole bezpieczne / kadrowanie | Źródło |
|---|---|---|---|---|
| Zdjęcie profilowe | 1080 × 1080 [W]; minimum 20 × 20 [P]. Zalecany rozmiar: TikTok nie podaje, poradniki piszą 200 × 200 [Z] | nie znaleziono | `180, 180, 720, 720` [W] | [TikTok: zdjęcie profilowe](https://support.tiktok.com/en/getting-started/setting-up-your-profile/adding-a-profile-photo-or-video) |
| Okładka filmu | 1080 × 1920 (9:16) [P] | nie znaleziono | `80, 440, 920, 860` [W]. Siatka profilu pokazuje 3:4 = `0, 240, 1080, 1440` [Z]. Licznik wyświetleń leży na dole kafelka, od około y = 1430. Napis „Przypięte" zajmuje lewy górny róg, około `40, 280, 254, 89` [Z] | [TikTok: okładki](https://www.tiktok.com/creator-academy/article/video-covers-thumbnails), [pomiar siatki](https://gridstats.io/guides/tiktok-cover-photo/) |
| Post ze zdjęciami | 1080 × 1920 [Z]. TikTok nie podaje rozmiaru projektu | Do 35 zdjęć; przez API WebP lub JPEG, do 1080p, 20 MB na zdjęcie [P] | Pierwszy slajd: `80, 440, 920, 860` [W]. Pozostałe: `80, 240, 920, 1360`; z prawej są przyciski, na dole opis [Z] | [TikTok API: wymagania](https://developers.tiktok.com/doc/content-posting-api-media-requirements), [pola interfejsu](https://thumbcrafted.com/guide/tiktok-cover-size) |
| Baner profilu | nie istnieje [Z] | – | **Nie robimy** | [rozmiary TikToka](https://gridstats.io/social-media-sizes/tiktok/) |

## Facebook (strona)

| Element | Rozmiar pliku | Limit | Pole bezpieczne / kadrowanie | Źródło |
|---|---|---|---|---|
| Zdjęcie profilowe | 1080 × 1080 [W]; Facebook zaleca 320 × 320, a pokazuje 176 × 176 na komputerze i 196 × 196 na telefonie [P*]. Minimum: nie znaleziono | nie znaleziono; dla logo zalecany PNG [P*] | Przycięte do koła [P*]. `180, 180, 720, 720` [W] | [Facebook: wymiary](https://www.facebook.com/help/125379114252045), [odczyt z listopada 2026](https://www.xconvert.com/blog/facebook-profile-cover-photo-size) |
| Zdjęcie w tle | 1920 × 1080 (16:9) [W]. Minimum 400 × 150; najszybciej ładuje się JPG 851 × 315 poniżej 100 KB [P*] | 100 KB to rada, nie limit [P*]. Dla logo i tekstu zalecany PNG [P*] | `480, 290, 1344, 410` [W]. Komputer: 16:9 = cały plik. Telefon: 2,4:1 [P*], po wyśrodkowaniu `0, 140, 1920, 800` [W]. Zdjęcie profilowe zasłania lewą stronę, na telefonie około 40 px ekranu od dołu [P*] | [Facebook: wymiary](https://www.facebook.com/help/125379114252045), [porównanie dwóch stron pomocy](https://outfeed.ai/blog/facebook-cover-photo-size/) |
| Okładka rolki | 1080 × 1920 [Z] | nie znaleziono | `80, 440, 920, 860` [W]. Siatka pokazuje około 3:4 = `0, 240, 1080, 1440`, a na jej dolnych 60–80 px może być licznik [Z] | [pomiar](https://thumbcrafted.com/guide/facebook-reels-cover) |
| Post na tablicy | 1080 × 1350 (4:5) albo 1080 × 1080 [Z]. Meta zaleca 4:5 w reklamach [P*] | dla zwykłych postów nie znaleziono | `64, 64, 952, 1222` dla 4:5 [W] | [omówienie](https://postprism.app/blog/facebook-aspect-ratios) |

Dlaczego tło ma 1920 × 1080, a nie 851 × 315: plik 851 × 315 jest szerszy niż oba kadry, które opisuje Facebook, więc może stracić boki. Plik 16:9 zachowuje całą szerokość na komputerze i na telefonie, a traci najwyżej górę i dół.

## Jedna okładka pionowa na wszystkie platformy

Plik 1080 × 1920, wspólne pole bezpieczne `80, 440, 920, 860` [W]. Mieści się ono w siatce 3:4, w kadrze 4:5 i w kwadracie 1:1. Omija też licznik i napis „Przypięte" na TikToku oraz pinezkę na Instagramie. Dla Shorts ten sam projekt zapisujemy w 2160 × 3840, z polem `160, 880, 1840, 1720`.

## Limity tekstów

Liczba znaków ze spacjami.

| Pole | YouTube | Instagram | TikTok | Facebook (strona) |
|---|---|---|---|---|
| Nazwa | nie znaleziono; do 3 grudnia 2026 API podawało 30 [Z] | 30 [Z]; część poradników podaje 64 | 30 [P] | 75 [Z] |
| Adres profilu (@) | 3–30 [P] | 30 [Z] | 2–24 [P] | minimum 5 [P*]; maksimum 50 [Z] |
| Opis profilu / kanału | 1000 [P] | 150 [P] | 80 [P] | bio 101 [Z]; pole „Opis" 100 [P*] |
| Tytuł filmu / posta | 100 [P] | brak pola | tytuł posta ze zdjęciami przez API: 90 [P] | nie znaleziono |
| Opis filmu / posta | 5000 [P] | 2200 [P], do 5 hashtagów [P*] | film przez API: 2200; post ze zdjęciami przez API: 4000 [P] | 63 206 [Z] |
| Linki w profilu | do 14 [P] | do 5 [Z] | nie znaleziono | nie znaleziono |

Źródła:

- YouTube: [adres kanału](https://support.google.com/youtube/answer/11585688?hl=en), [opis kanału](https://developers.google.com/youtube/data/reference/rest/v3/channels), [tytuł i opis filmu](https://support.google.com/youtube/answer/57407?co=GENIE.Platform%3DDesktop&hl=en-EN), [linki](https://support.google.com/youtube/answer/2972003?hl=en), [zmiana w API](https://swapbiswas.com/blog/youtube-character-limit/)
- Instagram: [bio](https://help.instagram.com/728994388226960), [opis posta](https://developers.facebook.com/documentation/instagram-platform/instagram-graph-api/reference/ig-user/media), [nazwa, adres, linki i hashtagi](https://postutils.com/guides/instagram-character-limits), [rozbieżność przy nazwie](https://www.virallized.com/instagram-limits)
- TikTok: [nazwa](https://www.tiktok.com/support/faq_detail?id=7581821550014388748), [adres](https://www.tiktok.com/support/faq_detail?id=7581821550156962315), [bio](https://www.tiktok.com/support/faq_detail?id=7096681482017692162), [opis filmu](https://business-api.tiktok.com/portal/docs/publish-a-public-video-post-to-an-owned-account/v1.3), [post ze zdjęciami](https://developers.tiktok.com/doc/content-posting-api-reference-photo-post)
- Facebook: [zestawienie z podziałem na źródła](https://swapbiswas.com/blog/facebook-character-limit/)

Nazwa strony na Facebooku nie może zawierać hasła reklamowego ani zbędnych znaków ([omówienie zasad](https://profilerun.com/facebook/text-limits/)) [P*]. Wykrzyknik w nazwie marki może zostać uznany za zbędny, więc trzeba to sprawdzić przy zakładaniu strony.

## Czego nie robimy i dlaczego

Filmy na YouTubie oznaczamy jako przeznaczone dla dzieci. YouTube wyłącza wtedy część funkcji ([lista](https://support.google.com/youtube/answer/9527654?hl=en)) [P].

- **Znak wodny kanału.** Widzowie filmów dla dzieci go nie zobaczą.
- **Ekrany końcowe i karty.** Są niedostępne, więc nie rysujemy planszy z miejscem na kolejny film ani na przycisk subskrypcji.
- **Grafiki zachęcające do komentowania, włączenia dzwonka, wsparcia lub zakupów.** Komentarze, dzwonek, wspieranie kanału i sklep są wyłączone.
- **Grafiki do postów na YouTubie.** Gdy cały kanał jest ustawiony jako dla dzieci, nie można tworzyć postów, a widzowie nie widzą tej zakładki ([posty](https://support.google.com/youtube/answer/9409631?hl=en)) [P].
- **Baner wideo.** Nie może nim być film dla dzieci ([wygląd kanału](https://support.google.com/youtube/answer/10456525?hl=en)) [P]. Zwykły baner działa.
- **Baner na TikToku.** Takie miejsce nie istnieje.

**Okładki playlist robimy.** Widz nie zapisze filmu dla dzieci na swojej playliście, ale na liście wyłączonych funkcji nie ma playlist kanału ani ich okładek.

**Instagram i TikTok.** Konto zakłada i prowadzi dorosły; zwykle trzeba mieć co najmniej 13 lat. Konto przedstawiające dziecko poniżej tego wieku musi mieć na Instagramie informację w bio, że prowadzi je rodzic lub opiekun ([zasady](https://help.instagram.com/517920941588885)) [P]. TikTok wymaga, by było jasne, że konto należy do dorosłego, i wskazuje bio, zdjęcie profilowe lub nazwę ([zasady](https://www.tiktok.com/safety/en/policies-and-engagement/youth-safety)) [P]. Konto marki nie przedstawia konkretnego dziecka, ale radzimy dodać w bio krótkie „Konto prowadzą dorośli". Nie znaleźliśmy na tych platformach zasady, która wyłącza okładki lub inne grafiki.

## Niepewne

1. **Tło na Facebooku.** Dwie strony pomocy Mety podają co innego. Jedna: 16:9 na komputerze i 2,4:1 na telefonie. Druga: 820 × 312 na komputerze i 640 × 360 na telefonie. Meta nie podaje pola bezpiecznego ani tego, którą część obrazu obcina w pionie. Nasze pole mieści się w obu wersjach, ale **po wgraniu trzeba sprawdzić stronę na telefonie i komputerze**.
2. **Strony pomocy Facebooka** nie dały się otworzyć. Liczby pochodzą z kilku zgodnych odczytów z okresu od września do grudnia 2026. Strony Instagrama odczytaliśmy z kopii w serwisie Mety (my.workplace.com).
3. **Siatka profilu na Instagramie.** Proporcji 3:4 Instagram nie potwierdza, to zgodne pomiary. Pierwsze poradniki z 2025 roku podawały 4:5.
4. **Okładka rolki na Instagramie.** Pomoc zaleca 420 × 654 (1:1,55), a dokumentacja API 9:16. Wybieramy 1080 × 1920; wspólne pole bezpieczne mieści się w obu kadrach.
5. **Siatka na TikToku.** Pomiar pochodzi ze strony internetowej. Aplikacja może kadrować trochę inaczej.
6. **Miniatury Shorts.** Pomoc YouTube opisuje wgrywanie z komputera na zweryfikowanym koncie. Według artykułów funkcja objęła wszystkich twórców dopiero pod koniec listopada 2026, więc na nowym kanale może jej jeszcze nie być. Kadry 2:3 i 4:5 to pomiary zewnętrzne.
7. **Okładki playlist.** Według dokumentacji kanał musi mieć do nich uprawnienia, ale nie znaleźliśmy warunków. Nie znaleźliśmy też potwierdzenia, że działają na kanale ustawionym w całości jako dla dzieci.
8. **Zasłaniane pola relacji, rolek i postów TikToka.** Liczby Mety dotyczą reklam, a liczby dla TikToka pochodzą z pomiarów zewnętrznych.
9. **Limity nazw** na YouTubie, Instagramie i Facebooku nie są oficjalnie podane. Rozstrzyga formularz przy zakładaniu profilu.
