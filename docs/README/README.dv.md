# Haas Japanese Colab

Third Intelligence **Haas-ja-v1.5** ބޭނުންކޮށްގެން ޖަޕާނު އޯޑިއޯ އަދި ވީޑިއޯ ލިޔުމަށް ބަދަލުކުރާ Google Colab ނޯޓްބުކް.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_dv.ipynb)

## ފީޗާތައް

- **ހިލޭ:** Google Colab ގެ ހިލޭ GPU ރަންޓައިމްގައި މަސައްކަތްކުރެއެވެ.
- **ޖަޕާނު ASR:** [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B ޕެރެމީޓަރު) ބޭނުންކުރެއެވެ.
- **އައުޓްޕުޓް ސްޓައިލްތައް:** `intended` (ޑިފޯލްޓް) އަދި `verbatim` ދެމެދު ބަދަލުކުރެވެއެވެ.
- **ފޯކަސް މޯޑް:** އެއް ވާހަކަދައްކާ މީހަކަށް އަމާޒުކުރުމަށް 0.5–60 ސިކުންތުގެ ރެފަރެންސް ކްލިޕެއް ދެވިދާނެއެވެ.
- **ކަސްޓަމް ވޮކެބިއުލަރީ:** ނަންތަކާއި ޓެކްނިކަލް ބަސްތައް ވަރުގަދަކުރެއެވެ.
- **އޮޕްޝަނަލް އަވަސް އިންޖީން:** `USE_FAST_ENGINE` ޑިފޯލްޓްކޮށް `False`؛ Colab T4 ގައި ފުރަތަމަ ކޮމްޕައިލޭޝަން ~2 މިނެޓު.
- **ޓައިމްސްޓޭމްޕް އަދި ސަބްޓައިޓަލް:** `subtitle` އިން SRT އުފައްދައެވެ؛ `none` އިން ވަގުތު ނިއްވާލައެވެ.
- **ދިގު ފައިލްތައް:** ދިގު އޯޑިއޯ އަދި ވީޑިއޯ ފައިލްތައް ޕްރޮސެސްކުރެއެވެ.
- **Google Drive ސަޕޯޓް:** ސީދާ އަޕްލޯޑްކުރޭ ނުވަތަ Google Drive އިން ކިޔާ؛ ZIP ފައިލް Drive ގައި ރައްކާކުރެވިދާނެއެވެ.
- **ގިނަ އައުޓްޕުޓްތައް:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest, ZIP.

## ބޭނުންކުރާނެ ގޮތް

1. **1. Settings** ގައި `INPUT_MODE` ޚިޔާރުކުރާށެވެ.
2. **Runtime → Run all** ޚިޔާރުކުރާށެވެ.
3. `INPUT_MODE = "upload"` ގައި **2. File selection / Google Drive mount** އިން ފައިލްތައް ޚިޔާރުކުރާށެވެ.
4. ނިމުމުން ZIP އޮޓޮމެޓިކުން ޑައުންލޯޑްވާނެއެވެ.

## އައުޓްޕުޓް ސްޓައިލް، ފޯކަސް މޯޑް އަދި ކަސްޓަމް ވޮކެބިއުލަރީ

- `OUTPUT_STYLE`: `intended` (ޑިފޯލްޓް) ސާފު ލިޔުން؛ `verbatim` ބުނި ގޮތަށް.
- `USE_FAST_ENGINE`: `True` ވުމުން `haas_asr.fast.accelerate(model)` ހުޅުވައެވެ (`False` ޑިފޯލްޓް).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: ސެކްޝަން 2 ގައި 0.5–60 ސިކުންތު އަޕްލޯޑްކުރަން ހުސްކޮށް ބަހައްޓާ ނުވަތަ MyDrive ޕާތް ލިޔޭ.
- `CUSTOM_VOCABULARY`: `Term=reading1,reading2; Term2=reading` ލިޔޭ (`=reading` އިޚްތިޔާރީ).

## ޓައިމްސްޓޭމްޕް މޯޑްތައް

- `none`: ވަގުތުގެ މައުލޫމާތެއް ނެތް.
- `subtitle`: ބައިތަކުގެ ގާތްގަނޑަކަށް ވަގުތާއެކު SRT.

## ޑީކޯޑަރު

Haas-ja-v1.5 ބޭނުންކުރަނީ TDT އެކަނި؛ CTC ނެތް.

## ދިގު ފައިލްތައް

`CHUNK_SECONDS` އިން ބައިތަކުގެ ދިގުމިން ކޮންޓްރޯލްކުރެއެވެ. ގިނަ ހާލަތްތަކުގައި ޑިފޯލްޓް ރަނގަޅެވެ.

## ގިނަ ބަސްތަކުގެ UI

ASR މޮޑެލްއަކީ **ޖަޕާނު ބަސް އެކަނި** ދެނެގަންނަ މޮޑެލްއެކެވެ. README އަދި Colab UI ގައި **183 އެކްޓިވް ISO 639 Set 1 ބަސް** (`sh` ނުލައި) ހިމެނެއެވެ.

އިނގިރޭސި (`en`) އަކީ މައި ތަރުޖަމާ މަސްދަރެވެ. ޖަޕާނު (`ja`) އަކީ ރިވިއުކުރެވިފައިވާ ތަރުޖަމާއެވެ، އަދި `README.md` ގެ ގޮތުގައި ބޭނުންކުރެވެއެވެ. އަނެއް 181 ބަސް ތަރުޖަމާކޮށްފައިވަނީ އިނގިރޭސިންނެވެ.

## ނޯޓްތައް

- GPU ނެތްނަމަ ނޯޓްބުކް ހުއްޓޭނެއެވެ.
- ފުރަތަމަ ފަހަރު NeMo އާއި ~1.29 GB މޮޑެލް ޑައުންލޯޑްވާނެއެވެ.
- ދިގު އޯޑިއޯ ބައިތަކަށް ބަހާލައިގެން ޕްރޮސެސްކުރެއެވެ.

## މައި މަސްދަރާއި އުފެއްދުން

ތަރުޖަމާ ކުރެވޭ canonical source ތައް:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` އަކީ މައި ސްނެޕްޝޮޓެވެ. ޖަޕާނު ބަލަހައްޓަނީ `locales/ja.json` ގައެވެ.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

ތަރުޖަމާ ބެލެހެއްޓުން އާންމު CI އާ ވަކިކޮށްފައިވެއެވެ.

## ލައިސަންސް

މި ރިޕޮޒިޓަރީ ވަނީ MIT ލައިސަންސްގެ ދަށުގައެވެ. Third Intelligence މޮޑެލް މިތަނުގައި އަލުން ބަހައެއް ނުލެއެވެ، އަދި އެ މޮޑެލް ވަނީ **Apache-2.0** ގެ ދަށުގައެވެ. އެހެން ޑިޕެންޑެންސީތަކުގައި އެތަކެތީގެ އަމިއްލަ ލައިސަންސް ދެމިއޮވެއެވެ.
