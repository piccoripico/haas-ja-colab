# Haas Japanese Colab

دفترچه Google Colab برای پیاده‌سازی صوت و ویدیوی ژاپنی با مدل **Haas-ja-v1.5** شرکت Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_fa.ipynb)

## ویژگی‌ها

- **رایگان:** روی محیط اجرای GPU رایگان Google Colab کار می‌کند.
- **بازشناسی گفتار ژاپنی (ASR):** از [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B پارامتر) با مقاومت بهبودیافته در برابر نویز و نشانه‌گذاری دقیق‌تر استفاده می‌کند.
- **سبک‌های خروجی:** جابه‌جایی بین `intended` (پیش‌فرض) و `verbatim`.
- **حالت تمرکز:** ارائه کلیپ مرجع 0.5–60 ثانیه‌ای از یک گوینده برای تمرکز بر او هنگام هم‌پوشانی صداها.
- **واژگان سفارشی:** تقویت اسامی و اصطلاحات تخصصی با تلفظ‌های اختیاری.
- **موتور سریع اختیاری:** `USE_FAST_ENGINE` به‌طور پیش‌فرض `False` است؛ برای کارهای طولانی یا دسته‌ای فعال کنید (~2 دقیقه برای اولین کامپایل روی Colab T4).
- **برچسب‌های زمانی و زیرنویس:** `subtitle` فایل SRT را با مرزهای تقریبی قطعات تولید می‌کند؛ `none` زمان‌بندی را غیرفعال می‌کند.
- **پردازش فایل‌های طولانی:** فایل‌های صوتی و ویدیویی طولانی نیز پشتیبانی می‌شوند.
- **پشتیبانی از Google Drive:** بارگذاری مستقیم یا خواندن از Google Drive؛ فایل ZIP خروجی را می‌توان در Drive ذخیره کرد.
- **خروجی‌های متعدد:** TXT، Markdown، JSON، CSV، XLSX، SRT، manifest و ZIP.

## نحوه استفاده

1. `INPUT_MODE` را در **1. Settings** انتخاب کرده و سایر تنظیمات را در صورت نیاز تغییر دهید.
2. **Runtime → Run all** را انتخاب کنید.
3. با `INPUT_MODE = "upload"` فایل‌ها را در **2. File selection / Google Drive mount** انتخاب کنید.
4. فایل ZIP خروجی پس از پایان به‌طور خودکار دانلود می‌شود.

## سبک خروجی، حالت تمرکز و واژگان سفارشی

- `OUTPUT_STYLE`: حالت `intended` (پیش‌فرض) متن تمیز و بدون کلمات پُرکننده تولید می‌کند؛ `verbatim` همه‌چیز را دقیقاً همان‌طور که گفته شده می‌نویسد.
- `USE_FAST_ENGINE`: در صورت `True` بودن، `haas_asr.fast.accelerate(model)` را فعال می‌کند (پیش‌فرض `False`).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: برای بارگذاری کلیپ 0.5–60 ثانیه‌ای در بخش 2 خالی بگذارید یا مسیری در MyDrive (یا مسیر مطلق) بدهید.
- `CUSTOM_VOCABULARY`: به‌صورت `Term=reading1,reading2; Term2=reading` وارد کنید (تلفظ‌ها معمولاً به کانا هستند؛ `=reading` اختیاری است).

## حالت‌های برچسب زمانی

- `none`: بدون اطلاعات زمان‌بندی.
- `subtitle`: فایل SRT با زمان‌های تقریبی شروع و پایان قطعات (نه هم‌ترازی در سطح کلمه).

## دیکودر

Haas-ja-v1.5 فقط از TDT استفاده می‌کند؛ CTC در دسترس نیست.

## فایل‌های طولانی

`CHUNK_SECONDS` مدت‌زمان قطعات داخلی را برای فایل‌های طولانی کنترل می‌کند. در بیشتر موارد مقدار پیش‌فرض توصیه می‌شود.

## رابط کاربری بومی‌سازی‌شده

خود مدل ASR **فقط برای زبان ژاپنی** است. بومی‌سازی README و رابط کاربری Colab شامل همه **183 زبان فعال ISO 639 Set 1** (به‌جز `sh` منسوخ) است.

انگلیسی (`en`) منبع اصلی ترجمه است. ژاپنی (`ja`) ترجمه بازبینی‌شده است و به‌عنوان `README.md` اصلی کپی می‌شود. 181 زبان دیگر از انگلیسی ترجمه شده‌اند.

## نکات

- اگر GPU در دسترس نباشد دفترچه متوقف می‌شود.
- اولین اجرا NeMo و مدل (~1.29 GB) را دانلود می‌کند.
- صدای طولانی در قطعات داخلی پردازش می‌شود که ممکن است روی مرزها بر تشخیص اثر بگذارد.

## منبع اصلی و تولید

منابع اصلی قابل ترجمه:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` نسخه همگام‌سازی‌شده اصلی است. زبان ژاپنی در `locales/ja.json` نگهداری می‌شود.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

نگهداری ترجمه‌ها از CI عادی جدا است.

## مجوز

این مخزن تحت مجوز MIT منتشر شده است. مدل Third Intelligence در اینجا بازتوزیع نمی‌شود و تحت مجوز **Apache-2.0** قرار دارد. وابستگی‌های شخص ثالث مجوزهای خود را حفظ می‌کنند.
