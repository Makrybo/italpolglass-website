# ITALPOL GLASS • demo PL

Statyczna witryna. Do przeglądania wystarczy katalog `docs`. Uruchom z katalogu repozytorium polecenie `python3 -m http.server 8765 -d docs` i otwórz http://localhost:8765/. Okienko kontaktowe producenta przesyła zgłoszenie przez HTTPS do skryptu PHP na JChost. Pozostałe odnośniki e-mail otwierają program pocztowy. Strona statyczna nie zapisuje danych.

## Aktualizacja

1. W `data/pl/products.json` skopiuj obiekt produktu. Zmień nazwę, identyfikator marki, listę technologii (główna jako pierwsza), opis, słownik parametrów oraz adresy źródła, zdjęcia, katalogu i filmu. Puste adresy opcjonalne zapisz jako pusty tekst. Pole group opisuje główną funkcję w porównaniu SKILLGLASS. Zachowaj unikalność adresów generowanych z marki i nazwy. Przy zmianie nazwy usuń nieaktualny plik HTML.
2. Nową markę dopisz w brands i descriptions w build.py, uzupełnij prezentację na stronie głównej. Przy zmianie kolejności produktów sprawdź wyróżnione karty. Slajdy w slides odwołują się do nazw plików produktów bez rozszerzenia. Używaj wyłącznie zaufanych treści redakcyjnych bez kodu HTML.
3. Uruchom `python3 build.py` (Python 3.10+, bez zależności). Zapisz w Git dane i wygenerowane HTML. Style i zachowanie edytuj w docs/style.css i docs/app.js.
4. Dla kolejnych wersji utwórz data/it i data/en, wydziel tłumaczenia tekstów szablonu, generuj do docs/it i docs/en z odpowiednim lang i ścieżkami zasobów. Dodaj hreflang po uruchomieniu wersji językowych.

## Testy i publikacja

Przy działającym serwerze lokalnym zainstaluj Playwright przez `python3 -m pip install playwright`. Uruchom `python3 test_site.py` na Linuxie z Chromium w /usr/bin/chromium. Test symuluje brak zewnętrznych zasobów, sprawdza linki wewnętrzne, noindex, układ i interakcje. Osobno sprawdź media online oraz fizyczne telefony.

Po akceptacji i scaleniu wybierz GitHub Settings → Pages → Deploy from a branch → main → /docs. Nie ustawiaj domeny własnej. Na innym hostingu skopiuj zawartość docs. Demo ma noindex na każdej stronie. To nie jest kontrola dostępu. Dopiero po zgodzie na indeksację usuń blokadę i oznaczenia demo w generatorze, dodaj adresy kanoniczne i mapę strony dla zatwierdzonego adresu, przebuduj i zaktualizuj testy.

## SEO i indeksacja

- Tytuły i opisy najważniejszych podstron są w słowniku `seo_pages` w `build.py`. Karty modeli korzystają z nazw i opisów w `data/pl/products.json`. Każdej podstronie przypisz własny temat, np. krawędziarki i fazowarki dla BOVONE Szkło, laminowanie dla RCN, pionowe CNC dla SKILLGLASS i naprawy dla strony MAKRYBO.
- Demo ma metadane Open Graph dla podglądów udostępnianych linków i dane `Organization` na stronie głównej. Adresy demo służą podglądom. Mapa witryny i adresy kanoniczne zostaną przygotowane dla docelowego publicznego adresu.
- Po zatwierdzeniu adresu i zgody na indeksowanie ustaw docelowe adresy w Open Graph, danych strukturalnych i linkach kanonicznych. Kieruj wszystkie linki do strony głównej na jeden wybrany adres. Jeśli hosting na to pozwala, przekieruj drugi wariant jej adresu.
- W wersji docelowej usuń `noindex` oraz etykietę demonstracyjną. Opublikuj `sitemap.xml` z kanonicznymi adresami stron, które zwracają HTTP 200 i mają być indeksowane. Zachowaj `noindex` w demo. Po weryfikacji docelowej usługi w Google Search Console zgłoś mapę, sprawdź adres strony głównej i przejrzyj raport indeksowania.

## Źródła i prawa

- [BOVONE](https://bovone.com/molatrici-rettilinee-per-finiture-vetro) i [fazowarki](https://bovone.com/bisellatrici-rettilinee-vetro) oraz aktualne karty producenta mają pierwszeństwo przed archiwum.
- [RCN](https://www.rcnsolutions.it/), [SKILLGLASS](https://www.skillglassmachinery.com/) oraz [MAKRYBO](https://www.makrybo.pl/maszyny-skillglass) dostarczają opisów, porównania funkcji i odsyłaczy do mediów. Tabela prezentuje główną operację. Materiały serii mogą przedstawiać inną konfigurację.
- Dane kontaktowe, reprezentacja i lista uzupełniająca pochodzą z briefu oraz [archiwum](https://italpolglass.pl/home/). Pełne adresy są w JSON oraz w docs/zrodla.html.
- Grafika glass.svg jest własna. Zdjęcia są osadzone zdalnie, pliki PDF i filmy są linkowane. Zewnętrzne serwery mogą otrzymać adres IP odwiedzającego. BOVONE okresowo wymaga CAPTCHA, a MAKRYBO zwracało HTTP 503. Przed publikacją potwierdź prawa do prezentacji zdjęć i zgodę na hosting lokalny, zastąp niestabilne adresy zatwierdzonymi plikami, sprawdź politykę prywatności i dostępność odnośników. Repozytorium nie udziela licencji do materiałów producentów.

Test logiki okienka kontaktowego bez wysyłania prawdziwych wiadomości: `node test_contact.js` (Node.js 18+).
