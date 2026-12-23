# Haas Japanese Colab

Cadern Google Colab por transcrir audio e video in japanesi con **Haas-ja-v1.5** de Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_ie.ipynb)

## Caracteristicas

- **Gratuit:** Functiona sur li gratuit GPU de Google Colab.
- **ASR japanesi:** Usa [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parametres) con ameliorat resistentie al bruida e punctuation.
- **Stiles de exeada:** Alterna inter `intended` (predefinit) e `verbatim`.
- **Mode de focu:** Furni un extracte de referentie (0.5–60 s) de un parlator por concentrar se sur ille quande voces se superposi.
- **Vocabularium personalisat:** Fortifica nómines e termines technic con lecturas optional.
- **Motor rapid optional:** `USE_FAST_ENGINE` es `False` per defecte; activa por long o lotes tractamentes (~2 minutes por prim compilation sur Colab T4).
- **Marcas de témpor e subtitules:** `subtitle` genera SRT con approximativ limites de segmentes; `none` desactiva témpor.
- **Tractament de long files:** Supporta anc long files de audio e video.
- **Supporte Google Drive:** Incarga directmen o lee ex Google Drive; li ZIP de exeada posse esser conservat in Drive.
- **Pluri exeadas:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest e ZIP.

## Usu

1. Selecte `INPUT_MODE` in **1. Settings** e ajusta altri parametres si necesse.
2. Selecte **Runtime → Run all**.
3. Con `INPUT_MODE = "upload"`, selecte files in **2. File selection / Google Drive mount**.
4. Li ZIP de exeada es descargat automaticmen pos li tractament.

## Stil de exeada, mode de focu e vocabularium personalisat

- `OUTPUT_STYLE`: `intended` (predefinit) producte pur textu sin paroles de remplissage; `verbatim` transcri litteralmen.
- `USE_FAST_ENGINE`: activa `haas_asr.fast.accelerate(model)` quande `True` (`False` per defecte).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: lassa vacui por incargar 0.5–60 s in section 2 o indica un via sub MyDrive (o absolut).
- `CUSTOM_VOCABULARY`: entra `Term=reading1,reading2; Term2=reading` (lecturas usualmen in kana; `=reading` es optional).

## Modes de marca de témpor

- `none`: null information de témpor.
- `subtitle`: SRT con approximativ témpores de comensa/fin de segmentes (ne alineament per parol).

## Decodificator

Haas-ja-v1.5 usa solmen TDT; CTC ne es disponibil.

## Long archives

`CHUNK_SECONDS` controla li duration del intern segmentes por long files. Li valore predefinit es recomendat in li max grand parte de casus.

## Interfacie localisat

Li modelle ASR self es **solmen por japanesi**. Li localisation de README e Colab UI covri omni **183 activ lingues de ISO 639 Set 1** (exclusent `sh` obsolet).

Anglesi (`en`) es li canonic fonte de traduction. Japanesi (`ja`) es un revidet traduction e copiat quam `README.md`. Li altri 181 lingues es traductet ex anglesi.

## Notas

- Li cadern stoppa si null GPU es disponibil.
- Li prim execution descarga NeMo e li modelle (~1.29 GB).
- Long audio es tractat in intern segmentes, quo posse influentiar li recognition al limites.

## Fonte canonic e generation

Canonic traductibil fontes:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` es li sincronisat canonic copie. Japanesi es mantenet in `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Li mantenentie de traductiones es separat de ordinari CI.

## Licentie

Ti-ci repositoria es sub licentie MIT. Li modelle de Third Intelligence ne es redistribuet ci e es sub **Apache-2.0**. Dependenties de triesmes retene lor propri licenties.
