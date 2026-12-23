# Haas Japanese Colab

Third Intelligence کے **Haas-ja-v1.5** کے ساتھ جاپانی آڈیو اور ویڈیو کو ٹرانسکرائب کرنے کے لیے Google Colab نوٹ بُک۔

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_ur.ipynb)

## خصوصیات

- **مفت:** Google Colab کے مفت GPU رن ٹائم پر چلتی ہے۔
- **جاپانی ASR:** بہتر شور برداشت اور رموزِ اوقاف کے ساتھ [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B پیرامیٹرز) استعمال کرتی ہے۔
- **آؤٹ پٹ انداز:** `intended` (ڈیفالٹ) اور `verbatim` کے درمیان تبدیل کریں۔
- **فوکس موڈ:** آوازیں ملنے پر ایک مقرر پر توجہ مرکوز کرنے کے لیے 0.5–60 سیکنڈ کا حوالہ کلپ دیں۔
- **کسٹم لغت:** اختیاری تلفظ کے ساتھ ناموں اور تکنیکی اصطلاحات کی شناخت بہتر بنائیں۔
- **اختیاری تیز انجن:** `USE_FAST_ENGINE` ڈیفالٹ طور پر `False` ہے؛ طویل یا بیچ کاموں کے لیے فعال کریں (Colab T4 پر پہلی کمپائلیشن ~2 منٹ)۔
- **ٹائم اسٹیمپ اور سب ٹائٹلز:** `subtitle` حصوں کی اندازاً حدود کے ساتھ SRT بناتا ہے؛ `none` وقت بند کر دیتا ہے۔
- **طویل فائلوں کی پروسسنگ:** طویل آڈیو اور ویڈیو فائلیں بھی پروسس کر سکتی ہے۔
- **Google Drive سپورٹ:** براہِ راست اپ لوڈ کریں یا Google Drive سے پڑھیں؛ آؤٹ پٹ ZIP کو Drive میں محفوظ کیا جا سکتا ہے۔
- **متعدد آؤٹ پٹس:** TXT، Markdown، JSON، CSV، XLSX، SRT، manifest اور ZIP۔

## استعمال کا طریقہ

1. **1. Settings** میں `INPUT_MODE` منتخب کریں اور ضرورت کے مطابق دیگر ترتیبات تبدیل کریں۔
2. **Runtime → Run all** منتخب کریں۔
3. `INPUT_MODE = "upload"` کے ساتھ **2. File selection / Google Drive mount** میں فائلیں منتخب کریں۔
4. پروسسنگ مکمل ہونے پر ZIP خودکار طور پر ڈاؤن لوڈ ہو جاتا ہے۔

## آؤٹ پٹ انداز، فوکس موڈ اور کسٹم لغت

- `OUTPUT_STYLE`: `intended` (ڈیفالٹ) صاف متن دیتا ہے؛ `verbatim` لفظ بہ لفظ لکھتا ہے۔
- `USE_FAST_ENGINE`: `True` ہونے پر `haas_asr.fast.accelerate(model)` فعال کرتا ہے (`False` ڈیفالٹ)۔
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: سیکشن 2 میں 0.5–60 سیکنڈ کلپ اپ لوڈ کرنے کے لیے خالی چھوڑ دیں یا MyDrive پاتھ (یا مکمل پاتھ) دیں۔
- `CUSTOM_VOCABULARY`: `Term=reading1,reading2; Term2=reading` درج کریں (تلفظ عموماً کانا میں؛ `=reading` اختیاری ہے)۔

## ٹائم اسٹیمپ موڈز

- `none`: وقت کی کوئی معلومات نہیں۔
- `subtitle`: آڈیو حصوں کے اندازاً آغاز/اختتام کے وقت کے ساتھ SRT (لفظ کی سطح پر نہیں)۔

## ڈیکوڈر

Haas-ja-v1.5 صرف TDT استعمال کرتا ہے؛ CTC دستیاب نہیں ہے۔

## طویل فائلیں

`CHUNK_SECONDS` طویل فائلوں کے لیے اندرونی حصوں کا دورانیہ کنٹرول کرتا ہے۔ زیادہ تر صورتوں میں ڈیفالٹ قدر تجویز کی جاتی ہے۔

## مقامی بنایا گیا UI

ASR ماڈل خود **صرف جاپانی زبان کے لیے** ہے۔ README اور Colab UI کا ترجمہ **ISO 639 Set 1 کی تمام 183 فعال زبانوں** (`sh` کے علاوہ) پر مشتمل ہے۔

انگریزی (`en`) بنیادی ترجمہ ماخذ ہے۔ جاپانی (`ja`) نظرثانی شدہ ترجمہ ہے اور بنیادی `README.md` کے طور پر کاپی کیا جاتا ہے۔ باقی 181 زبانیں انگریزی سے ترجمہ کی گئی ہیں۔

## نوٹس

- GPU دستیاب نہ ہو تو نوٹ بُک رک جاتی ہے۔
- پہلی بار چلانے پر NeMo اور ماڈل (~1.29 GB) ڈاؤن لوڈ ہوتا ہے۔
- طویل آڈیو اندرونی حصوں میں پروسس ہوتا ہے، جو حدود پر شناخت کو متاثر کر سکتا ہے۔

## بنیادی ماخذ اور تیاری

قابلِ ترجمہ بنیادی ذرائع:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` ہم آہنگ بنیادی کاپی ہے۔ جاپانی `locales/ja.json` میں محفوظ ہے۔

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

تراجم کی دیکھ بھال عام CI سے الگ ہے۔

## لائسنس

یہ ریپوزٹری MIT لائسنس کے تحت ہے۔ Third Intelligence ماڈل یہاں دوبارہ تقسیم نہیں کیا جاتا اور **Apache-2.0** کے تابع ہے۔ فریقِ ثالث کے انحصارات کے اپنے لائسنس برقرار رہتے ہیں۔
