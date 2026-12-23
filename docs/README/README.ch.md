# Haas Japanese Colab

Google Colab notebook para u tuge' audio yan video gi fino' Hapon yan Third Intelligence **Haas-ja-v1.5**.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_ch.ipynb)

## I Manmaolek na Rason

- **Dibåtde:** Maolek gi dibåtde na GPU runtime gi Google Colab.
- **ASR fino' Hapon:** Ha usa [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parametro).
- **Estilo gi salida:** Tulaika gi entre `intended` (primero) yan `verbatim`.
- **Focus mode:** Na'halom 0.5–60 s na audio ginen un kumekuentos para u pokus gi bos-ña.
- **Kastom na bokabulario:** Na'metgot na'an yan teknikal na palabra siha.
- **Chaddek na engine (opsionåt):** `USE_FAST_ENGINE` `False` gi primero; gi Colab T4 i fine'nina na kompilasion ha chule' ~2 minuto.
- **Oras yan subtitle:** `subtitle` ha fa'tinas SRT; `none` ha na'suha i oras.
- **Anakko' na file:** Siña ha prosesa anakko' na audio yan video.
- **Suportan Google Drive:** Na'kåtga direkto pat taitai ginen Google Drive; i ZIP siña ma såtba gi Drive.
- **Meggai na salida:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest yan ZIP.

## Taimanu u ma'usa

1. Ayek `INPUT_MODE` gi **1. Settings**.
2. Ayek **Runtime → Run all**.
3. Yan `INPUT_MODE = "upload"`, ayek i file siha gi **2. File selection / Google Drive mount**.
4. I ZIP u deskåtga otomatikamente dispues di munhayan.

## Estilo gi salida, focus mode, yan kastom na bokabulario

- `OUTPUT_STYLE`: `intended` (primero) gasgas na tinige'; `verbatim` taimanu masangan.
- `USE_FAST_ENGINE`: aktiba `haas_asr.fast.accelerate(model)` yanggen `True` (`False` gi primero).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: polo blångko para u na'kåtga 0.5–60 s gi seksion 2, pat tuge' chalan gi MyDrive.
- `CUSTOM_VOCABULARY`: tuge' `Term=reading1,reading2; Term2=reading` (`=reading` opsionat).

## Modon oras

- `none`: tåya' impormasion oras.
- `subtitle`: SRT yan aprosimao na oran pedaso.

## Decoder

Haas-ja-v1.5 ha usa TDT ha'; tåya' CTC.

## Anakko' na file siha

`CHUNK_SECONDS` ha kontrola i oran kada pedaso. I primero na bålot marekomenda gi meggai na biahi.

## Meggai na lengguåhi gi UI

I modelon ASR **fino' Hapon ha'**. I lokalisasion README yan Colab UI ha kubri todu **183 aktibo na lengguåhi gi ISO 639 Set 1** (sin `sh`).

Engles (`en`) i prinsepåt na tinilaika. Hapon (`ja`) maribisa na tinilaika yan makopia komo `README.md`. I otro 181 na lengguåhi matulaika ginen Engles.

## Nota siha

- U påra i notebook yanggen tåya' GPU.
- I fine'nina na biahi ha deskåtga NeMo yan i modelo (~1.29 GB).
- I anakko' na audio ma dibidi gi halom.

## Prinsepåt na tinige' yan hinasso

Prinsipåt na fuente siha para tinilaika:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` i prinsepåt na kopia; `locales/ja.json` i maribisa na tinilaika gi fino' Hapon.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

I mantension tinilaika separado ginen i CI.

## Lisensia

Esti na repository gaige gi papa' i MIT License. Ti ma-distribuyi ta'lo i model Third Intelligence guini yan gaige gi papa' **Apache-2.0**. I otro na dependencias manggai lisensia-ñiha.
