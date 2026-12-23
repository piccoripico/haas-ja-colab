# Haas Japanese Colab

Incwadzi ye-Google Colab yekubhala umsindo nevidiyo yesiJapan nge-**Haas-ja-v1.5** ye-Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_ss.ipynb)

## Tintfo letikhona

- **Mahhala:** Isebenta ku-GPU runtime yamahhala ye-Google Colab.
- **I-ASR yesiJapan:** Isebentisa [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters).
- **Titayela tekuphuma:** Khetsa emkhatsini we-`intended` (lokujwayelekile) ne-`verbatim`.
- **Imodi yekudzimelela:** Faka sicetjana somsindo (0.5–60 s) semkhulumi munye kute kudzimelelwe kuye kuphela.
- **Silulumagama lesikhetsekile:** Cinisa emabito nemagama etebuchwepheshe.
- **Injini lesheshako (longayikhetsa):** `USE_FAST_ENGINE` yi-`False` ekucaleni; ku-Colab T4 kuhlanganiswa kwekucala ~imizuzu lemi-2.
- **Tikhatsi nemibhalo:** `subtitle` yakha i-SRT; `none` ivala tikhatsi.
- **Emafayela lamadze:** Isekela emafayela lamadze emsindo nevidiyo.
- **Lusekelo lwe-Google Drive:** Layisha ngco nome ufundze ku-Google Drive; i-ZIP ingagcinwa ku-Drive.
- **Tintfo letinyenti tekuphuma:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest ne-ZIP.

## Indlela yekusebentisa

1. Khetsa i-`INPUT_MODE` ku-**1. Settings**.
2. Khetsa **Runtime → Run all**.
3. Nge-`INPUT_MODE = "upload"`, khetsa emafayela ku-**2. File selection / Google Drive mount**.
4. I-ZIP itawudawunilodwa ngekwalo ngemuva kwemsebenti.

## Sitayela sekuphuma, imodi yekudzimelela nesilulumagama

- `OUTPUT_STYLE`: `intended` (lokujwayelekile) umbhalo lohlantekile; `verbatim` njengoba kukhulunyiwe.
- `USE_FAST_ENGINE`: uma kuyi-`True`, ivula `haas_asr.fast.accelerate(model)` (`False` ekucaleni).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: shiya kungenalutfo kulayisha 0.5–60 s esigabeni 2, nome ufake indlela ku-MyDrive.
- `CUSTOM_VOCABULARY`: faka `Term=reading1,reading2; Term2=reading` (`=reading` longakukhetsa).

## Tindlela tetikhatsi

- `none`: kute lwati lwesikhatsi.
- `subtitle`: i-SRT netikhatsi tekucala/tekuphela tetincenye.

## I-Decoder

I-Haas-ja-v1.5 isebentisa i-TDT kuphela; i-CTC ayitfolakali.

## Emafayela lamadze

`CHUNK_SECONDS` ilawula budze betincenye ngekhatsi. Linani lelijwayelekile liyatuswa etimeni letinyenti.

## I-UI yetilwimi letinyenti

Imodeli ye-ASR **ingeyesiJapan kuphela**. Kuhunyushwa kwe-README ne-Colab UI kufaka **tonkhe tilwimi letingu-183 te-ISO 639 Set 1** (`sh` ayikho).

SiNgisi (`en`) ngumtfombo wekucala. SiJapan (`ja`) kuhumusha lokuhloliwe futsi kufakwa ku-`README.md`. Letinye tilwimi letingu-181 tihunyushwe tisuka esiNgisini.

## Caphela

- Incwadzi iyama uma kungekho GPU.
- Kucala kwekucala kudawuniloda i-NeMo nemodeli (~1.29 GB).
- Umsindo lomdze usebenta ngetincenye ngekhatsi.

## Umtfombo wekucala nekwakha

Imitfombo leyinhloko lengahunyushwa:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` ngumtfombo; `locales/ja.json` kuhumusha kwesiJapan lokuhloliwe.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Kugcinwa kwekuhumusha kwehlukanisiwe ne-CI lejwayelekile.

## Lulayisensi

Lendzawo yekugcina ingaphansi kwelayisensi ye-MIT. Imodeli ye-Third Intelligence ayisabalaliswa lapha futsi ingaphansi kwe-**Apache-2.0**. Letinye tintfo letincike kuto tigcina emalayisensi ato.
