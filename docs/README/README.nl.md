# Haas Japanese Colab

Google Colab-notebook voor het transcriberen van Japanse audio en video met **Haas-ja-v1.5** van Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_nl.ipynb)

## Functies

- **Gratis:** Draait op de gratis GPU-runtime van Google Colab.
- **Japanse ASR:** Gebruikt [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters) met verbeterde ruisbestendigheid en interpunctie.
- **Uitvoerstijlen:** Schakel tussen `intended` (standaard) en `verbatim`.
- **Focusmodus:** Geef een referentieclip van 0.5–60 s van één spreker op om op die persoon te focussen wanneer stemmen overlappen.
- **Aangepaste woordenlijst:** Versterk namen en vaktermen met optionele leeswijzen.
- **Optionele snelle engine:** `USE_FAST_ENGINE` is standaard `False`; schakel in voor lange of batchruns (~2 minuten eerste compilatie op Colab T4).
- **Tijdstempels en ondertitels:** `subtitle` genereert SRT met geschatte segmentgrenzen; `none` schakelt tijdstempels uit.
- **Verwerking van lange bestanden:** Ondersteunt ook lange audio- en videobestanden.
- **Google Drive-ondersteuning:** Upload rechtstreeks of lees uit Google Drive; het uitvoer-ZIP kan op Drive worden opgeslagen.
- **Meerdere uitvoerformaten:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest en ZIP.

## Gebruik

1. Kies `INPUT_MODE` in **1. Settings** en pas indien nodig andere instellingen aan.
2. Selecteer **Runtime → Run all**.
3. Met `INPUT_MODE = "upload"`, kies bestanden in **2. File selection / Google Drive mount**.
4. Het uitvoer-ZIP wordt na verwerking automatisch gedownload.

## Uitvoerstijl, focusmodus en aangepaste woordenlijst

- `OUTPUT_STYLE`: `intended` (standaard) levert schone tekst zonder stopwoorden; `verbatim` transcribeert letterlijk.
- `USE_FAST_ENGINE`: schakelt `haas_asr.fast.accelerate(model)` in bij `True` (`False` standaard).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: laat leeg om in sectie 2 een clip van 0.5–60 s te uploaden, of geef een pad onder MyDrive (of absoluut pad) op.
- `CUSTOM_VOCABULARY`: voer `Term=reading1,reading2; Term2=reading` in (leeswijzen meestal in kana; `=reading` is optioneel).

## Tijdstempelmodi

- `none`: geen tijdinformatie.
- `subtitle`: SRT met geschatte begin-/eindtijden van segmenten (geen uitlijning op woordniveau).

## Decoder

Haas-ja-v1.5 gebruikt uitsluitend TDT; CTC is niet beschikbaar.

## Lange bestanden

`CHUNK_SECONDS` bepaalt de duur van interne segmenten voor lange bestanden. In de meeste gevallen wordt de standaardwaarde aanbevolen.

## Gelokaliseerde gebruikersinterface

Het ASR-model zelf is **alleen voor Japans**. De lokalisatie van README en Colab-UI bestrijkt alle **183 actieve talen van ISO 639 Set 1** (exclusief het verouderde `sh`).

Engels (`en`) is de canonieke vertaalbron. Japans (`ja`) is een nagekeken vertaling en wordt gekopieerd als `README.md`. De overige 181 talen zijn vanuit het Engels vertaald.

## Opmerkingen

- Het notebook stopt als er geen GPU beschikbaar is.
- De eerste uitvoering downloadt NeMo en het model (~1.29 GB).
- Lange audio wordt in interne segmenten verwerkt, wat de herkenning bij grenzen kan beïnvloeden.

## Canonieke bron en generatie

Canonieke vertaalbare bronnen:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` is de gesynchroniseerde canonieke kopie. Japans wordt bijgehouden in `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Vertaalonderhoud is gescheiden van reguliere CI.

## Licentie

Deze repository valt onder de MIT-licentie. Het Third Intelligence-model wordt hier niet herdistribueerd en valt onder **Apache-2.0**. Afhankelijkheden van derden behouden hun eigen licenties.
