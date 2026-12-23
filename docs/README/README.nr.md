# Haas Japanese Colab

Incwadi ye-Google Colab yokutlola umsindo nevidiyo yesiJapan nge-**Haas-ja-v1.5** ye-Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_nr.ipynb)

## Izinto ezikhona

- **Simahla:** Isebenza ku-GPU runtime yesimahla ye-Google Colab.
- **I-ASR yesiJapan:** Isebenzisa [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters).
- **Iindlela zokuphuma:** Khetha phakathi kwe-`intended` (okujayelekileko) ne-`verbatim`.
- **Imodi yokudzimelela:** Faka isiqetjhana somsindo esifitjhani (0.5–60 s) somkhulumi oyedwa ukuze kudzimelelwe kuye kwaphela.
- **Isihlathululi-magama esikhethekileko:** Qinisa amabizo namagama wezobuchwepheshe.
- **Injini erhabako (ongayikhetha):** `USE_FAST_ENGINE` yi-`False` ekuthomeni; ku-Colab T4 ukuhlanganiswa kokuthoma ~imizuzu emi-2.
- **Iinkhathi nemitlolo:** `subtitle` yakha i-SRT; `none` ivala iinkhathi.
- **Amafayela amade:** Isekela amafayela amade womsindo nevidiyo.
- **Usekelo lwe-Google Drive:** Layitjha ngqo namkha ufunde ku-Google Drive; i-ZIP ingabekwa ku-Drive.
- **Iinhlobo ezinengi:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest ne-ZIP.

## Indlela yokusebenzisa

1. Khetha i-`INPUT_MODE` ku-**1. Settings**.
2. Khetha **Runtime → Run all**.
3. Nge-`INPUT_MODE = "upload"`, khetha amafayela ku-**2. File selection / Google Drive mount**.
4. I-ZIP izakudawunilodwa ngokuzenzakalelako ngemva komsebenzi.

## Indlela yokuphuma, imodi yokudzimelela nesihlathululi-magama

- `OUTPUT_STYLE`: `intended` (okujayelekileko) umtlolo ohlwengileko; `verbatim` njengombana kukhulunyiwe.
- `USE_FAST_ENGINE`: nangabe kuyi-`True`, ivula `haas_asr.fast.accelerate(model)` (`False` ekuthomeni).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: tjhida kunganamthwalo ukulayitjha 0.5–60 s esigabeni 2, namkha ufake indlela ku-MyDrive.
- `CUSTOM_VOCABULARY`: faka `Term=reading1,reading2; Term2=reading` (`=reading` ongakukhetha).

## Iindlela zeenkhathi

- `none`: akunalwazi lwesikhathi.
- `subtitle`: i-SRT neenkhathi zokuthoma/zokuphela zeengcenye.

## I-Decoder

I-Haas-ja-v1.5 isebenzisa i-TDT kwaphela; i-CTC ayitholakali.

## Amafayela amade

`CHUNK_SECONDS` ilawula ubude beengcenye ngaphakathi. Inani elijayelekileko liyakhuthazwa eenkhathini ezinengi.

## I-UI yamalimi amanengi

Imodeli ye-ASR **ingeyesiJapan kwaphela**. Ukutjhugululwa kwe-README ne-Colab UI kufaka **woke amalimi ayi-183 we-ISO 639 Set 1** (`sh` ayikho).

IsiNgisi (`en`) mthombo wokuthoma. IsiJapan (`ja`) sitjhugululo esihlolweko begodu sifakwa ku-`README.md`. Amanye amalimi ayi-181 atjhugululwe asuka esiNgisini.

## Yelela

- Incwadi iyajama nangabe akunayo i-GPU.
- Ukuthoma kokuthoma kudawuniloda i-NeMo nemodeli (~1.29 GB).
- Umsindo omude usebenza ngeengcenye ngaphakathi.

## Umthombo wokuthoma nokwakha

Ama-canonical source atjhugululekako:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` mthombo; `locales/ja.json` sitjhugululo sesiJapan esihlolweko.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Ukugcinwa kokutjhugulula kuhlukaniswe ne-CI ejayelekileko.

## Ilayisensi

Indawo yokubeka le ingaphasi kwelayisensi ye-MIT. Imodeli ye-Third Intelligence ayisatjalaliswa godu lapha begodu ingaphasi kwe-**Apache-2.0**. Ezinye iingcenye zigcina amalayisensi wazo.
