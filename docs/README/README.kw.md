# Haas Japanese Colab

Lyver-nodennow Google Colab rag treuskrifa son ha gwydhyow Japanek gans **Haas-ja-v1.5** dhyworth Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_kw.ipynb)

## Nasyow

- **Heb kost:** Yma ow resek war GPU heb kost Google Colab.
- **ASR Japanek:** Yma ow kul devnydh a [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B paramedrow) gans gwell gorthtro orth tros ha poyntyans.
- **Stylyow eskorrans:** Chanjya ynter `intended` (defowt) ha `verbatim`.
- **Modh fokus:** Profya klipp derivadow 0.5–60 s a unn kowsyas rag fokusya warno pan yw levow war-barth.
- **Gerva bersonel:** Krevhe henwyn ha termow teknek gans redyansow dewisek.
- **Jynn uskis dewisek:** `USE_FAST_ENGINE` yw `False` dre dhefowt; galosegi rag ober hir po bagasow (~2 vynysen kynsa kompylyans war Colab T4).
- **Stampyow termyn hag is-titlow:** `subtitle` a wra SRT gans oryon ogas a dharnow; `none` a dhifun termyn.
- **Restrennow hir:** Yma ow skoodhya restrennow hir a son ha gwydhyow.
- **Skoodhyans Google Drive:** Ughkarga yn teythyek po redya dhyworth Google Drive; an ZIP a yll bos gwithys yn Drive.
- **Meur a eskorransow:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest ha ZIP.

## Devnydh

1. Dewis `INPUT_MODE` yn **1. Settings** ha chanjya settyansow erel mar pydh edhom.
2. Dewis **Runtime → Run all**.
3. Gans `INPUT_MODE = "upload"`, dewis restrennow yn **2. File selection / Google Drive mount**.
4. An ZIP eskorrans a vydh iskergys yn awtomatek wosa an ober.

## Styl eskorrans, modh fokus ha gerva bersonel

- `OUTPUT_STYLE`: `intended` (defowt) a re tekst glan heb geryow leunhe; `verbatim` a dreuskrif ger-worth-ger.
- `USE_FAST_ENGINE`: galosegi `haas_asr.fast.accelerate(model)` pan yw `True` (`False` dre dhefowt).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: gasa gwag rag ughkarga 0.5–60 s yn rann 2 po ri hyns yn MyDrive (po hyns leun).
- `CUSTOM_VOCABULARY`: entra `Term=reading1,reading2; Term2=reading` (redyansow yn kana dell yw usys; `=reading` yw dewisek).

## Modhow stamp termyn

- `none`: heb kedhlow termyn.
- `subtitle`: SRT gans termynyow dalleth/diwedh ogas a dharnow (nag yn level ger).

## Dekodyer

Haas-ja-v1.5 a wra devnydh a TDT yn unnik; nyns yw CTC kavadow.

## Restrennow hir

`CHUNK_SECONDS` a rewlya hirder an darnow a-ji rag restrennow hir. An defowt yw komendys yn brassa rann a gasow.

## Ynterfas leelhes

An model ASR y honan yw **rag Japanek yn unnik**. Leelheans README ha Colab UI a gudh oll an **183 yeth weythresek yn ISO 639 Set 1** (heb `sh`).

Sowsnek (`en`) yw an fenten treylyans ganonek. Japanek (`ja`) yw treylyans hwithrys ha kopies avel `README.md`. An 181 yeth aral yw treylys dhyworth Sowsnek.

## Nodennow

- An lyver-nodennow a hedha mar nyns eus GPU kavadow.
- An kynsa resek a iskarg NeMo ha'n model (~1.29 GB).
- Son hir yw oberys yn darnow a-ji.

## Fenten ganonek ha dinythyans

Pennfentenow canonical treusadow:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` yw an kopi ganonek. Japanek yw gwithys yn `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Mentena treylyansow yw dibarow dhyworth CI usadow.

## Leshyans

An gwithva ma yw yn-dann an leshyans MIT. Nyns yw model Third Intelligence daslesys omma ha yma yn-dann **Apache-2.0**. Tredhe-parti krestennow a with aga leshyansow aga honan.
