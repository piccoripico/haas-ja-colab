# Haas Japanese Colab

Google Colab beležnica za prepisovanje japonskega zvoka in videa z modelom **Haas-ja-v1.5** podjetja Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_sl.ipynb)

## Funkcije

- **Brezplačno:** Deluje v brezplačnem GPU okolju Google Colab.
- **Japonski ASR:** Uporablja [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parametrov) z izboljšano odpornostjo na hrup in ločili.
- **Slogi izhoda:** Preklapljajte med `intended` (privzeto) in `verbatim`.
- **Način fokusa:** Dodajte 0.5–60 s referenčni posnetek enega govorca, da se ob prekrivanju glasov osredotoči nanj.
- **Slovar po meri:** Okrepite imena in strokovne izraze z izbirnimi branji.
- **Izbirni hitri pogon:** `USE_FAST_ENGINE` je privzeto `False`; omogočite za dolge ali paketne zagone (~2 minuti prvo prevajanje na Colab T4).
- **Časovni žigi in podnapisi:** `subtitle` ustvari SRT s približnimi mejami odsekov; `none` izklopi časovanje.
- **Obdelava dolgih datotek:** Podpira tudi dolge zvočne in video datoteke.
- **Podpora za Google Drive:** Neposredno nalaganje ali branje iz Google Drive; izhodni ZIP se lahko shrani v Drive.
- **Več izhodov:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest in ZIP.

## Uporaba

1. Izberite `INPUT_MODE` v razdelku **1. Settings** in po potrebi prilagodite druge nastavitve.
2. Izberite **Runtime → Run all**.
3. Z `INPUT_MODE = "upload"` izberite datoteke v razdelku **2. File selection / Google Drive mount**.
4. Izhodni ZIP se samodejno prenese po zaključku obdelave.

## Slog izhoda, način fokusa in slovar po meri

- `OUTPUT_STYLE`: `intended` (privzeto) ustvari čisto besedilo brez mašil; `verbatim` prepisuje dobesedno.
- `USE_FAST_ENGINE`: pri `True` omogoči `haas_asr.fast.accelerate(model)` (privzeto `False`).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: pustite prazno za nalaganje 0.5–60 s v razdelku 2 ali navedite pot v MyDrive (ali absolutno).
- `CUSTOM_VOCABULARY`: vnesite `Term=reading1,reading2; Term2=reading` (branja običajno v kani; `=reading` ni obvezen).

## Načini časovnih žigov

- `none`: brez časovnih podatkov.
- `subtitle`: SRT s približnimi začetnimi/končnimi časi odsekov (ne poravnava na ravni besed).

## Dekoder

Haas-ja-v1.5 uporablja samo TDT; CTC ni na voljo.

## Dolge datoteke

`CHUNK_SECONDS` določa trajanje notranjih odsekov za dolge datoteke. V večini primerov je priporočena privzeta vrednost.

## Lokaliziran vmesnik

Sam model ASR je namenjen **izključno japonščini**. Lokalizacija README in vmesnika Colab zajema vseh **183 aktivnih jezikov ISO 639 Set 1** (brez zastarelega `sh`).

Angleščina (`en`) je kanonični vir prevoda. Japonščina (`ja`) je pregledan prevod in se kopira kot glavni `README.md`. Preostalih 181 jezikov je prevedenih iz angleščine.

## Opombe

- Beležnica se ustavi, če GPU ni na voljo.
- Prvi zagon prenese NeMo in model (~1.29 GB).
- Dolg zvok se obdeluje v notranjih odsekih, kar lahko vpliva na prepoznavanje na mejah.

## Kanonični vir in generiranje

Kanonični viri za prevajanje:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` je sinhronizirana kanonična kopija. Japonščina se vzdržuje v `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Vzdrževanje prevodov je ločeno od običajnega CI.

## Licenca

Ta repozitorij je pod licenco MIT. Model Third Intelligence se tukaj ne razširja ponovno in zanj velja **Apache-2.0**. Odvisnosti tretjih oseb ohranijo lastne licence.
