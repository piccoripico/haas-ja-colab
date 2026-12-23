# Haas Japanese Colab

Quaderno Google Colab pro transcriber audio e video in japonese con **Haas-ja-v1.5** de Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_ia.ipynb)

## Functionalitates

- **Gratuite:** Functiona in le GPU gratuite de Google Colab.
- **ASR japonese:** Utilisa [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parametros) con meliorate resistentia al ruito e punctuation.
- **Stilos de exito:** Alterna inter `intended` (predefinite) e `verbatim`.
- **Modo focus:** Forni un extracto de referentia de 0.5–60 s de un parlator pro concentrar le transcription quando voces se superpone.
- **Vocabulario personalisate:** Reinfortia nomines e terminos technic con lecturas optional.
- **Motor rapide optional:** `USE_FAST_ENGINE` es `False` per definition; activa pro executiones longe o lotes (~2 minutas pro le prime compilation sur Colab T4).
- **Marcas de tempore e subtitulos:** `subtitle` genera SRT con limites approximative de segmentos; `none` disactiva le tempore.
- **Processamento de files longe:** Supporta tamben files longe de audio e video.
- **Supporto Google Drive:** Incarga directemente o lege ex Google Drive; le ZIP de exito pote esser salvate in Drive.
- **Plure exitos:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest e ZIP.

## Uso

1. Selige `INPUT_MODE` in **1. Settings** e ajusta altere parametros si necessari.
2. Selige **Runtime → Run all**.
3. Con `INPUT_MODE = "upload"`, selige files in **2. File selection / Google Drive mount**.
4. Le ZIP de exito es discargate automaticamente al fin.

## Stilo de exito, modo focus e vocabulario personalisate

- `OUTPUT_STYLE`: `intended` (predefinite) produce texto nette sin parolas de remplissage; `verbatim` transcribe litteralmente.
- `USE_FAST_ENGINE`: activa `haas_asr.fast.accelerate(model)` quando `True` (`False` per definition).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: lassa vacue pro incargar 0.5–60 s in section 2 o indica un cammino in MyDrive (o absolute).
- `CUSTOM_VOCABULARY`: entra `Term=reading1,reading2; Term2=reading` (lecturas usualmente in kana; `=reading` es optional).

## Modos de marca de tempore

- `none`: nulle information de tempore.
- `subtitle`: SRT con tempores approximative de initio/fin de segmento (non alineamento a nivello de parola).

## Decodificator

Haas-ja-v1.5 utilisa solmente TDT; CTC non es disponibile.

## Files longe

`CHUNK_SECONDS` controla le duration del segmentos interne pro files longe. Le valor predefinite es recommendate in le majoritate del casos.

## Interfacie localisate

Le modello ASR ipse es **solmente pro le japonese**. Le localisation de README e Colab UI coperi tote le **183 linguas active de ISO 639 Set 1** (excludente `sh` obsolete).

Anglese (`en`) es le fonte canonic de traduction. Japonese (`ja`) es un traduction revidite e copiate como `README.md`. Le altere 181 linguas es traducite ab anglese.

## Notas

- Le quaderno se arresta si nulle GPU es disponibile.
- Le prime execution discarga NeMo e le modello (~1.29 GB).
- Audio longe es processate in segmentos interne, lo que pote affectar le recognoscentia al limites.

## Fonte canonic e generation

Fontes canonic traducibile:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` es le instantanea canonic synchronisate. Japonese es mantenite in `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Le mantenentia de traductiones es separate del CI ordinari.

## Licentia

Iste repositorio es sub licentia MIT. Le modello de Third Intelligence non es redistribuite hic e es regite per **Apache-2.0**. Le dependentias de tertios conserva lor proprie licentias.
