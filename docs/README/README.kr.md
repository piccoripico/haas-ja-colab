# Haas Japanese Colab

Kitabu Google Colab audio-a video-a təlam Japan-be ruwotəro **Haas-ja-v1.5** Third Intelligence-be-lan.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_kr.ipynb)

## Kəla-kəla

- **Bana ba:** Google Colab GPU runtime bana ba-lan cida sədin.
- **ASR təlam Japan-be:** [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters) faidatəyin.
- **Futu ruwobe:** Kəltəgə kate `intended` (buroye) kuru `verbatim`.
- **Focus mode:** Audio misalbe 0.5–60 s manama falbe yikəne shi fal dəga ruwotəro.
- **Kalma kəlabe:** Su-a kalma teknikal-a asutə duno’a.
- **Injin duwaro (karni):** `USE_FAST_ENGINE` buroyen `False`; Colab T4-lan compilation buroye ~2 minti.
- **Loktu-a subtitle-a:** `subtitle` SRT təndin; `none` loktu zakcin.
- **File kuruwu:** File audio-a video-a kuruwu cida sədin.
- **Bana Google Drive:** Upload di au Google Drive-lan kərane; ZIP Drive-lan gənatəyin.
- **Futu ngəwu:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest kuru ZIP.

## Futu faidatəbe

1. `INPUT_MODE` karnəne **1. Settings**-lan.
2. **Runtime → Run all** karnəne.
3. `INPUT_MODE = "upload"`-lan file karnəne **2. File selection / Google Drive mount**-lan.
4. Cida tamotəgənan ZIP kəlanzən download təyin.

## Futu ruwobe, focus mode kuru kalma kəlabe

- `OUTPUT_STYLE`: `intended` (buroye) ruwo kəske; `verbatim` futu gulzanadəgai.
- `USE_FAST_ENGINE`: `True`-lan `haas_asr.fast.accelerate(model)` fəleyin (`False` buroye).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: dero kolne section 2-lan 0.5–60 s upload diro, au zawal MyDrive-be ruwone.
- `CUSTOM_VOCABULARY`: `Term=reading1,reading2; Term2=reading` ruwone (`=reading` karno).

## Futu loktube

- `none`: gargam loktube ba.
- `subtitle`: SRT loktu nashabe-lan.

## Decoder

Haas-ja-v1.5 TDT bas faidatəyin; CTC ba.

## File kuruwu

`CHUNK_SECONDS` loktu nashabe tawatsəgin. Adadu buroye ngəla ngəwuro.

## UI təlam ngəwube

Model ASR-də **təlam Japan-be bas**. Fasara README-a Colab UI-a **təlam 183 ISO 639 Set 1**-be samma zamzəna (`sh` ba).

Nasara (`en`) asəl fasarabe. Japan (`ja`) fasara kurata kuru `README.md`-ro gənata. Təlam 181 gadə Nasara-lan fasartəna.

## Gargam

- GPU ba’aga kitabu dajiyin.
- Badiyaram buroye NeMo-a model (~1.29 GB)-a download sədin.
- Audio kuruwudə nasha-nashalan cida təyin.

## Asəl kuru təndin

Canonical translatable source-a:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` asəl; `locales/ja.json` fasara Japan-be kurata.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Cida fasarabe CI-lan yaktəna.

## License

Repository adə MIT License cidiya mbeji. Model Third Intelligence bə na adən faida yitagənyi kuru **Apache-2.0** cidiya mbeji. Kayan gade sandiye license nza mbeji.
