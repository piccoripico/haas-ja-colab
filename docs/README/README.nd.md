# Haas Japanese Colab

Ibhuku le-Google Colab lokubhala umsindo levidiyo yesiJapan nge-**Haas-ja-v1.5** ye-Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_nd.ipynb)

## Izinto ezikhona

- **Mahhala:** Isebenza ku-GPU runtime yamahhala ye-Google Colab.
- **I-ASR yesiJapan:** Isebenzisa [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters).
- **Izitayela zokuphuma:** Khetha phakathi kwe-`intended` (okuzenzakalelayo) le-`verbatim`.
- **Imodi yokugxila:** Faka isiqeshana somsindo esifushane (0.5–60 s) somkhulumi oyedwa ukuze kugxilwe kuye kuphela.
- **Ulwazimagama olukhethekile:** Qinisa amagama lamagama obuchwepheshe.
- **Injini esheshayo (ongayikhetha):** `USE_FAST_ENGINE` yi-`False` ekuqaleni; ku-Colab T4 ukuhlanganiswa kokuqala ~imizuzu emi-2.
- **Izikhathi lemibhalo engezansi:** `subtitle` yakha i-SRT; `none` ivala izikhathi.
- **Amafayela amade:** Isekela amafayela amade omsindo levidiyo.
- **Usekelo lwe-Google Drive:** Layisha ngqo loba ubale ku-Google Drive; i-ZIP ingagcinwa ku-Drive.
- **Izinhlobo ezinengi:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest le-ZIP.

## Indlela yokusebenzisa

1. Khetha i-`INPUT_MODE` ku-**1. Settings**.
2. Khetha **Runtime → Run all**.
3. Nge-`INPUT_MODE = "upload"`, khetha amafayela ku-**2. File selection / Google Drive mount**.
4. I-ZIP izadawunilodwa ngokuzenzakalelayo ngemva komsebenzi.

## Isitayela sokuphuma, imodi yokugxila lolwazimagama

- `OUTPUT_STYLE`: `intended` (okuzenzakalelayo) umbhalo ohlanzekileyo; `verbatim` njengoba kukhulunyiwe.
- `USE_FAST_ENGINE`: uma kuyi-`True`, ivula `haas_asr.fast.accelerate(model)` (`False` ekuqaleni).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: shiya kungenalutho ukulayisha 0.5–60 s esigabeni 2, loba ufake indlela ku-MyDrive.
- `CUSTOM_VOCABULARY`: faka `Term=reading1,reading2; Term2=reading` (`=reading` ongakukhetha).

## Izindlela zezikhathi

- `none`: akukho lwazi lwesikhathi.
- `subtitle`: i-SRT lezikhathi zokuqala/zokuphela zeziqeshana.

## I-Decoder

I-Haas-ja-v1.5 isebenzisa i-TDT kuphela; i-CTC ayitholakali.

## Amafayela amade

`CHUNK_SECONDS` ilawula ubude beziqeshana phakathi. Inani elizenzakalelayo liyatuswa ezimweni ezinengi.

## I-UI yezilimi ezinengi

Imodeli ye-ASR **ingeyesiJapan kuphela**. Ukuhunyushwa kwe-README le-Colab UI kufaka **zonke izilimi ezingu-183 ze-ISO 639 Set 1** (`sh` ayikho).

IsiNgisi (`en`) ngumthombo wokuqala. IsiJapan (`ja`) yikuhumusha okuhlolweyo njalo kufakwa ku-`README.md`. Ezinye izilimi ezingu-181 zihunyushwe zisuka esiNgisini.

## Qaphela

- Ibhuku liyama uma kungekho GPU.
- Ukuqala kokuqala kudawuniloda i-NeMo lemodeli (~1.29 GB).
- Umsindo omude usebenza ngeziqeshana phakathi.

## Umthombo wokuqala lokwakha

Ama-canonical source ahunyutshwayo:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` ngumthombo; `locales/ja.json` yikuhumusha kwesiJapan okuhlolweyo.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Ukugcinwa kokuhumusha kwehlukanisiwe le-CI ejwayelekileyo.

## Ilayisensi

Leli qoqo (repository) lingaphansi kwelayisensi ye-MIT. Imodeli ye-Third Intelligence ayisabalaliswa lapha futhi ingaphansi kwe-**Apache-2.0**. Ezinye izinto ezincike kuzo zigcina amalayisensi azo.
