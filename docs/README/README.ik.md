# Haas Japanese Colab

Google Colab aglaqvik aglaqłuni Japan-miutun audio suli video Third Intelligence **Haas-ja-v1.5**-mik.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_ik.ipynb)

## Atuġnaqtut

- **Akiitchuq:** Suliqtuq Google Colab akiitchuq GPU runtime-mi.
- **Japan ASR:** Atuqtuq [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters).
- **Output styles:** Allakaaqtillugu `intended` (sivulliq) suli `verbatim`.
- **Focus mode:** Ililugu 0.5–60 s reference audio atausiq uqaqtumik.
- **Custom vocabulary:** Sangiłisillugit atiq suli technical uqautchit.
- **Tuaviqtuq engine (qiniġnaqtuq):** `USE_FAST_ENGINE` sivulliq `False`; Colab T4-mi sivulliq compilation ~2 minit.
- **Timestamps suli subtitles:** `subtitle` sanaluni SRT; `none` qamillugu timing.
- **Takisut files:** Suliqtuq takisut audio suli video files.
- **Google Drive ikayuuti:** Direct upload suli Google Drive; ZIP save-laaqtuq Drive-mi.
- **Outputs:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest, ZIP.

## Atuġniq

1. Qiniġlugu `INPUT_MODE` **1. Settings**-mi.
2. Qiniġlugu **Runtime → Run all**.
3. `INPUT_MODE = "upload"`-mi, qiniġlugit files **2. File selection / Google Drive mount**-mi.
4. Suliqniq iniqpaŋ, ZIP download-laaqtuq iŋmiñik.

## Output style, focus mode, suli custom vocabulary

- `OUTPUT_STYLE`: `intended` (sivulliq) / `verbatim`.
- `USE_FAST_ENGINE`: `True` ikillugu `haas_asr.fast.accelerate(model)` (`False` sivulliq).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: imaitchuq section 2 upload-mun (0.5–60 s) suli MyDrive path.
- `CUSTOM_VOCABULARY`: `Term=reading1,reading2; Term2=reading` (`=reading` qanugiq).

## Timestamp modes

- `none`: timing piitchuq.
- `subtitle`: chunk SRT.

## Decoder

Haas-ja-v1.5 atuqtuq TDT kisianni; CTC piitchuq.

## Takisut files

`CHUNK_SECONDS` aulataqtuq chunk duration. Sivulliq value nakuuruq.

## Uqautchit UI

ASR model **Japan-miutun kisianni**. README suli Colab UI **183 active ISO 639 Set 1** uqautchit (`sh` piiqtaq).

Naluaġmiutun (`en`) canonical source. Japan (`ja`) reviewed translation (`README.md`). Asiŋit 181 uqautchit translated Naluaġmiutun-miñ.

## Uqautchigutit

- GPU piitchuqpaŋ aglaqvik nuqqaġlaaqtuq.
- Sivulliq run download NeMo suli ~1.29 GB model.
- Takiqtuq audio avigługu suliqtuq.

## Canonical source suli generation

Canonical source-t nutserneqarsinnaasut:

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

Translation maintenance avigtaq CI-miñ.

## License

Una repository MIT License-mi ittuq. Third Intelligence model maani aglaaŋŋittuq suli **Apache-2.0**-mi ittuq. Allat dependencies namminiq license-qartut.
