# Haas Japanese Colab

Incwadi yamanqaku ye-Google Colab yokubhala umsindo nevidiyo yesiJapan nge-**Haas-ja-v1.5** ye-Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_xh.ipynb)

## Iimpawu

- **Simahla:** Isebenza kwi-GPU runtime yasimahla ye-Google Colab.
- **I-ASR yesiJapan:** Isebenzisa [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters) enokumelana okuphuculweyo nengxolo neziphumlisi.
- **Izimbo zokuphuma:** Tshintsha phakathi kwe-`intended` (emiselweyo) kunye ne-`verbatim`.
- **Imowudi yokugxila:** Nika isiqwengana somzekelo (0.5–60 s) sesithethi esinye ukuze kugxilwe kuso xa amazwi edibana.
- **Isigama esikhethekileyo:** Qinisa amagama namagama obuchwepheshe ngeendlela zokufunda ongazikhetha.
- **Injini ekhawulezayo (ongayikhetha):** `USE_FAST_ENGINE` yi-`False` ekuqaleni; yivule kwiifayile ezinde okanye ezininzi (~imizuzu emi-2 ukuhlanganiswa kokuqala kwi-Colab T4).
- **Izikhathi nezihlokwana:** `subtitle` ivelisa i-SRT ngemida eqikelelwayo yeziqwenga; `none` icima ixesha.
- **Iifayile ezinde:** Ixhasa neefayile ezinde zomsindo nevidiyo.
- **Inkxaso ye-Google Drive:** Layisha ngqo okanye ufunde kwi-Google Drive; i-ZIP ingagcinwa kwi-Drive.
- **Iziphumo ezininzi:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest kunye ne-ZIP.

## Indlela yokusebenzisa

1. Khetha i-`INPUT_MODE` kwi-**1. Settings** uze uhlengahlengise ezinye iisetingi ukuba kuyimfuneko.
2. Khetha **Runtime → Run all**.
3. Nge-`INPUT_MODE = "upload"`, khetha iifayile kwi-**2. File selection / Google Drive mount**.
4. I-ZIP iya kukhutshelwa ngokuzenzekelayo emva kokuba umsebenzi ugqityiwe.

## Isimbo sokuphuma, imowudi yokugxila nesigama esikhethekileyo

- `OUTPUT_STYLE`: `intended` (emiselweyo) inika umbhalo ococekileyo; `verbatim` ibhala igama negama.
- `USE_FAST_ENGINE`: xa iyi-`True`, ivula `haas_asr.fast.accelerate(model)` (`False` ekuqaleni).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: shiya kungenanto ukulayisha 0.5–60 s kwicandelo 2 okanye nika indlela kwi-MyDrive (okanye epheleleyo).
- `CUSTOM_VOCABULARY`: faka `Term=reading1,reading2; Term2=reading` (ukufunda kudla ngokuba nge-kana; `=reading` ayimfuneko).

## Iimowudi zezikhathi

- `none`: akukho lwazi lwexesha.
- `subtitle`: i-SRT enamaxesha aqikelelwayo okuqala/okuphela kweziqwenga (hayi kwigama ngalinye).

## I-Decoder

I-Haas-ja-v1.5 isebenzisa i-TDT kuphela; i-CTC ayifumaneki.

## Iifayile ezinde

`CHUNK_SECONDS` ilawula ubude beziqwenga ngaphakathi kwiifayile ezinde. Ixabiso elimiselweyo liyacetyiswa kwiimeko ezininzi.

## I-UI yeelwimi ezininzi

Imodeli ye-ASR ngokwayo **yeyesiJapan kuphela**. Ukuguqulelwa kwe-README ne-Colab UI kuquka **zonke iilwimi ezisebenzayo ezili-183 ze-ISO 639 Set 1** (ngaphandle kwe-`sh`).

IsiNgesi (`en`) ngumthombo osisiseko woguqulelo. IsiJapan (`ja`) luguqulelo oluphononongiweyo kwaye lukopishelwa njenge-`README.md`. Ezinye iilwimi ezili-181 ziguqulelwe zisuka esiNgesini.

## Amanqaku

- Incwadi yamanqaku iyama ukuba akukho GPU.
- Ukuqala kokuqala kukhuphela i-NeMo nemodeli (~1.29 GB).
- Umsindo omde usebenza ngeziqwenga ngaphakathi, nto leyo enokuchaphazela ukuqondwa kwimida.

## Umthombo osisiseko nokuvelisa

Imithombo esisiseko enokuguqulelwa:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` yikopi esisiseko. IsiJapan sigcinwa kwi-`locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Ukugcinwa koguqulelo kwahlulwe kwi-CI eqhelekileyo.

## Ilayisensi

Olu vimba luphantsi kweLayisensi ye-MIT. Imodeli ye-Third Intelligence ayiphindi isasazwe apha kwaye ilawulwa yi-**Apache-2.0**. Ezinye izinto ezixhomekeke kuzo zigcina iilayisensi zazo.
