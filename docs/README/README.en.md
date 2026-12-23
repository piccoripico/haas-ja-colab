# Haas Japanese Colab

Google Colab notebook for transcribing Japanese audio and video with Third Intelligence **Haas-ja-v1.5**.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_en.ipynb)

## Features

- **Free:** Runs on Google Colab's free GPU runtime.
- **Japanese ASR:** Uses [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5), an approximately 0.63B-parameter model for Japanese speech recognition with improved noise robustness and punctuation.
- **Output styles:** Switch between `intended` (default, removes fillers and restarts) and `verbatim` (as spoken).
- **Focus mode:** Optionally provide a 0.5–60 s reference clip of one speaker to focus on that speaker when voices overlap.
- **Custom vocabulary:** Boost names and technical terms using optional readings.
- **Optional fast inference engine:** `USE_FAST_ENGINE` is `False` by default; enable it for long or batch runs (first compilation takes about 2 minutes on Colab T4).
- **Timestamps and subtitles:** `subtitle` generates SRT with approximate chunk-boundary timestamps; `none` disables timing. Native word/character timestamps are unavailable.
- **Long-file processing:** Long audio and video files can also be processed.
- **Google Drive support:** Upload files directly or read them from Google Drive; the output ZIP can optionally be saved to Drive.
- **Multiple outputs:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest, and ZIP.

## Usage

1. Choose `INPUT_MODE` in **1. Settings** and adjust other settings if needed.
2. Select **Runtime → Run all**.
3. With `INPUT_MODE = "upload"`, choose files in **2. File selection / Google Drive mount**.
4. The output ZIP is downloaded automatically after processing.

## Output style, focus mode, and custom vocabulary

- `OUTPUT_STYLE`: `intended` (default) produces clean text without fillers or restarts; `verbatim` transcribes everything as spoken.
- `USE_FAST_ENGINE`: enables `haas_asr.fast.accelerate(model)` when `True` (`False` by default).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: when enabled, leave `FOCUS_SPEAKER_PATH` blank to upload a 0.5–60 s reference clip in section 2, or provide a path under MyDrive (or an absolute path).
- `CUSTOM_VOCABULARY`: enter `Term=reading1,reading2; Term2=reading` (readings are usually kana; `=reading` may be omitted).

## Timestamp modes

- `none`: no timing information.
- `subtitle`: SRT with approximate audio-chunk start/end times (not word-level alignment).

## Decoder

Haas-ja-v1.5 uses TDT only; CTC is unavailable.

## Long files

`CHUNK_SECONDS` controls the internal chunk duration used for long files. Larger values reduce boundaries and preserve more context, but make each inference heavier and may increase GPU memory use. Smaller values make each inference lighter but create more boundaries, which can affect recognition around those points. The default is recommended in most cases.

## Localized UI

The ASR model itself is **Japanese-only**. README and Colab UI localization covers all **183 active ISO 639 Set 1 languages** (deprecated `sh` excluded).

English (`en`) is the canonical translation source. Japanese (`ja`) is a reviewed translation and is copied to the repository root as the default `README.md` presentation. The root Japanese README is **not** used as a translation source. The other 181 locales are translated from English.

## Notes

- The notebook stops before transcription if a GPU is unavailable.
- Processing time depends on input length, settings, and the GPU assigned by Colab. The first run also downloads NeMo and the approximately 1.29 GB model.
- Long audio is processed in internal chunks, so recognition can be affected around chunk boundaries.

## Canonical source and generation

Canonical translatable sources:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` is the synchronized canonical snapshot. Japanese is maintained as a reviewed translation in `locales/ja.json`, and its README snapshot is copied to root `README.md`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Translation maintenance is separate from ordinary CI. Ordinary users and CI do not need translation credentials.

## License

This repository is licensed under the MIT License. The Third Intelligence model is not redistributed here and is governed by **Apache-2.0**. Third-party dependencies retain their own licenses.
