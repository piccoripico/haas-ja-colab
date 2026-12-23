# Haas Japanese Colab

Llyfr nodiadau Google Colab i drawsgrifio sain a fideo Siapanaeg gyda **Haas-ja-v1.5** gan Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_cy.ipynb)

## Nodweddion

- **Am ddim:** Yn rhedeg ar amser rhedeg GPU am ddim Google Colab.
- **ASR Siapanaeg:** Yn defnyddio [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B o baramedrau) gyda gwell gwydnwch yn erbyn sŵn ac atalnodi.
- **Arddulliau allbwn:** Newidiwch rhwng `intended` (rhagosodiad) a `verbatim`.
- **Modd ffocws:** Rhowch glip cyfeirio 0.5–60 eiliad o un siaradwr i ganolbwyntio arno pan fydd lleisiau'n gorgyffwrdd.
- **Geirfa bersonol:** Hybu enwau a thermau technegol gyda darlleniadau dewisol.
- **Peiriant cyflym dewisol:** Mae `USE_FAST_ENGINE` yn `False` yn ddiofyn; galluogwch ar gyfer rhediadau hir neu swp (~2 funud ar gyfer y crynhoad cyntaf ar Colab T4).
- **Stampiau amser ac isdeitlau:** Mae `subtitle` yn cynhyrchu SRT gyda stampiau amser bras ar ffiniau darnau; mae `none` yn analluogi amseru.
- **Prosesu ffeiliau hir:** Gellir prosesu ffeiliau sain a fideo hir hefyd.
- **Cefnogaeth Google Drive:** Uwchlwythwch yn uniongyrchol neu ddarllenwch o Google Drive; gellir cadw'r ZIP allbwn i Drive.
- **Allbynnau lluosog:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest a ZIP.

## Defnydd

1. Dewiswch `INPUT_MODE` yn **1. Settings** ac addaswch osodiadau eraill os oes angen.
2. Dewiswch **Runtime → Run all**.
3. Gyda `INPUT_MODE = "upload"`, dewiswch ffeiliau yn **2. File selection / Google Drive mount**.
4. Lawrlwythir y ZIP allbwn yn awtomatig ar ôl prosesu.

## Arddull allbwn, modd ffocws a geirfa bersonol

- `OUTPUT_STYLE`: Mae `intended` (rhagosodiad) yn cynhyrchu testun glân; mae `verbatim` yn trawsgrifio popeth fel y'i dywedwyd.
- `USE_FAST_ENGINE`: yn galluogi `haas_asr.fast.accelerate(model)` pan yw'n `True` (`False` yn ddiofyn).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: gadewch yn wag i uwchlwytho clip 0.5–60 eiliad yn adran 2 neu rhowch lwybr o dan MyDrive (neu lwybr absoliwt).
- `CUSTOM_VOCABULARY`: rhowch `Term=reading1,reading2; Term2=reading` (darlleniadau fel arfer mewn kana; gellir hepgor `=reading`).

## Moddau stamp amser

- `none`: dim gwybodaeth amseru.
- `subtitle`: SRT gydag amseroedd cychwyn/gorffen bras y darnau (nid aliniad ar lefel gair).

## Datgodiwr

Mae Haas-ja-v1.5 yn defnyddio TDT yn unig; nid yw CTC ar gael.

## Ffeiliau hir

Mae `CHUNK_SECONDS` yn rheoli hyd y darnau mewnol ar gyfer ffeiliau hir. Argymhellir y rhagosodiad yn y rhan fwyaf o achosion.

## Rhyngwyneb wedi'i leoleiddio

Mae'r model ASR ei hun ar gyfer **Siapanaeg yn unig**. Mae lleoleiddio README a rhyngwyneb Colab yn cynnwys pob un o'r **183 iaith weithredol yn ISO 639 Set 1** (heb `sh`).

Saesneg (`en`) yw'r ffynhonnell gyfieithu ganonaidd. Mae Siapanaeg (`ja`) yn gyfieithiad wedi'i adolygu ac wedi'i gopïo fel `README.md`. Cyfieithir y 181 iaith arall o'r Saesneg.

## Nodiadau

- Mae'r llyfr nodiadau'n stopio os nad oes GPU ar gael.
- Mae'r rhediad cyntaf yn lawrlwytho NeMo a'r model (~1.29 GB).
- Prosesir sain hir mewn darnau mewnol, felly gall adnabod gael ei effeithio ar ffiniau darnau.

## Ffynhonnell ganonaidd a chynhyrchu

Ffynonellau cyfieithadwy canonaidd:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` yw'r ciplun canonaidd. Cynhelir Siapanaeg yn `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Mae cynnal cyfieithiadau ar wahân i CI arferol.

## Trwydded

Mae'r ystorfa hon wedi'i thrwyddedu o dan Drwydded MIT. Nid yw model Third Intelligence yn cael ei ailddosbarthu yma ac mae o dan **Apache-2.0**. Mae dibyniaethau trydydd parti yn cadw eu trwyddedau eu hunain.
