# Haas Japanese Colab

Third Intelligence جي **Haas-ja-v1.5** سان جاپاني آڊيو ۽ ويڊيو کي لکت ۾ تبديل ڪرڻ لاءِ Google Colab نوٽ بڪ.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_sd.ipynb)

## خاصيتون

- **مفت:** Google Colab جي مفت GPU رن ٽائيم تي هلي ٿو.
- **جاپاني ASR:** بهتر شور جي مزاحمت ۽ رموزِ اوقاف سان گڏ [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B پيراميٽر) استعمال ڪري ٿو.
- **آئوٽ پٽ انداز:** `intended` (ڊيفالٽ) ۽ `verbatim` جي وچ ۾ چونڊيو.
- **فوڪس موڊ:** آوازن جي ملڻ وقت هڪ ڳالهائيندڙ تي ڌيان ڏيڻ لاءِ 0.5–60 سيڪنڊ جو حوالو ڪلپ ڏيو.
- **ڪسٽم لغت:** اختياري پڙهڻيءَ سان نالن ۽ ٽيڪنيڪل اصطلاحن جي سڃاڻپ وڌايو.
- **اختياري تيز انجن:** `USE_FAST_ENGINE` ڊيفالٽ طور `False` آهي؛ ڊگهن يا گڏيل ڪمن لاءِ فعال ڪريو (Colab T4 تي پهرين ڪمپائليشن ~2 منٽ).
- **ٽائيم اسٽيمپ ۽ سب ٽائٽل:** `subtitle` حصن جي اندازي حدن سان SRT ٺاهي ٿو؛ `none` وقت بند ڪري ٿو.
- **ڊگهن فائلن جي پروسيسنگ:** ڊگها آڊيو ۽ ويڊيو فائل به پروسيس ڪري سگهي ٿو.
- **Google Drive سپورٽ:** سڌو اپلوڊ ڪريو يا Google Drive مان پڙهو؛ آئوٽ پٽ ZIP کي Drive ۾ محفوظ ڪري سگهجي ٿو.
- **گھڻا آئوٽ پٽ:** TXT، Markdown، JSON، CSV، XLSX، SRT، manifest ۽ ZIP.

## استعمال جو طريقو

1. **1. Settings** ۾ `INPUT_MODE` چونڊيو ۽ ضرورت مطابق ٻيون سيٽنگون تبديل ڪريو.
2. **Runtime → Run all** چونڊيو.
3. `INPUT_MODE = "upload"` سان **2. File selection / Google Drive mount** ۾ فائل چونڊيو.
4. پروسيس مڪمل ٿيڻ کان پوءِ ZIP پاڻمرادو ڊائونلوڊ ٿيندو.

## آئوٽ پٽ انداز، فوڪس موڊ ۽ ڪسٽم لغت

- `OUTPUT_STYLE`: `intended` (ڊيفالٽ) صاف متن ڏئي ٿو؛ `verbatim` لفظ به لفظ لکي ٿو.
- `USE_FAST_ENGINE`: `True` هجڻ تي `haas_asr.fast.accelerate(model)` فعال ڪري ٿو (ڊيفالٽ `False`).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: سيڪشن 2 ۾ 0.5–60 سيڪنڊ ڪلپ اپلوڊ ڪرڻ لاءِ خالي ڇڏيو يا MyDrive رستو (يا مڪمل رستو) ڏيو.
- `CUSTOM_VOCABULARY`: `Term=reading1,reading2; Term2=reading` داخل ڪريو (پڙهڻي عام طور ڪانا ۾؛ `=reading` اختياري آهي).

## ٽائيم اسٽيمپ موڊ

- `none`: وقت جي ڪا معلومات ناهي.
- `subtitle`: حصن جي اندازي شروعات/اختتام وقتن سان SRT (لفظ جي سطح تي نه).

## ڊيڪوڊر

Haas-ja-v1.5 رڳو TDT استعمال ڪري ٿو؛ CTC دستياب ناهي.

## ڊگها فائل

`CHUNK_SECONDS` ڊگهن فائلن لاءِ اندروني حصي جو مدو ڪنٽرول ڪري ٿو. گهڻن حالتن ۾ ڊيفالٽ قدر تجويز ڪيل آهي.

## مقامي بڻايل UI

ASR ماڊل پاڻ **رڳو جاپاني ٻوليءَ لاءِ** آهي. README ۽ Colab UI جو ترجمو **ISO 639 Set 1 جي سڀني 183 فعال ٻولين** (`sh` کان سواءِ) کي ڍڪي ٿو.

انگريزي (`en`) بنيادي ترجمي جو ذريعو آهي. جاپاني (`ja`) نظرثاني ٿيل ترجمو آهي ۽ بنيادي `README.md` طور ڪاپي ٿئي ٿو. باقي 181 ٻوليون انگريزيءَ مان ترجمو ڪيل آهن.

## نوٽس

- جيڪڏهن GPU دستياب نه هجي ته نوٽ بڪ بيهي ويندو.
- پهرين ڀيري هلائڻ تي NeMo ۽ ماڊل (~1.29 GB) ڊائونلوڊ ٿيندو.
- ڊگهو آڊيو اندروني حصن ۾ پروسيس ٿيندو آهي، جيڪو حدن تي سڃاڻپ تي اثر وجهي سگهي ٿو.

## بنيادي ذريعو ۽ تياري

ترجمي لائق بنيادي ذريعا:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` هم وقت ساز بنيادي نقل آهي. جاپاني `locales/ja.json` ۾ رکيل آهي.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

ترجمن جي سار سنڀال عام CI کان الڳ آهي.

## لائسنس

هي ريپوزٽري MIT لائسنس هيٺ آهي. Third Intelligence ماڊل هتي ٻيهر ورهايو نه ٿو وڃي ۽ **Apache-2.0** هيٺ آهي. ٽئين ڌر جون انحصاريون پنهنجا لائسنس برقرار رکن ٿيون.
