# Haas Japanese Colab

Google Colab notebook Third Intelligence **Haas-ja-v1.5** xiqsitaah Japanih afih xagar kee vidiyo faylitte kitabiyya abah.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_aa.ipynb)

## Ximmooma

- **Bilaash:** Google Colab bilaash GPU runtime-il taamitah.
- **Japanih ASR:** [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) xiqsitah, 0.63B parameter-le Japanih afih yaabih model.
- **Yewqeh suura:** `intended` (naharsi) kee `verbatim` fanat milaagimta.
- **Focus mode:** 0.5–60 s yaabah xagar culusak inki numih yaabal dubuk kitabiyya aba.
- **Custom vocabulary:** Migaaqitte kee teknikal qangoora maqarrisa.
- **Sissik inference engine (doorit):** `USE_FAST_ENGINE` naharsi `False`; derre taamah fak (Colab T4-il naharsi compilation 2 minit).
- **Wakti kee subtitle:** `subtitle` chunk waktil SRT hadlah; `none` wakti kala.
- **Derre faylitte:** Derre xagar kee vidiyo faylitte taamitah.
- **Google Drive:** Faylitte upload ab hinnay Google Drive-ik akri; ZIP Drive-il daanisimta.
- **Mango yewqeh:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest kee ZIP.

## Xiqsita inna

1. **1. Settings** addat `INPUT_MODE` doorit.
2. **Runtime → Run all** doorit.
3. `INPUT_MODE = "upload"` tekkeek, **2. File selection / Google Drive mount** addat faylitte doorit.
4. Taama gaba kaltaah ZIP ummanih oobisima.

## Output style, focus mode, kee custom vocabulary

- `OUTPUT_STYLE`: `intended` (naharsi) filler kalah qaddo kitabiyya; `verbatim` yaaben innal.
- `USE_FAST_ENGINE`: `True` tekkeek `haas_asr.fast.accelerate(model)` faka (naharsi `False`).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: Section 2-il 0.5–60 s xagar upload ab, hinnay MyDrive gita culus.
- `CUSTOM_VOCABULARY`: `Term=reading1,reading2; Term2=reading` suural culus (`=reading` doorit).

## Timestamp modes

- `none`: wakti mayan.
- `subtitle`: chunk waktil SRT hadlah.

## Decoder

Haas-ja-v1.5 TDT dubuk xiqsitah; CTC mayan.

## Derre faylitte

`CHUNK_SECONDS` derre faylitte addat kurruuma waktih gid xiqta. Naharsi doorit mangom uddur kassiisima.

## Mango afih UI

ASR model **Japanih af dubuk** xiqsitah. README kee Colab UI **183 active ISO 639 Set 1** afitteh hadlimteh (`sh` kalak).

Ingiliz af (`en`) naharsi source kinni. Japanih af (`ja`) cubbusen tafsira kinni, `README.md`-il gacsimta. Kalah tan 181 afitte Ingiliz afak tafsirimeh.

## Kassiisitte

- GPU ane waytek, kitabiyya qimbissah naharat notebook soolah.
- Naharsi gexso NeMo kee 1.29 GB model oobisima.
- Derre xagar addat kurrumak taamitah.

## Canonical source kee hadla

Canonical translate takke sources:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` canonical snapshot kinni. `locales/ja.json` cubbusen Japanih af tafsira kinni.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Tafsira dacayri CI-k baxsa. CI kee Colab xiqsittoh tafsira API key mafaxxima.

## License

Ta repository MIT License guba tan. Third Intelligence model akkek ma-yace, **Apache-2.0** guba tan. Gersi malkititte sinni license leh.
