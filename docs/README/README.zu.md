# Haas Japanese Colab

Incwadi yamanothi ye-Google Colab yokubhala umsindo nevidiyo yesiJapane nge-**Haas-ja-v1.5** ye-Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_zu.ipynb)

## Izici

- **Mahhala:** Isebenza ku-GPU runtime yamahhala ye-Google Colab.
- **I-ASR yesiJapane:** Isebenzisa [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters) enokumelana okuthuthukisiwe nomsindo nezimpawu zokuloba.
- **Izitayela zokuphuma:** Shintsha phakathi kwe-`intended` (okuzenzakalelayo) ne-`verbatim`.
- **Imodi yokugxila:** Nikeza isiqeshana sesibonelo (0.5–60 s) sesikhulumi esisodwa ukuze kugxilwe kuso lapho amazwi exubana.
- **Isilulumagama sangokwezifiso:** Qinisa amagama namagama obuchwepheshe ngezindlela zokufunda ongazikhetha.
- **Injini esheshayo ongayikhetha:** `USE_FAST_ENGINE` yi-`False` ngokuzenzakalelayo; yivule kumafayela amade noma amaningi (~imizuzu emi-2 ukuhlanganiswa kokuqala ku-Colab T4).
- **Izitembu zesikhathi nemibhalo engezansi:** `subtitle` ikhiqiza i-SRT ngemingcele elinganiselwe yezigaba; `none` ivala isikhathi.
- **Ukucubungula amafayela amade:** Isekela namafayela amade omsindo nevidiyo.
- **Ukusekelwa kwe-Google Drive:** Layisha ngqo noma ufunde ku-Google Drive; i-ZIP yokuphuma ingagcinwa ku-Drive.
- **Izinhlobo eziningi zokuphuma:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest ne-ZIP.

## Indlela yokusebenzisa

1. Khetha i-`INPUT_MODE` ku-**1. Settings** bese ulungisa ezinye izilungiselelo uma kudingeka.
2. Khetha **Runtime → Run all**.
3. Nge-`INPUT_MODE = "upload"`, khetha amafayela ku-**2. File selection / Google Drive mount**.
4. I-ZIP yokuphuma ilandwa ngokuzenzakalelayo ngemva kokuphela komsebenzi.

## Isitayela sokuphuma, imodi yokugxila nesilulumagama sangokwezifiso

- `OUTPUT_STYLE`: `intended` (okuzenzakalelayo) inika umbhalo ohlanzekile; `verbatim` ibhala igama negama.
- `USE_FAST_ENGINE`: uma kuyi-`True`, ivula `haas_asr.fast.accelerate(model)` (`False` ngokuzenzakalelayo).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: shiya kungenalutho ukuze ulayishe 0.5–60 s esigabeni 2 noma unikeze indlela ku-MyDrive (noma ephelele).
- `CUSTOM_VOCABULARY`: faka `Term=reading1,reading2; Term2=reading` (ukufunda kuvame ukuba nge-kana; `=reading` kungokuzikhethela).

## Izindlela zezitembu zesikhathi

- `none`: akukho lwazi lwesikhathi.
- `subtitle`: i-SRT enezikhathi ezilinganiselwe zokuqala/zokuphela kwezigaba (hhayi ezingeni legama).

## I-Decoder

I-Haas-ja-v1.5 isebenzisa i-TDT kuphela; i-CTC ayitholakali.

## Amafayela amade

`CHUNK_SECONDS` ilawula ubude bezingxenye zangaphakathi zamafayela amade. Inani elizenzakalelayo liyanconywa ezimweni eziningi.

## I-UI yezilimi eziningi

Imodeli ye-ASR ngokwayo **ingeyesiJapane kuphela**. Ukuhunyushwa kwe-README ne-Colab UI kufaka **zonke izilimi ezisebenzayo eziyi-183 ze-ISO 639 Set 1** (ngaphandle kwe-`sh`).

IsiNgisi (`en`) ngumthombo oyinhloko wokuhumusha. IsiJapane (`ja`) siyisihumusho esibuyekeziwe futhi sikopishwa njenge-`README.md`. Ezinye izilimi eziyi-181 zihunyushwe zisuka esiNgisini.

## Amanothi

- Incwadi yamanothi iyama uma ingekho i-GPU.
- Ukugijima kokuqala kulanda i-NeMo nemodeli (~1.29 GB).
- Umsindo omude ucutshungulwa ngeziqeshana ngaphakathi, okungathinta ukubonwa emingceleni.

## Umthombo oyinhloko nokukhiqiza

Imithombo eyinhloko engahunyushwa:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` yikhophi eyinhloko evunyelanisiwe. IsiJapane sigcinwa ku-`locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Ukugcinwa kokuhumusha kwehlukaniswe ne-CI evamile.

## Ilayisensi

Le nqolobane inelayisensi ye-MIT. Imodeli ye-Third Intelligence ayisabalaliswa kabusha lapha futhi ilawulwa yi-**Apache-2.0**. Ezinye izinto ezincike kuzo zigcina amalayisensi azo.
