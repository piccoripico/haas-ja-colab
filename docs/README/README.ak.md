# Haas Japanese Colab

Google Colab nwoma a wɔde Third Intelligence **Haas-ja-v1.5** kyerɛw Japan kasa nne ne video.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_ak.ipynb)

## Nneɛma titiriw

- **Kwa:** Ɛyɛ adwuma wɔ Google Colab GPU runtime a ɛyɛ kwa so.
- **Japan kasa ASR:** Ɛde [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5), model a ɛwɔ bɛyɛ 0.63B parameters di dwuma.
- **Akyerɛw kwan:** Sesa wɔ `intended` (mfiase) ne `verbatim` ntam.
- **Focus mode:** Fa 0.5–60 s ɔkasafo nne tiawa ka ho na twe adwene si saa ɔkasafo no so.
- **Wo ankasa nsɛmfua:** Hyɛ din ne adwuma mu nsɛmfua den.
- **Inference engine a ɛyɛ ntɛm (wopɛ a):** `USE_FAST_ENGINE` yɛ `False` mfiase; bue ma adwuma tenten anaa pii (Colab T4 so compilation a edi kan di bɛyɛ simma 2).
- **Bere ne subtitles:** `subtitle` yɛ SRT de chunk ahye bere; `none` yi bere fi mu.
- **Fael tenten:** Ɛtumi di nne ne video fael tenten ho dwuma.
- **Google Drive mmoa:** Fa fael kɔ soro tẽẽ anaa kenkan fi Google Drive; wubetumi de ZIP asie Drive so.
- **Akyerɛw ahorow:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest, ne ZIP.

## Sɛnea wɔde di dwuma

1. Paw `INPUT_MODE` wɔ **1. Settings** mu.
2. Paw **Runtime → Run all**.
3. Sɛ `INPUT_MODE = "upload"` a, paw fael wɔ **2. File selection / Google Drive mount**.
4. Adwuma wie a, ZIP fael bɛba wo afiri so ankasa.

## Akyerɛw kwan, focus mode, ne wo ankasa nsɛmfua

- `OUTPUT_STYLE`: `intended` (mfiase) ma akyerɛw a ɛho tew; `verbatim` kyerɛw sɛnea wɔkae.
- `USE_FAST_ENGINE`: sɛ `True` a ɛbue `haas_asr.fast.accelerate(model)` (mfiase `False`).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: gyaw no kwa na fa 0.5–60 s nne kɔ soro wɔ ɔfã 2, anaa kyerɛ MyDrive kwan.
- `CUSTOM_VOCABULARY`: kyerɛw `Term=reading1,reading2; Term2=reading` (`=reading` nyɛ nhyɛ).

## Bere nhyehyɛe

- `none`: bere ho nsɛm biara nni mu.
- `subtitle`: SRT a ɛde chunk mfiase/awie bere di dwuma.

## Decoder

Haas-ja-v1.5 de TDT nkutoo di dwuma; CTC nni hɔ.

## Fael tenten

`CHUNK_SECONDS` kyerɛ bere a wɔkyekyɛ fael tenten mu. Wɔtaa kamfo mfiase bo no.

## Kasa ahorow UI

ASR model no ankasa yɛ **Japan kasa nkutoo**. README ne Colab UI kasa ahorow kata **183 active ISO 639 Set 1** kasa nyinaa so (`sh` nka ho).

Borɔfo (`en`) ne nkyerɛase fibea titiriw. Japan kasa (`ja`) yɛ nkyerɛase a wɔahwɛ mu na wɔde ayɛ `README.md`. Kasa 181 a aka no fi Borɔfo mu.

## Nsɛm a ɛho hia

- Sɛ GPU nni hɔ a nwoma no gyina.
- Mfiase dwumadi twe NeMo ne bɛyɛ 1.29 GB model.
- Wɔkyekyɛ nne tenten mu nketenkete wɔ mu.

## Fibea titiriw ne yɛ

Canonical source a wobetumi akyerɛ ase:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` yɛ Borɔfo fibea; `locales/ja.json` yɛ Japan kasa nkyerɛase a wɔahwɛ mu.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Nkyerɛase hwɛ ne CI yɛ soronko.

## Tumi krataa

Saa repository yi wɔ MIT License ase. Third Intelligence model no, wɔnkyekyɛ no bio wɔ ha na ɛwɔ **Apache-2.0** ase. Mfiridwuma afoforo a ɛka ho no kura wɔn ankasa tumi krataa.
