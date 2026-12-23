# Haas Japanese Colab

Google Colab buka Japan gado audio bona video torea totona Third Intelligence **Haas-ja-v1.5** ida.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_ho.ipynb)

## Gaukara namodia

- **Dava lasi:** Google Colab dava lasi GPU runtime dekenai ia gaukara.
- **Japan ASR:** [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters) ia gaukaraia.
- **Torea dalana:** Haidaua `intended` (gunana) bona `verbatim` huanai.
- **Focus mode:** Taunimanima tamona ena 0.5–60 s audio oi henia ia sibona torea totona.
- **Oiemu hereva bukana:** Ladan bona teknikal hereva hagoadaia.
- **Haraga engine (abidia):** `USE_FAST_ENGINE` be `False` gunana; Colab T4 dekenai compilation gunana ~2 miniti.
- **Nega maka bona subtitle:** `subtitle` ese SRT ia karaia; `none` ese nega ia koua.
- **Faila latadia:** Audio bona video faila latadia ia gaukaraia diba.
- **Google Drive durua:** Upload henia eiava Google Drive dekena duahia; ZIP be Drive lalonai noho diba.
- **Torea momo:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest, bona ZIP.

## Gaukaraia dalana

1. **1. Settings** lalonai `INPUT_MODE` oi abia hidi.
2. **Runtime → Run all** oi abia hidi.
3. `INPUT_MODE = "upload"` ida, **2. File selection / Google Drive mount** lalonai faila oi abia hidi.
4. Gaukara ia ore murinai ZIP be sibona do ia download.

## Torea dalana, focus mode, bona hereva bukana

- `OUTPUT_STYLE`: `intended` (gunana) torea goeva; `verbatim` hereva bamona.
- `USE_FAST_ENGINE`: bema `True`, `haas_asr.fast.accelerate(model)` ia kehoa (`False` gunana).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: noho kava section 2 lalonai 0.5–60 s upload totona, eiava MyDrive dalana torea.
- `CUSTOM_VOCABULARY`: `Term=reading1,reading2; Term2=reading` torea (`=reading` abia).

## Nega maka dalana

- `none`: nega sivarai lasi.
- `subtitle`: kahana nega maka ida SRT.

## Decoder

Haas-ja-v1.5 ese TDT sibona ia gaukaraia; CTC lasi.

## Faila latadia

`CHUNK_SECONDS` ese kahana nega lata ia biagua. Gunana namba be namo nega momo.

## Gado momo UI

ASR model be **Japan gado sibona**. README bona Colab UI be **183 ISO 639 Set 1 gado** ibounai (`sh` lasi).

Inglis (`en`) be hahanaia badina gunana. Japan (`ja`) be itaia namonamo hahanaia bona `README.md` dekenai ia noho. Gado 181 ma haida be Inglis dekena idia hahanaia.

## Hadibaia hereva

- Bema GPU lasi, buka do ia gini.
- Nega gunana ese NeMo bona model (~1.29 GB) ia download.
- Audio latana be kahana kwadogidia dekenai ia gaukara.

## Badina gunana bona karaia

Gado hatobia badina:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` be badina gunana; `locales/ja.json` be itaia namonamo Japan hahanaia.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Hahanaia naria be CI dekena ia parara.

## Laiseni

Inai repository be MIT License henunai. Third Intelligence model be iniseni ia haria lou lasi, bona **Apache-2.0** henunai. Gaukara ma haida edia laiseni sibona idia abia.
