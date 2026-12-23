# Haas Japanese Colab

Google Colab ꁧꌠꁮ Third Intelligence **Haas-ja-v1.5** ꌠꈁꉾꉌꇩꑴ audio ꆈ video ꁧꌠꅪ.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_ii.ipynb)

## ꀋꇁꃅꑌ

- **ꁧꌤꀊꄸ:** Google Colab GPU runtime ꇁꃀꅪ.
- **ꉾꉌꇩꑴ ASR:** [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters).
- **Output styles:** `intended` (ꀉꅪꈁ) ꆈ `verbatim`.
- **Focus mode:** 0.5–60 s reference audio ꌠꋍꇁ.
- **Custom vocabulary:** ꑴꌠꆈ technical terms readings ꇁꅪ.
- **Fast engine (optional):** `USE_FAST_ENGINE` `False` ꀉꅪ; Colab T4 ~2 min first compilation.
- **Timestamps ꆈ subtitles:** `subtitle` SRT; `none` timing ꀊꅪ.
- **Long files:** Long audio ꆈ video files ꇁꅪ.
- **Google Drive:** Direct upload ꀊꉐ Google Drive; ZIP Drive ꇁꅪ.
- **Outputs:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest, ZIP.

## ꈁꐨꇁꅪ

1. **1. Settings** ꇁ `INPUT_MODE` ꐨꅪ.
2. **Runtime → Run all** ꐨꅪ.
3. `INPUT_MODE = "upload"` ꆈ **2. File selection / Google Drive mount** ꇁ files ꐨꅪ.
4. ZIP ꀉꅪ download ꅪ.

## Output style, focus mode, ꆈ custom vocabulary

- `OUTPUT_STYLE`: `intended` (ꀉꅪꈁ) / `verbatim`.
- `USE_FAST_ENGINE`: `True` ꆈ `haas_asr.fast.accelerate(model)` (`False` ꀉꅪ).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: section 2 upload (0.5–60 s) ꀊꉐ MyDrive path.
- `CUSTOM_VOCABULARY`: `Term=reading1,reading2; Term2=reading` (`=reading` ꐥꃅ).

## Timestamp modes

- `none`: timing ꀊꅪ.
- `subtitle`: chunk SRT.

## Decoder

Haas-ja-v1.5 TDT ꋍꇁ; CTC ꀊꅪ.

## ꍅꁧꏓ

`CHUNK_SECONDS` chunk duration ꇁꅪ.

## ꅪꋪꏓ UI

ASR model **ꉾꉌꇩꑴꋍꇁ**. README ꆈ Colab UI **183 active ISO 639 Set 1** (`sh` ꌐꅉ).

English (`en`) canonical source; Japanese (`ja`) reviewed (`README.md`); 181 locales translated from English.

## ꌠꁮꇁ

- GPU ꀊꅪꆈ notebook ꀊꅪ.
- First run NeMo ꆈ ~1.29 GB model download.
- Long audio chunks ꇁꅪ.

## Canonical source ꆈ generation

ꁱꂷꄻꐨꌠꌋꆀꊭꏦꄻꉆꌠꄉꇬ:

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

Translation maintenance separated from CI.

## License

ꆈꀊ repository MIT License ꅪ. Third Intelligence model ꀊꌋꅪ, **Apache-2.0** ꅪ. ꀋꌋ dependencies ꌠꅪ license.
