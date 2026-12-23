# Haas Japanese Colab

Google Colab notbuk blong raetemdaon audio mo video blong Japan wetem Third Intelligence **Haas-ja-v1.5**.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_bi.ipynb)

## Ol samting we i save mekem

- **Fri:** I wok long fri GPU runtime blong Google Colab.
- **Japan ASR:** I yusum [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters).
- **Stael blong raetem:** Jenis bitwin `intended` (difolt) mo `verbatim`.
- **Focus mode:** Putum 0.5–60 s audio sampl blong wan man blong fokas long hem nomo.
- **Kastom diksonari:** Leftemap ol nem mo teknikal wod.
- **Kwik enjin (opsenol):** `USE_FAST_ENGINE` i `False` long stat; fas kompaelesen long Colab T4 i tekem ~2 minit.
- **Taem mak mo sabtaetol:** `subtitle` i mekem SRT wetem taem blong ol pis; `none` i no putum taem.
- **Longfala fael:** I save wokem ol longfala audio mo video fael.
- **Google Drive sapot:** Aplodem stret o ridim long Google Drive; ZIP i save sev long Drive.
- **Plante kaen fael:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest, mo ZIP.

## Hao blong yusum

1. Jusum `INPUT_MODE` long **1. Settings**.
2. Klikim **Runtime → Run all**.
3. Wetem `INPUT_MODE = "upload"`, jusum ol fael long **2. File selection / Google Drive mount**.
4. ZIP fael i daonlod otomatik taem wok i finis.

## Stael blong raetem, focus mode mo kastom diksonari

- `OUTPUT_STYLE`: `intended` (difolt) i klin teks; `verbatim` i stret olsem we man i talem.
- `USE_FAST_ENGINE`: tanem `haas_asr.fast.accelerate(model)` taem i `True` (difolt `False`).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: livim emti blong aplodem 0.5–60 s sampl long seksen 2, o putum rot long MyDrive.
- `CUSTOM_VOCABULARY`: raetem `Term=reading1,reading2; Term2=reading` (`=reading` opsenol).

## Taem mak mod

- `none`: no gat taem.
- `subtitle`: SRT wetem taem blong ol pis audio.

## Dekoda

Haas-ja-v1.5 i yusum TDT nomo; CTC i no stap.

## Longfala fael

`CHUNK_SECONDS` i kontrolem longfala blong wanwan pis insaed. Difolt namba i gud moa long plante taem.

## UI long plante lanwis

ASR model hem i blong **Japan lanwis nomo**. README mo Colab UI i kavremap **183 aktiv ISO 639 Set 1 lanwis** (i no kaontem `sh`).

Inglis (`en`) hemi nambawan sos blong translesen. Japan (`ja`) i jekem finis mo stap olsem `README.md`. Ol narafala 181 lanwis oli transletem aot long Inglis.

## Ol not

- Notbuk i stop sipos i no gat GPU.
- Fas taem i daonlodem NeMo mo model (~1.29 GB).
- Longfala audio i katkatem insaed.

## Sos mo bild

Ol canonical source we oli save translate:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` hemi difolt sos; `locales/ja.json` hemi Japan translesen.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Wok blong translesen i stap sepret long CI.

## Laesens

Repositri ia i stap aninit long MIT License. Model blong Third Intelligence i no stap sevem bakegen long ples ia mo i stap aninit long **Apache-2.0**. Ol narafala tul oli gat ol prapa laesens blong olgeta.
