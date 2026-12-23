# Haas Japanese Colab

Google Colab bwio kor okor audio me video Japan ngago **Haas-ja-v1.5** Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_na.ipynb)

## Bwiema

- **Omo:** E korak Google Colab free GPU runtime ian.
- **Japan ASR:** E kamor [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters).
- **Imwin output:** Kora ean `intended` (mwed) me `verbatim`.
- **Focus mode:** Eka 0.5–60 s reference audio kor eijit dorer.
- **Custom vocabulary:** Kamor egen me technical dorer.
- **Fast engine (optional):** `USE_FAST_ENGINE` mwed `False`; Colab T4 ian compilation mwed ~2 minit.
- **Timestamps me subtitles:** `subtitle` e ko SRT; `none` e kadada timing.
- **File marara:** E korak file audio me video marara.
- **Google Drive support:** Upload direct me kora ian Google Drive; ZIP en save ian Drive.
- **Output eibong:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest me ZIP.

## Kamor

1. Kora `INPUT_MODE` ian **1. Settings**.
2. Kora **Runtime → Run all**.
3. Ngago `INPUT_MODE = "upload"`, kora file ian **2. File selection / Google Drive mount**.
4. ZIP en download ean ngago korak.

## Output style, focus mode me custom vocabulary

- `OUTPUT_STYLE`: `intended` (mwed) clean text; `verbatim` ean bwe ra dorer.
- `USE_FAST_ENGINE`: nga `True` e kamor `haas_asr.fast.accelerate(model)` (`False` mwed).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: blank section 2 upload (0.5–60 s) me MyDrive path.
- `CUSTOM_VOCABULARY`: `Term=reading1,reading2; Term2=reading` (`=reading` eka).

## Timestamp modes

- `none`: eob timing info.
- `subtitle`: SRT ngago chunk start/end times.

## Decoder

Haas-ja-v1.5 e kamor TDT wot; CTC eob.

## File marara

`CHUNK_SECONDS` e kora chunk duration. Mwed value omo.

## Etsimeduw UI

ASR model **Japan ituga wot**. README me Colab UI **183 active ISO 639 Set 1** ituga (`sh` eob).

English (`en`) canonical source. Japan (`ja`) reviewed translation (`README.md`). 181 ituga anga translated ngago English.

## Korer

- Bwiowen en ngab bwe eob GPU.
- Mwed run e download NeMo me model (~1.29 GB).
- Audio marara e korak ian parts.

## Canonical source me generation

Source canonical an dorerin:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` canonical; `locales/ja.json` reviewed Japanese.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Translation maintenance separated ngago CI.

## License

En repository eko ian MIT License. Third Intelligence model eko ngabw eba me ian **Apache-2.0**. Eka dependencies eko ngabw erar license.
