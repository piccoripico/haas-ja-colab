# Haas Japanese Colab

Google Colab nhoma a wɔde kyerɛw Japan kasa audio ne video denam Third Intelligence **Haas-ja-v1.5** so.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_tw.ipynb)

## Nneɛma a ɛwɔ mu

- **Kwa:** Ɛyɛ adwuma wɔ Google Colab GPU runtime a ɛyɛ kwa so.
- **Japan ASR:** Ɛde [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters) a etumi gyina dede ano yiye di dwuma.
- **Akyerɛw akwan:** Paw `intended` (mfitiase) anaa `verbatim`.
- **Focus mode:** Fa ɔkasafo baako nne tiawa (0.5–60 s) ka ho na atim ne so bere a nne fra.
- **Wo ankasa nsɛmfua:** Hyɛ din ne mfiridwuma nsɛmfua mu den.
- **Mfiri a ɛyɛ ntɛm (wubetumi apaw):** `USE_FAST_ENGINE` yɛ `False` wɔ mfitiase; sɔ ma adwuma tenten anaa pii (~simma 2 compilation a edi kan wɔ Colab T4).
- **Bere agyiraehyɛde ne subtitles:** `subtitle` yɛ SRT; `none` dum bere.
- **Fael atenten:** Ɛboa audio ne video fael atenten nso.
- **Google Drive mmoa:** Fa kɔ tẽẽ anaa kenkan fi Google Drive; wubetumi de ZIP asie Drive so.
- **Akyerɛw ahorow pii:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest ne ZIP.

## Sɛnea wɔde di dwuma

1. Paw `INPUT_MODE` wɔ **1. Settings** na sesa nhyehyɛe foforo sɛ ehia a.
2. Paw **Runtime → Run all**.
3. De `INPUT_MODE = "upload"` paw fael wɔ **2. File selection / Google Drive mount**.
4. ZIP no bɛba wo afiri so ara adwuma no wie a.

## Akyerɛw kwan, focus mode ne custom vocabulary

- `OUTPUT_STYLE`: `intended` (mfitiase) akyerɛw a ɛho tew; `verbatim` asɛmfua biara sɛnea wɔkae.
- `USE_FAST_ENGINE`: sɛ ɛyɛ `True` a, ɛsɔ `haas_asr.fast.accelerate(model)` (`False` mfitiase).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: gya hɔ kwa na fa 0.5–60 s kɔ wɔ ɔfa 2, anaa kyerɛw MyDrive kwan.
- `CUSTOM_VOCABULARY`: kyerɛw `Term=reading1,reading2; Term2=reading` (akenkan taa wɔ kana mu; `=reading` nyɛ nhyɛ).

## Bere agyiraehyɛde akwan

- `none`: bere ho nsɛm biara nni hɔ.
- `subtitle`: SRT a ɛwɔ asinasin mfitiase/awiei bere (ɛnyɛ asɛmfua biara).

## Decoder

Haas-ja-v1.5 de TDT nkutoo di dwuma; CTC nni hɔ.

## Fael atenten

`CHUNK_SECONDS` hwɛ asinasin tenten so. Mfitiase nɔma no yɛ papa wɔ bere dodow mu.

## Kasa ahorow pii UI

ASR model no ankasa yɛ **Japan kasa nkutoo**. README ne Colab UI nkyerɛase kata **ISO 639 Set 1 kasa 183 nyinaa** so (a `sh` nka ho).

Borɔfo (`en`) ne nkyerɛase fibea titiriw. Japan (`ja`) yɛ nkyerɛase a wɔahwɛ mu yiye na ɛyɛ `README.md`. Kasa 181 a aka no fi Borɔfo mu.

## Nkaebɔ

- Nhoma no bɛgyina sɛ GPU nni hɔ a.
- Bere a edi kan twe NeMo ne model (~1.29 GB).
- Wɔkyekyɛ audio tenten mu asinasin wɔ mu.

## Fibea titiriw ne ne yɛ

Fibea titiriw a wobetumi akyerɛ ase:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` yɛ fibea titiriw. Japan wɔ `locales/ja.json` mu.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Nkyerɛase hwɛ so da nkyɛn fi CI ho.

## Tumi krataa

Saa adekorabea yi wɔ MIT Tumi Krataa ase. Wɔnkyekyɛ Third Intelligence model no bio wɔ ha na ɛwɔ **Apache-2.0** ase. Nneɛma foforo a ɛka ho no kura wɔn ankasa tumi krataa.
