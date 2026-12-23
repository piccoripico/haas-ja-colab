# Haas Japanese Colab

Leabhar-nòtaichean Google Colab airson fuaim is bhidio Seapanais a thar-sgrìobhadh le **Haas-ja-v1.5** bho Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_gd.ipynb)

## Feartan

- **An-asgaidh:** Ruithidh e air GPU an-asgaidh Google Colab.
- **ASR Seapanais:** Cleachdaidh e [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B paramadairean) le dìon nas fheàrr an aghaidh fuaim agus puingeachadh.
- **Stoidhlichean toraidh:** Atharraich eadar `intended` (bun-roghainn) agus `verbatim`.
- **Modh fòcais:** Cuir criomag iomraidh 0.5–60 s de dh'aon neach-labhairt ris airson fòcas a chur air.
- **Briathrachas gnàthaichte:** Neartaich ainmean is teirmean teicnigeach le leughaidhean roghainneil.
- **Einnsean luath roghainneil:** Tha `USE_FAST_ENGINE` na `False` a ghnàth; cuir an comas airson obair fhada no baidsean (~2 mhionaid don chiad chur ri chèile air Colab T4).
- **Stampaichean-ama is fo-thiotalan:** Cruthaichidh `subtitle` SRT le crìochan garbh earrannan; cuiridh `none` ùine dheth.
- **Faidhlichean fada:** Giullachdaidh e faidhlichean fada fuaime is bhidio cuideachd.
- **Taic Google Drive:** Luchdaich suas gu dìreach no leugh bho Google Drive; faodar an ZIP a shàbhaladh air Drive.
- **Ioma-thoraidhean:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest agus ZIP.

## Cleachdadh

1. Tagh `INPUT_MODE` ann an **1. Settings** agus atharraich roghainnean eile ma tha feum air.
2. Tagh **Runtime → Run all**.
3. Le `INPUT_MODE = "upload"`, tagh faidhlichean ann an **2. File selection / Google Drive mount**.
4. Thèid an ZIP toraidh a luchdachadh a-nuas gu fèin-obrachail.

## Stoidhle toraidh, modh fòcais agus briathrachas gnàthaichte

- `OUTPUT_STYLE`: Bheir `intended` (bun-roghainn) teacsa glan; tar-sgrìobhaidh `verbatim` a h-uile càil facal air an fhacal.
- `USE_FAST_ENGINE`: cuiridh e `haas_asr.fast.accelerate(model)` an comas nuair a tha e `True` (`False` a ghnàth).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: fàg bàn airson 0.5–60 s a luchdachadh suas ann an earrann 2 no cuir slighe fo MyDrive (no slighe iomlan) a-steach.
- `CUSTOM_VOCABULARY`: cuir a-steach `Term=reading1,reading2; Term2=reading` (leughaidhean mar as trice ann an kana; faodar `=reading` fhàgail às).

## Modhan stampa-ama

- `none`: gun fhiosrachadh ùine.
- `subtitle`: SRT le amannan tòiseachaidh/crìochnachaidh garbh earrannan.

## Dì-chòdaichear

Cha chleachd Haas-ja-v1.5 ach TDT; chan eil CTC ri fhaighinn.

## Faidhlichean fada

Stiùiridh `CHUNK_SECONDS` fad nan earrannan a-staigh airson faidhlichean fada. Thathar a' moladh a' bhun-roghainn sa mhòr-chuid.

## Eadar-aghaidh ionadail

Tha am modail ASR fhèin **airson Seapanais a-mhàin**. Còmhdaichidh ionadailachadh README agus Colab UI gach **183 cànan gnìomhach ISO 639 Set 1** (`sh` air fhàgail a-mach).

Is e Beurla (`en`) am prìomh thùs eadar-theangachaidh. Tha Seapanais (`ja`) na h-eadar-theangachadh ath-sgrùdaichte agus air a chopaigeadh mar `README.md`. Tha na 181 cànanan eile air an eadar-theangachadh bhon Bheurla.

## Nòtaichean

- Stadaidh an leabhar-nòtaichean mura bheil GPU ann.
- Luchdaichidh a' chiad ruith NeMo agus am modail (~1.29 GB) a-nuas.
- Thèid fuaim fhada a ghiullachd ann an earrannan a-staigh.

## Prìomh thùs agus gineadh

Tùsan canonical a ghabhas eadar-theangachadh:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

Is e `locales/en.json` an lethbhreac canònach. Tha Seapanais air a cumail ann an `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Tha cumail suas eadar-theangachaidhean air leth bho CI àbhaisteach.

## Ceadachas

Tha an stòr-dàta seo fo cheadachas MIT. Cha tèid modail Third Intelligence ath-sgaoileadh an seo agus tha e fo **Apache-2.0**. Bidh na ceadachasan aca fhèin aig eisimeileachdan treas-phàrtaidh.
