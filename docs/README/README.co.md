# Haas Japanese Colab

Quadernu Google Colab per trascrive audio è video in giappunese cù **Haas-ja-v1.5** di Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_co.ipynb)

## Funziunalità

- **Gratuitu:** Funziona nant'à a GPU gratuita di Google Colab.
- **ASR giappunese:** Adopra [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parametri) cù resistenza à u rimore è puntuazione migliurate.
- **Stili d'esciuta:** Sceglite trà `intended` (predefinitu) è `verbatim`.
- **Modu focus:** Furnite un estrattu di 0.5–60 s d'un locutore per cuncintrà a trascrizzione nant'à ellu.
- **Vucabulariu persunalizatu:** Rinfurzate nomi è termini tecnichi cù letture opziunali.
- **Mutore rapidu opziunale:** `USE_FAST_ENGINE` hè `False` per difettu; attivate per lotti o schedarii longhi (~2 minuti per a prima cumpilazione nant'à Colab T4).
- **Marche di tempu è sottutituli:** `subtitle` genera SRT cù limiti apprussimativi di frammenti; `none` disattiva u tempu.
- **Schedarii longhi:** Tratta ancu schedarii audio è video longhi.
- **Supportu Google Drive:** Caricate direttamente o leghjite da Google Drive; u ZIP pò esse salvatu in Drive.
- **Parechje esciute:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest è ZIP.

## Usu

1. Sceglite `INPUT_MODE` in **1. Settings** è mudificate l'altre opzioni se necessariu.
2. Selezziunate **Runtime → Run all**.
3. Cù `INPUT_MODE = "upload"`, sceglite i schedarii in **2. File selection / Google Drive mount**.
4. U ZIP hè scaricatu automaticamente à a fine.

## Stile d'esciuta, modu focus è vucabulariu persunalizatu

- `OUTPUT_STYLE`: `intended` (predefinitu) pruduce un testu pulitu; `verbatim` trascrive tuttu cum'è dettu.
- `USE_FAST_ENGINE`: attiva `haas_asr.fast.accelerate(model)` quandu hè `True` (`False` per difettu).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: lasciate viotu per caricà 0.5–60 s in a sezione 2 o indicate un percorsu sottu MyDrive (o assulutu).
- `CUSTOM_VOCABULARY`: scrivite `Term=reading1,reading2; Term2=reading` (`=reading` facultativu).

## Modi di marca di tempu

- `none`: nisuna infurmazione di tempu.
- `subtitle`: SRT cù tempi apprussimativi di principiu/fine di frammentu.

## Decodificatore

Haas-ja-v1.5 adopra solu TDT; CTC ùn hè micca dispunibule.

## Schedarii longhi

`CHUNK_SECONDS` cuntrolla a durata di i frammenti interni. U valore predefinitu hè cunsigliatu in a maiò parte di i casi.

## Interfaccia lucalizata

U mudellu ASR hè **solu per u giappunese**. A lucalizazione di u README è di l'interfaccia Colab copre tutte e **183 lingue attive di ISO 639 Set 1** (senza `sh`).

L'inglese (`en`) hè a fonte canonica. U giappunese (`ja`) hè una traduzzione rivista è copiata cum'è `README.md`. L'altre 181 lingue sò tradutte da l'inglese.

## Note

- U quadernu si ferma s'è nisuna GPU hè dispunibule.
- A prima esecuzione scarica NeMo è u mudellu (~1.29 GB).
- L'audio longu hè trattatu per frammenti interni.

## Fonte canonica è generazione

Fonti canoniche traducibili:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` hè a copia canonica sincronizata. U giappunese hè gestitu in `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

A gestione di e traduzzioni hè separata da a CI ordinaria.

## Licenza

Stu repositoriu hè sottu licenza MIT. U mudellu Third Intelligence ùn hè micca ridistribuitu quì è hè sottu **Apache-2.0**. E dipendenze di terzi cunservanu e so licenze.
