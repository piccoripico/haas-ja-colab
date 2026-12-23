# Haas Japanese Colab

Mbeti ti Google Colab ti su audio na video ti yanga ti Japon na **Haas-ja-v1.5** ti Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_sg.ipynb)

## Akusala ti lo

- **Senge senge:** Lo tambela na ndo GPU runtime senge senge ti Google Colab.
- **ASR ti Japon:** Lo sara kusala na [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B paramètres).
- **Alê ti sigingo mbeti:** Gbian na popo ti `intended` (kozo ni) na `verbatim`.
- **Focus mode:** Zia go ti tapande (0.5–60 s) ti zo oko ti su gi tënë ti lo.
- **Dictionnaire ti mo mveni:** Kpengba airi na atënë ti kusala.
- **Masini ti hio (ti soro):** `USE_FAST_ENGINE` ayeke `False` na tongo nda ni; na Colab T4 compilation kozo ~minute 2.
- **L'heure na subtitles:** `subtitle` aleke SRT; `none` akanga l'heure.
- **Afichier so ayo:** Lo sara kusala nga na afichier ti audio na video so ayo.
- **Maboko ti Google Drive:** Tokua hio wala diko na Google Drive; a lingbi ti bata ZIP na Drive.
- **Asigingo mingi:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest na ZIP.

## Lege ti sarango kusala

1. Soro `INPUT_MODE` na **1. Settings**.
2. Soro **Runtime → Run all**.
3. Na `INPUT_MODE = "upload"`, soro afichier na **2. File selection / Google Drive mount**.
4. ZIP ayeke zu lo mveni tongana kusala ahunzi.

## Lê ti sigingo, focus mode na dictionnaire

- `OUTPUT_STYLE`: `intended` (kozo ni) mbeti so avuru; `verbatim` tongana so a tene ni.
- `USE_FAST_ENGINE`: tongana `True`, alungula `haas_asr.fast.accelerate(model)` (`False` na tongo nda ni).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: zia senge ti tokua 0.5–60 s na mbage 2, wala fa lege na MyDrive.
- `CUSTOM_VOCABULARY`: su `Term=reading1,reading2; Term2=reading` (`=reading` ti soro).

## Alê ti l'heure

- `none`: sango ti l'heure ayeke dä pepe.
- `subtitle`: SRT na al'heure ti ambage ti go.

## Decoder

Haas-ja-v1.5 ayeke sara kusala gi na TDT; CTC ayeke dä pepe.

## Afichier so ayo

`CHUNK_SECONDS` akomande yongo ti ambage na yâ ni. Wungo ti tongo nda ni ayeke nzoni mingi ni.

## UI ti ayanga mingi

Modèle ASR ni ayeke **gi ndali ti yanga ti Japon**. Kiringo pekoni ti README na Colab UI amu **ayanga 183 kue ti ISO 639 Set 1** (`sh` ayeke dä pepe).

Anglais (`en`) ayeke kozo nda ti kiringo pekoni. Japon (`ja`) ayeke kiringo pekoni so a ba ni nzoni si aduti `README.md`. Ambeni yanga 181 a kiri pekoni londo na Anglais.

## Batango li

- Mbeti ayeke luti tongana GPU ayeke dä pepe.
- Kozo kusala amu NeMo na modèle (~1.29 GB).
- Go so ayo a sara kusala na ni na ambage na yâ ni.

## Kozo nda na lekengo ni

Âsource ti mbênî so alingbi ti traduction:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` ayeke kozo nda; `locales/ja.json` ayeke kiringo pekoni ti Japon so a ba ni nzoni.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Batango kiringo pekoni akangbi na CI.

## Licence

Dâ so ayeke na gbe ti licence MIT. A kangbi modèle ti Third Intelligence ge mbeni pepe na lo yeke na gbe ti **Apache-2.0**. Ambeni ye so a kanga tere na ni abata licence ti ala mveni.
