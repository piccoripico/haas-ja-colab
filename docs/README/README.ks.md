# Haas Japanese Colab

Third Intelligence کِس **Haas-ja-v1.5** سٟتؠ جاپانی آڈیو تہٕ ویڈیو تحریرس منٛز تبدیٖل کرنہٕ خٲطرٕ Google Colab نوٹ بُک۔

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_ks.ipynb)

## خصوصیات

- **مُفت:** Google Colab کِس مُفت GPU رن ٹایمس پیٹھ کٲم کران چھُ۔
- **جاپانی ASR:** بہتر شور برداشت تہٕ رموزِ اوقاف سٟتؠ [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B پیرامیٹر) اِستعمال کران چھُ۔
- **آؤٹ پُٹ انداز:** `intended` (ڈیفالٹ) تہٕ `verbatim` درمیان تبدیٖل کٔرِو۔
- **فوکس موڈ:** آوازہٕ مِلنہٕ وزِ اکس مقرر پیٹھ توجہ مرکوز کرنہٕ خٲطرٕ 0.5–60 سیکنڈ کلپ دِیِو۔
- **کسٹم لغت:** ناون تہٕ تکنیکی اصطلاحن ہٕنٛز پَزناون مضبوط بناوِو۔
- **اختیاری تیز انجن:** `USE_FAST_ENGINE` ڈیفالٹ پٲٹھؠ `False` چھُ؛ زیٖٹھن یا بیچ کامین خٲطرٕ فعال کٔرِو (Colab T4 پیٹھ گۄڈنُک کمپائلیشن ~2 منٹ)۔
- **ٹائم اسٹیمپ تہٕ سب ٹائٹل:** `subtitle` حصن ہٕنٛدؠن اندازن حدودن سٟتؠ SRT بناوان چھُ؛ `none` وقت بند کران چھُ۔
- **زیٖٹھہٕ فایلہٕ:** زیٖٹھہٕ آڈیو تہٕ ویڈیو فایلہٕ تہِ پروسس گٔژھِتھ ہیکن۔
- **Google Drive مدد:** سِدھے اپ لوڈ کٔرِو یا Google Drive پؠٹھہٕ پٔرِو؛ آؤٹ پُٹ ZIP ہیکہِ Drive منٛز محفوظ گٔژھِتھ۔
- **متعدد آؤٹ پُٹ:** TXT، Markdown، JSON، CSV، XLSX، SRT، manifest تہٕ ZIP۔

## اِستعمال کرنُک طریقہٕ

1. **1. Settings** منٛز `INPUT_MODE` ژٲرِو تہٕ ضرورت مطٲبق باقٕے ترتیبات بدلٲوِو۔
2. **Runtime → Run all** ژٲرِو۔
3. `INPUT_MODE = "upload"` سٟتؠ **2. File selection / Google Drive mount** منٛز فایلہٕ ژٲرِو۔
4. پروسس مکمل گژھنہٕ پتہٕ ZIP خودکار پٲٹھؠ ڈاؤن لوڈ گژھان چھُ۔

## آؤٹ پُٹ انداز، فوکس موڈ تہٕ کسٹم لغت

- `OUTPUT_STYLE`: `intended` (ڈیفالٹ) صاف متن دِوان چھُ؛ `verbatim` لفظ بہ لفظ لکھان چھُ۔
- `USE_FAST_ENGINE`: `True` آسنہٕ صورتس منٛز `haas_asr.fast.accelerate(model)` فعال کران چھُ (ڈیفالٹ `False`)۔
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: سیکشن 2 منٛز 0.5–60 سیکنڈ کلپ اپ لوڈ کرنہٕ خٲطرٕ خٲلی تھاوِو یا MyDrive پاتھ (یا مکمل پاتھ) دِیِو۔
- `CUSTOM_VOCABULARY`: `Term=reading1,reading2; Term2=reading` درج کٔرِو (`=reading` اختیاری)۔

## ٹائم اسٹیمپ موڈ

- `none`: وقتٕچ کانہہ معلومات نہٕ۔
- `subtitle`: آڈیو حصن ہٕنٛدؠن اندازن شروعات/اختتام وقتن سٟتؠ SRT۔

## ڈیکوڈر

Haas-ja-v1.5 صرف TDT اِستعمال کران چھُ؛ CTC دستیاب چھُنہٕ۔

## زیٖٹھہٕ فایلہٕ

`CHUNK_SECONDS` زیٖٹھن فایلن خٲطرٕ اندرونی حصن ہُنٛد دورانیہ کنٹرول کران چھُ۔ زیادہ تر معاملن منٛز ڈیفالٹ قدر موزوٗں چھُ۔

## مقامی بناونہٕ آمت UI

ASR ماڈل **صرف جاپانی زبانہِ خٲطرٕ** چھُ۔ README تہٕ Colab UI ترجمہٕ **183 فعال ISO 639 Set 1 زبانن** (`sh` بغیر) پؠٹھ مشتمل چھُ۔

انگریزی (`en`) بنیادی ترجمہٕ ماخذ چھُ۔ جاپانی (`ja`) جائزہ نِونہٕ آمت ترجمہٕ چھُ تہٕ `README.md` طور کاپی گژھان چھُ۔ باقٕے 181 زبانہٕ انگریزی پؠٹھہٕ ترجمہٕ کرنہٕ آیہِ چھِ۔

## نوٹس

- GPU نہٕ آسنہٕ صورتس منٛز نوٹ بُک رُکان چھُ۔
- گۄڈنِکہِ لٹہِ NeMo تہٕ ماڈل (~1.29 GB) ڈاؤن لوڈ گژھان چھُ۔
- زیوٗٹھ آڈیو اندرونی حصن منٛز پروسس گژھان چھُ۔

## بنیادی ماخذ تہٕ تیاری

ترجمہٕ کٔرِتھ ہٮ۪کن وٲلۍ canonical source:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` ہم آہنگ بنیادی کاپی چھُ۔ جاپانی `locales/ja.json` منٛز محفوظ چھُ۔

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

ترجمہٕ دیکھ بھال عام CI پؠٹھہٕ الگ چھُ۔

## لائسنس

یہِ ریپوزٹری چھِ MIT لائسنسس تحت۔ Third Intelligence ماڈل چھُ نہٕ ییتہِ دُبارٕ تقسیم کرنہٕ یِوان تہٕ یہِ چھُ **Apache-2.0** تحت۔ باقی انحصارن ہٕنٛدؠ پنٕنؠ لائسنس چھِ۔
