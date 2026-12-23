# Haas Japanese Colab

Zápisník Google Colab na prepis japonského audia a videa pomocou modelu **Haas-ja-v1.5** od Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_sk.ipynb)

## Funkcie

- **Zadarmo:** Beží v bezplatnom GPU prostredí Google Colab.
- **Japonský ASR:** Používa [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parametrov) so zvýšenou odolnosťou proti šumu a lepšou interpunkciou.
- **Štýly výstupu:** Prepínajte medzi `intended` (predvolené) a `verbatim`.
- **Režim zaostrenia:** Poskytnite referenčný klip (0.5–60 s) jedného rečníka na zaostrenie pri prekrývaní hlasov.
- **Vlastný slovník:** Posilnite mená a odborné výrazy pomocou voliteľných čítaní.
- **Voliteľný rýchly engine:** `USE_FAST_ENGINE` je predvolene `False`; zapnite pre dlhé alebo dávkové spracovanie (~2 minúty prvá kompilácia na Colab T4).
- **Časové značky a titulky:** `subtitle` generuje SRT s približnými hranicami úsekov; `none` vypína časovanie.
- **Spracovanie dlhých súborov:** Podporuje aj dlhé audio a video súbory.
- **Podpora Google Drive:** Priame nahranie alebo čítanie z Google Drive; výstupný ZIP možno uložiť na Drive.
- **Viacero výstupov:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest a ZIP.

## Použitie

1. Vyberte `INPUT_MODE` v sekcii **1. Settings** a podľa potreby upravte ďalšie nastavenia.
2. Vyberte **Runtime → Run all**.
3. Pri `INPUT_MODE = "upload"` vyberte súbory v sekcii **2. File selection / Google Drive mount**.
4. Výstupný ZIP sa po dokončení automaticky stiahne.

## Štýl výstupu, režim zaostrenia a vlastný slovník

- `OUTPUT_STYLE`: `intended` (predvolené) poskytuje čistý text bez výplňových slov; `verbatim` prepisuje doslovne.
- `USE_FAST_ENGINE`: pri `True` zapína `haas_asr.fast.accelerate(model)` (predvolene `False`).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: nechajte prázdne pre nahranie klipu 0.5–60 s v sekcii 2 alebo zadajte cestu v MyDrive (alebo absolútnu).
- `CUSTOM_VOCABULARY`: zadajte `Term=reading1,reading2; Term2=reading` (čítania zvyčajne v kane; `=reading` je voliteľné).

## Režimy časových značiek

- `none`: bez časových informácií.
- `subtitle`: SRT s približnými časmi začiatku/konca úsekov (nie zarovnanie na úrovni slov).

## Dekodér

Haas-ja-v1.5 používa iba TDT; CTC nie je k dispozícii.

## Dlhé súbory

`CHUNK_SECONDS` riadi dĺžku interných úsekov pre dlhé súbory. Vo väčšine prípadov sa odporúča predvolená hodnota.

## Lokalizované rozhranie

Samotný model ASR je určený **iba pre japončinu**. Lokalizácia README a rozhrania Colab pokrýva všetkých **183 aktívnych jazykov ISO 639 Set 1** (bez zastaraného `sh`).

Angličtina (`en`) je kanonickým zdrojom prekladu. Japončina (`ja`) je skontrolovaný preklad a kopíruje sa ako hlavný `README.md`. Ostatných 181 jazykov je preložených z angličtiny.

## Poznámky

- Zápisník sa zastaví, ak nie je dostupné GPU.
- Prvé spustenie stiahne NeMo a model (~1.29 GB).
- Dlhé audio sa spracováva v interných úsekoch, čo môže ovplyvniť rozpoznávanie na hraniciach.

## Kanonický zdroj a generovanie

Kanonické zdroje na preklad:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` je synchronizovaná kanonická kópia. Japončina sa udržiava v `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Údržba prekladov je oddelená od bežného CI.

## Licencia

Tento repozitár je pod licenciou MIT. Model Third Intelligence sa tu ďalej nedistribuuje a vzťahuje sa naň **Apache-2.0**. Závislosti tretích strán si zachovávajú vlastné licencie.
