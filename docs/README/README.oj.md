# Haas Japanese Colab

Google Colab mazina'igan wii-ozhibii'iged Japan-inwewin audio miinawaa video **Haas-ja-v1.5** Third Intelligence-ong.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_oj.ipynb)

## Gaganoonidiwinan

- **Gaa-diba'amaagowin:** Anokii Google Colab free GPU runtime-ing.
- **Japan ASR:** Aabajitoon [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters).
- **Output styles:** Aanji' `intended` (nitam) miinawaa `verbatim`.
- **Focus mode:** Miizh 0.5–60 s reference audio bezhig gaagiigidod wii-ozhibii'iged wiin eta.
- **Custom vocabulary:** Mashkawizi-mikwendam izhinikaazowinan miinawaa technical ikidowinan.
- **Fast engine (optional):** `USE_FAST_ENGINE` nitam `False`; Colab T4-ing nitam compilation ~2 minutes.
- **Timestamps miinawaa subtitles:** `subtitle` ozhitoon SRT; `none` gibaa'an timing.
- **Ginwaa files:** Anokaadan ginwaa audio miinawaa video files.
- **Google Drive wiidookodaadiwin:** Upload direct gemaa agindan Google Drive-ing; ZIP daa-ganawendaade Drive-ing.
- **Nibiiwa outputs:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest, miinawaa ZIP.

## Aabajitoowin

1. Onaabandan `INPUT_MODE` **1. Settings**-ing.
2. Onaabandan **Runtime → Run all**.
3. `INPUT_MODE = "upload"`-ing, onaabandan files **2. File selection / Google Drive mount**-ing.
4. Giizhitaag ZIP download-aade tibinawe.

## Output style, focus mode, miinawaa custom vocabulary

- `OUTPUT_STYLE`: `intended` (nitam) bini-ozhibii'igewin; `verbatim` ezhi-ikidong.
- `USE_FAST_ENGINE`: `True` biskaakonan `haas_asr.fast.accelerate(model)` (`False` nitam).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: blank section 2 upload (0.5–60 s) gemaa MyDrive path.
- `CUSTOM_VOCABULARY`: `Term=reading1,reading2; Term2=reading` (`=reading` onaabanjigan).

## Timestamp modes

- `none`: gaa timing info.
- `subtitle`: SRT chunk start/end times-ing.

## Decoder

Haas-ja-v1.5 aabajitoon TDT eta; gaa CTC ayaasinoon.

## Ginwaa files

`CHUNK_SECONDS` diba'an chunk duration. Nitam value onizhishi.

## Nibiiwa-inwewin UI

ASR model **Japan-inwewin eta**. README miinawaa Colab UI **183 active ISO 639 Set 1** inwewinan (`sh` gaa ayaasinoon).

Zhaaganaashiimowin (`en`) canonical source. Japan (`ja`) reviewed translation (`README.md`). 181 inwewinan translated Zhaaganaashiimowin-ing.

## Wiindamaagewinan

- Giishpin gaa GPU ayaasinoog mazina'igan gibichii.
- Nitam run download NeMo miinawaa ~1.29 GB model.
- Ginwaa audio anokii segments-ing.

## Canonical source miinawaa generation

Gichi-mazina’iganan gaa-gashkitoowaad ji-aazhaawizowag:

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

Translation maintenance bakwezhigaade CI-ing.

## License

O'ow repository MIT License-ing ayaa. Third Intelligence model gaa omaa miinawaa biidigaadesinoon miinawaa **Apache-2.0**-ing ayaa. Kotak dependencies tibinawe licenses ayaawan.
