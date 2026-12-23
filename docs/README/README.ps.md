# Haas Japanese Colab

د Third Intelligence شرکت **Haas-ja-v1.5** په مرسته د جاپاني غږ او ویډیو متن ته اړولو لپاره Google Colab نوټ‌بوک.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_ps.ipynb)

## ځانګړتیاوې

- **وړیا:** د Google Colab په وړیا GPU چاپیریال کې کار کوي.
- **جاپاني ASR:** [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B پارامیټرونه) د شور پر وړاندې غوره مقاومت او نښې‌ایښودنې سره کاروي.
- **د وتنۍ سټایلونه:** د `intended` (اصلي) او `verbatim` ترمنځ بدل کړئ.
- **د تمرکز حالت:** د غږونو د ګډېدو پر مهال پر یوه ویونکي د تمرکز لپاره 0.5–60 ثانیې حواله کلیپ ورکړئ.
- **ځانګړی لغت‌لیک:** نومونه او تخنیکي اصطلاحات د اختیاري تلفظونو سره پیاوړي کړئ.
- **اختیاري چټک انجن:** `USE_FAST_ENGINE` په اصلي حالت کې `False` دی؛ د اوږدو یا ډله‌ییزو کارونو لپاره یې فعال کړئ (په Colab T4 کې لومړی کمپایل ~2 دقیقې).
- **د وخت نښې او فرعي سرلیکونه:** `subtitle` د برخو په اټکلي حدودو سره SRT جوړوي؛ `none` وخت بندوي.
- **د اوږدو فایلونو پروسس:** اوږده غږیز او ویډیویي فایلونه هم پروسس کوي.
- **د Google Drive ملاتړ:** مستقیم پورته کړئ یا له Google Drive څخه ولولئ؛ د وتنۍ ZIP په Drive کې خوندي کېدای شي.
- **څو وتنۍ:** TXT، Markdown، JSON، CSV، XLSX، SRT، manifest او ZIP.

## کارول

1. په **1. Settings** کې `INPUT_MODE` وټاکئ او د اړتیا په صورت کې نور تنظیمات سم کړئ.
2. **Runtime → Run all** وټاکئ.
3. د `INPUT_MODE = "upload"` سره په **2. File selection / Google Drive mount** کې فایلونه وټاکئ.
4. له پای ته رسېدو وروسته د وتنۍ ZIP په اتومات ډول ډاونلوډ کېږي.

## د وتنۍ سټایل، د تمرکز حالت او ځانګړی لغت‌لیک

- `OUTPUT_STYLE`: `intended` (اصلي) پاک او روان متن تولیدوي؛ `verbatim` کټ‌مټ لیکي.
- `USE_FAST_ENGINE`: کله چې `True` وي `haas_asr.fast.accelerate(model)` فعالوي (`False` اصلي).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: په 2 برخه کې د 0.5–60 ثانیو کلیپ پورته کولو لپاره تش پرېږدئ یا د MyDrive لاره (یا بشپړه لاره) ورکړئ.
- `CUSTOM_VOCABULARY`: `Term=reading1,reading2; Term2=reading` ولیکئ (لوستل معمولا په کانا کې؛ `=reading` اختیاري دی).

## د وخت نښو حالتونه

- `none`: د وخت هیڅ معلومات نشته.
- `subtitle`: د غږیزو برخو د اټکلي پیل/پای وختونو سره SRT (نه د کلمې په کچه).

## ډیکوډر

Haas-ja-v1.5 یوازې TDT کاروي؛ CTC شتون نه لري.

## اوږده فایلونه

`CHUNK_SECONDS` د اوږدو فایلونو لپاره د داخلي برخو موده کنټرولوي. په ډېرو حالاتو کې اصلي ارزښت سپارښتنه کېږي.

## سیمه‌ییز شوی کارن‌مخ

پخپله ASR ماډل **یوازې د جاپاني ژبې لپاره** دی. د README او Colab UI ژباړه د **ISO 639 Set 1 ټولې 183 فعالې ژبې** (پرته له منسوخ شوي `sh`) پوښي.

انګلیسي (`en`) د ژباړې اصلي سرچینه ده. جاپاني (`ja`) کتل شوې ژباړه ده او د اصلي `README.md` په توګه کاپي کېږي. پاتې 181 ژبې له انګلیسي څخه ژباړل شوې دي.

## یادښتونه

- که GPU شتون ونه لري نوټ‌بوک درېږي.
- لومړی ځل چلول NeMo او ماډل (~1.29 GB) ډاونلوډ کوي.
- اوږد غږ په داخلي برخو کې پروسس کېږي چې ممکن پر حدودو پېژندنه اغېزمنه کړي.

## اصلي سرچینه او تولید

د ژباړې اصلي سرچینې:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` همغږې شوې اصلي کاپي ده. جاپاني په `locales/ja.json` کې ساتل کېږي.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

د ژباړو ساتنه له عادي CI څخه بېله ده.

## جواز

دا زیرمه (repository) د MIT جواز لاندې ده. د Third Intelligence ماډل دلته بیا نه وېشل کېږي او د **Apache-2.0** تابع دی. د درېیمګړي اړتیاوې خپل جوازونه ساتي.
