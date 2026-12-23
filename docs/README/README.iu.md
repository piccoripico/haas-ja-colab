# Haas Japanese Colab

Google Colab ᑎᑎᕋᕐᕕᒃ ᑎᑎᕋᖅᖢᓂ ᔮᐸᓐᒥᐅᑐᑦ audio ᐊᒻᒪᓗ video Third Intelligence **Haas-ja-v1.5**-ᑎᒍᑦ.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_iu.ipynb)

## ᐱᔪᓐᓇᕐᓂᖏᑦ

- **ᐊᑭᖃᙱᑦᑐᖅ:** ᐊᐅᓚᔪᖅ Google Colab ᐊᑭᖃᙱᑦᑐᖅ GPU runtime-ᒥ.
- **ᔮᐸᓐ ASR:** ᐊᑐᖅᑐᖅ [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters).
- **Output styles:** ᐊᓯᔾᔨᖅᑕᐅᔪᓐᓇᖅᑐᖅ `intended` (ᓯᕗᓪᓕᖅ) ᐊᒻᒪᓗ `verbatim`.
- **Focus mode:** ᐃᓕᓯᓗᑎᑦ 0.5–60 s ᓂᐱ ᐆᒃᑐᕋᐅᑦ ᐊᑕᐅᓯᕐᒥᒃ ᐅᖃᖅᑎᒥᒃ.
- **Custom vocabulary:** ᓴᙱᒃᑎᒋᐊᖅᑎᓪᓗᒋᑦ ᐊᑏᑦ ᐊᒻᒪᓗ technical ᐅᖃᐅᓰᑦ.
- **ᓱᒃᑲᔪᖅ engine (ᓂᕈᐊᒐᒃᓴᖅ):** `USE_FAST_ENGINE` ᓯᕗᓪᓕᖅ `False`; Colab T4-ᒥ ᓯᕗᓪᓕᖅ compilation ~2 ᒥᓂᑦ.
- **ᖃᖓᒃᑰᕐᓂᖅ ᐊᒻᒪᓗ subtitles:** `subtitle` ᓴᓇᔪᖅ SRT; `none` ᖃᒥᑦᑎᔪᖅ timing.
- **ᑕᑭᔪᑦ ᐹᓚᑦ:** ᐱᓕᕆᐊᖃᖅᑐᖅ ᑕᑭᔪᓂᒃ audio ᐊᒻᒪᓗ video ᐹᓚᓂᒃ.
- **Google Drive ᐃᑲᔪᖅᑎ:** ᑐᓂᓯᓗᑎᑦ ᐅᕝᕙᓘᓐᓃᑦ ᐅᖃᓕᒫᕐᓗᑎᑦ Google Drive-ᒥ; ZIP ᑐᖅᑯᖅᑕᐅᔪᓐᓇᖅᑐᖅ Drive-ᒥ.
- **Outputs:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest, ZIP.

## ᐊᑐᕐᓂᖓ

1. ᓂᕈᐊᕐᓗᒍ `INPUT_MODE` **1. Settings**-ᒥ.
2. ᓂᕈᐊᕐᓗᒍ **Runtime → Run all**.
3. `INPUT_MODE = "upload"`-ᒥ, ᓂᕈᐊᕐᓗᒋᑦ ᐹᓚᑦ **2. File selection / Google Drive mount**-ᒥ.
4. ᐱᔭᕇᖅᐸᑦ ZIP ᐊᒻᒧᐊᖅᑕᐅᓂᐊᖅᑐᖅ ᐃᒻᒥᓂᒃ.

## Output style, focus mode, ᐊᒻᒪᓗ custom vocabulary

- `OUTPUT_STYLE`: `intended` (ᓯᕗᓪᓕᖅ) ᓴᓗᒪᔪᖅ ᑎᑎᕋᖅ; `verbatim` ᐅᖃᖅᑕᐅᔪᑎᑐᑦ.
- `USE_FAST_ENGINE`: `True` ᐃᑭᑦᑎᔪᖅ `haas_asr.fast.accelerate(model)` (`False` ᓯᕗᓪᓕᖅ).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: ᐃᒪᖃᙱᓪᓗᓂ section 2 upload-ᒧᑦ (0.5–60 s) ᐅᕝᕙᓘᓐᓃᑦ MyDrive ᐊᖅᑯᑎ.
- `CUSTOM_VOCABULARY`: `Term=reading1,reading2; Term2=reading` (`=reading` ᓂᕈᐊᕈᓐᓇᖅᑐᖅ).

## Timestamp modes

- `none`: timing ᐱᑕᖃᙱᑦᑐᖅ.
- `subtitle`: ᐊᕕᒃᑐᖅᓯᒪᔪᑦ ᖃᖓᒃᑰᕐᓂᖏᑎᒍᑦ SRT.

## Decoder

Haas-ja-v1.5 ᐊᑐᖅᑐᖅ TDT ᑭᓯᐊᓂ; CTC ᐱᑕᖃᙱᑦᑐᖅ.

## ᑕᑭᔪᑦ ᐹᓚᑦ

`CHUNK_SECONDS` ᐊᐅᓚᑦᑎᔪᖅ chunk ᐊᑯᓂᐅᓂᖓᓂᒃ. ᓯᕗᓪᓕᖅ ᓈᓴᐅᑎ ᐱᐅᓂᖅᓴᖅ.

## ᐅᖃᐅᓰᑦ ᐅᓄᖅᑐᑦ UI

ASR model **ᔮᐸᓐᒥᐅᑐᑦ ᑭᓯᐊᓂ**. README ᐊᒻᒪᓗ Colab UI **183 active ISO 639 Set 1** ᐅᖃᐅᓰᑦ (`sh` ᐲᔭᖅᑕᐅᔪᖅ).

ᖃᓪᓗᓈᑎᑐᑦ (`en`) canonical source. ᔮᐸᓐ (`ja`) reviewed translation (`README.md`). ᐊᓯᖏᑦ 181 ᐅᖃᐅᓰᑦ ᑐᑭᓕᐅᖅᑕᐅᔪᑦ ᖃᓪᓗᓈᑎᑐᑦ.

## ᐅᖃᐅᓯᒃᓴᑦ

- GPU ᐱᑕᖃᙱᑉᐸᑦ ᑎᑎᕋᕐᕕᒃ ᓄᖅᑲᕐᓂᐊᖅᑐᖅ.
- ᓯᕗᓪᓕᖅ run ᐊᒻᒧᐊᖅᓯᔪᖅ NeMo ᐊᒻᒪᓗ ~1.29 GB model.
- ᑕᑭᔪᖅ audio ᐊᕕᒃᑐᖅᑕᐅᓪᓗᓂ ᐱᓕᕆᐊᖑᔪᖅ.

## Canonical source ᐊᒻᒪᓗ generation

ᑐᙵᕕᐅᔪᑦ ᐅᖃᐅᓰᑦ ᐊᓯᔾᔨᖅᑕᐅᔪᓐᓇᖅᑐᑦ:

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

Translation maintenance ᐊᕕᒃᑐᖅᓯᒪᔪᖅ CI-ᒥᑦ.

## ᓚᐃᓴᓐᓯ

ᑖᓐᓇ repository MIT License-ᒧᑦ ᐱᔪᓐᓇᐅᑎᖃᖅᐳᖅ. Third Intelligence model ᐅᕙᓂ ᐊᑐᖅᑕᐅᒃᑲᓐᓂᖏᓚᖅ ᐊᒻᒪ **Apache-2.0**-ᒧᑦ ᐊᐅᓚᑕᐅᓪᓗᓂ. ᐊᓯᖏᑦ ᐱᔨᑦᑎᕋᐅᑏᑦ ᓇᖕᒥᓂᖅ ᐱᔪᓐᓇᐅᑎᖃᖅᐳᑦ.
