# Haas Japanese Colab

Notatnik Google Colab do transkrypcji japońskiego audio i wideo za pomocą modelu **Haas-ja-v1.5** firmy Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_pl.ipynb)

## Funkcje

- **Bezpłatny:** Działa na darmowym GPU Google Colab.
- **Japoński ASR:** Wykorzystuje [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parametrów) o zwiększonej odporności na szum i ulepszonej interpunkcji.
- **Style wyjścia:** Przełączaj między `intended` (domyślny) a `verbatim`.
- **Tryb skupienia:** Podaj klip referencyjny (0.5–60 s) jednego mówcy, aby skupić się na nim przy nakładających się głosach.
- **Własny słownik:** Wzmocnij nazwy własne i terminy techniczne za pomocą opcjonalnych odczytów.
- **Opcjonalny szybki silnik:** `USE_FAST_ENGINE` ma domyślnie wartość `False`; włącz dla długich lub wsadowych zadań (~2 minuty pierwszej kompilacji na Colab T4).
- **Znaczniki czasu i napisy:** `subtitle` generuje SRT z przybliżonymi granicami fragmentów; `none` wyłącza czas.
- **Przetwarzanie długich plików:** Obsługuje również długie pliki audio i wideo.
- **Obsługa Google Drive:** Przesyłaj bezpośrednio lub odczytuj z Dysku Google; wynikowy ZIP można zapisać na Dysku.
- **Wiele formatów wyjściowych:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest i ZIP.

## Jak używać

1. Wybierz `INPUT_MODE` w sekcji **1. Settings** i dostosuj inne ustawienia w razie potrzeby.
2. Wybierz **Runtime → Run all**.
3. Przy `INPUT_MODE = "upload"` wybierz pliki w sekcji **2. File selection / Google Drive mount**.
4. Wynikowy plik ZIP zostanie pobrany automatycznie po zakończeniu.

## Styl wyjścia, tryb skupienia i własny słownik

- `OUTPUT_STYLE`: `intended` (domyślny) daje czysty tekst bez wtrąceń; `verbatim` transkrybuje dosłownie.
- `USE_FAST_ENGINE`: włącza `haas_asr.fast.accelerate(model)` przy wartości `True` (`False` domyślnie).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: pozostaw puste, aby przesłać klip 0.5–60 s w sekcji 2, lub podaj ścieżkę w MyDrive (albo bezwzględną).
- `CUSTOM_VOCABULARY`: wprowadź `Term=reading1,reading2; Term2=reading` (odczyty zwykle w kanie; `=reading` jest opcjonalne).

## Tryby znaczników czasu

- `none`: brak informacji o czasie.
- `subtitle`: SRT z przybliżonymi czasami początku/końca fragmentów audio (nie wyrównanie na poziomie słów).

## Dekoder

Haas-ja-v1.5 używa wyłącznie TDT; CTC jest niedostępne.

## Długie pliki

`CHUNK_SECONDS` określa długość wewnętrznych fragmentów dla długich plików. W większości przypadków zalecana jest wartość domyślna.

## Zlokalizowany interfejs

Sam model ASR jest przeznaczony **wyłącznie dla języka japońskiego**. Lokalizacja README i interfejsu Colab obejmuje wszystkie **183 aktywne języki ISO 639 Set 1** (z wyłączeniem przestarzałego `sh`).

Angielski (`en`) jest kanonicznym źródłem tłumaczeń. Japoński (`ja`) jest tłumaczeniem zweryfikowanym i kopiowanym jako główny `README.md`. Pozostałe 181 języków przetłumaczono z angielskiego.

## Uwagi

- Notatnik zatrzyma się, jeśli GPU jest niedostępne.
- Pierwsze uruchomienie pobiera NeMo oraz model (~1.29 GB).
- Długie nagrania są przetwarzane w wewnętrznych fragmentach, co może wpływać na rozpoznawanie na granicach.

## Źródło kanoniczne i generowanie

Kanoniczne źródła przeznaczone do tłumaczenia:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` to zsynchronizowana kopia kanoniczna. Język japoński utrzymywany jest w `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Utrzymanie tłumaczeń jest oddzielone od zwykłego CI.

## Licencja

To repozytorium jest objęte licencją MIT. Model Third Intelligence nie jest tu redystrybuowany i podlega licencji **Apache-2.0**. Zależności zewnętrzne zachowują własne licencje.
