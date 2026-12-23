# Haas Japanese Colab

Mukanda ya Google Colab samu na kusonika audio mpe video ya Japon ti **Haas-ja-v1.5** ya Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_kg.ipynb)

## Mambu ya mfunu

- **Ya ofele:** Ke salaka na GPU runtime ya ofele ya Google Colab.
- **ASR ya Japon:** Ke sadilaka [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters).
- **Mitindu ya kubasisa:** Soba na kati ya `intended` (ya ntete) mpe `verbatim`.
- **Focus mode:** Tula 0.5–60 s audio ya ntubi mosi samu na kusonika yandi kaka.
- **Dikisionere na nge mosi:** Kumisa ngolo bazina mpe bangogo ya tekiniki.
- **Masini ya nswalu (ya kupona):** `USE_FAST_ENGINE` kele `False` na luyantiku; na Colab T4 compilation ya ntete ~2 minuta.
- **Ntangu mpe subtitle:** `subtitle` ke salaka SRT; `none` ke katulaka ntangu.
- **Bafishie ya nda:** Ke salaka mpe bafishie ya nda ya audio mpe video.
- **Lusadisu ya Google Drive:** Tinda mbala mosi to tanga na Google Drive; ZIP lenda bumbama na Drive.
- **Mabasi mingi:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest mpe ZIP.

## Mutindu ya kusadila

1. Pona `INPUT_MODE` na **1. Settings**.
2. Pona **Runtime → Run all**.
3. Ti `INPUT_MODE = "upload"`, pona bafishie na **2. File selection / Google Drive mount**.
4. ZIP ke kulumuka yo mosi kana kisalu me mana.

## Mutindu ya kubasisa, focus mode mpe dikisionere

- `OUTPUT_STYLE`: `intended` (ya ntete) kusonika ya pwelele; `verbatim` mutindu bo tubaka.
- `USE_FAST_ENGINE`: kana `True`, ke kangulaka `haas_asr.fast.accelerate(model)` (`False` na luyantiku).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: bika mpamba samu na kutinda 0.5–60 s na kitini 2, to sonika nzila na MyDrive.
- `CUSTOM_VOCABULARY`: sonika `Term=reading1,reading2; Term2=reading` (`=reading` ya kupona).

## Mitindu ya ntangu

- `none`: nsangu ya ntangu kele ve.
- `subtitle`: SRT ti ntangu ya bandambu ya audio.

## Decoder

Haas-ja-v1.5 ke sadilaka kaka TDT; CTC kele ve.

## Bafishie ya nda

`CHUNK_SECONDS` ke yidikaka nda ya bitini. Ntalu ya luyantiku kele mbote mbala mingi.

## UI ya bandinga mingi

Model ya ASR kele **kaka samu na ndinga ya Japon**. Mbalula ya README mpe Colab UI ke tanga **bandinga 183 ya ISO 639 Set 1** (`sh` kele ve).

Kingelesi (`en`) kele nto ya ntete ya mbalula. Kijapon (`ja`) kele mbalula ya kutala mbote mpe kele `README.md`. Bandinga 181 ya nkaka me baluka katuka na Kingelesi.

## Mambu ya kuzaba

- Mukanda ke telama kana GPU kele ve.
- Mbala ya ntete ke baka NeMo mpe model (~1.29 GB).
- Audio ya nda ke salama na bitini na kati.

## Nto ya ntete mpe kusala

Ba canonical source yina lenda kubalulama:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` kele nto ya ntete; `locales/ja.json` kele mbalula ya Kijapon.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Kulunda bambalula me kabwana na CI.

## Nswa

Kisika yai ya mikanda kele na nsi ya nswa MIT. Model ya Third Intelligence ke kabulwaka ve awa diaka mpe yo kele na nsi ya **Apache-2.0**. Bisadilu ya nkaka kele na banswa na yo mosi.
