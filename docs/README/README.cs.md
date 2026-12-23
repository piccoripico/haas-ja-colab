# Haas Japanese Colab

Zápisník Google Colab pro přepis japonského audia a videa pomocí modelu **Haas-ja-v1.5** od Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_cs.ipynb)

## Funkce

- **Zdarma:** Běží v bezplatném GPU prostředí Google Colab.
- **Japonský ASR:** Používá [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parametrů) se zlepšenou odolností proti šumu a interpunkcí.
- **Styly výstupu:** Přepínání mezi `intended` (výchozí) a `verbatim`.
- **Režim zaměření:** Volitelně přidejte 0.5–60 s referenční klip jednoho mluvčího pro zaměření při překrývání hlasů.
- **Vlastní slovník:** Zvýrazněte jména a technické termíny pomocí volitelných čtení.
- **Volitelný rychlý engine:** `USE_FAST_ENGINE` je ve výchozím nastavení `False`; zapněte pro dlouhé či dávkové úlohy (~2 minuty první kompilace na Colab T4).
- **Časové značky a titulky:** `subtitle` generuje SRT s přibližnými hranicemi úseků; `none` vypíná časování.
- **Zpracování dlouhých souborů:** Podporuje dlouhé audio i video soubory.
- **Podpora Google Drive:** Nahrávejte soubory přímo nebo čtěte z Google Drive; výstupní ZIP lze uložit na Drive.
- **Více výstupů:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest a ZIP.

## Použití

1. Vyberte `INPUT_MODE` v **1. Settings** a podle potřeby upravte další nastavení.
2. Zvolte **Runtime → Run all**.
3. Při `INPUT_MODE = "upload"` vyberte soubory v **2. File selection / Google Drive mount**.
4. Výstupní ZIP se po dokončení automaticky stáhne.

## Styl výstupu, režim zaměření a vlastní slovník

- `OUTPUT_STYLE`: `intended` (výchozí) vytváří čistý text bez vycpávkových slov; `verbatim` přepisuje vše doslovně.
- `USE_FAST_ENGINE`: při `True` aktivuje `haas_asr.fast.accelerate(model)` (výchozí `False`).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: ponechte prázdné pro nahrání klipu (0.5–60 s) v sekci 2 nebo zadejte cestu v MyDrive (případně absolutní cestu).
- `CUSTOM_VOCABULARY`: zadejte `Term=reading1,reading2; Term2=reading` (čtení obvykle v kaně; `=reading` lze vynechat).

## Režimy časových značek

- `none`: bez časových údajů.
- `subtitle`: SRT s přibližnými časy začátku a konce úseků (nejde o zarovnání po slovech).

## Dekodér

Haas-ja-v1.5 používá pouze TDT; CTC není k dispozici.

## Dlouhé soubory

`CHUNK_SECONDS` určuje délku interních úseků pro dlouhé soubory. Ve většině případů se doporučuje výchozí hodnota.

## Lokalizované rozhraní

Samotný model ASR je **pouze pro japonštinu**. Lokalizace README a rozhraní Colab pokrývá všech **183 aktivních jazyků ISO 639 Set 1** (bez zastaralého `sh`).

Angličtina (`en`) je kanonický zdroj překladu. Japonština (`ja`) je revidovaný překlad kopírovaný do kořenového `README.md`. Ostatních 181 jazyků je přeloženo z angličtiny.

## Poznámky

- Zápisník se zastaví, pokud není k dispozici GPU.
- Při prvním spuštění se stahuje NeMo a model (~1.29 GB).
- Dlouhé audio se zpracovává po úsecích, což může ovlivnit rozpoznávání na hranicích.

## Kanonický zdroj a generování

Kanonické zdroje k překladu:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` je synchronizovaný kanonický snímek. Japonština je udržována v `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Údržba překladů je oddělena od běžného CI.

## Licence

Tento repozitář je licencován pod licencí MIT. Model Third Intelligence zde není redistribuován a řídí se licencí **Apache-2.0**. Závislosti třetích stran si ponechávají své vlastní licence.
