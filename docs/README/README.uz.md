# Haas Japanese Colab

Third Intelligence **Haas-ja-v1.5** modeli yordamida yapon tilidagi audio va videoni transkripsiya qilish uchun Google Colab daftari.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_uz.ipynb)

## Imkoniyatlar

- **Bepul:** Google Colab-ning bepul GPU muhitida ishlaydi.
- **Yapon ASR:** Shovqinga chidamliligi va tinish belgilari yaxshilangan [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parametr) dan foydalanadi.
- **Chiqish uslublari:** `intended` (standart) va `verbatim` o‘rtasida almashing.
- **Fokus rejimi:** Ovozlar ustma-ust tushganda bitta so‘zlovchiga e’tibor qaratish uchun 0.5–60 s namunaviy klip bering.
- **Maxsus lug‘at:** Ismlar va texnik atamalarni ixtiyoriy o‘qilishlar bilan kuchaytiring.
- **Ixtiyoriy tezkor dvigatel:** `USE_FAST_ENGINE` standart holatda `False`; uzun yoki to‘plamli ishlar uchun yoqing (Colab T4 da birinchi kompilyatsiya ~2 daqiqa).
- **Vaqt belgilari va subtitrlar:** `subtitle` qismlarning taxminiy chegaralari bilan SRT yaratadi; `none` vaqtni o‘chiradi.
- **Uzun fayllarni qayta ishlash:** Uzun audio va video fayllarni ham qo‘llab-quvvatlaydi.
- **Google Drive qo‘llovi:** To‘g‘ridan-to‘g‘ri yuklang yoki Google Drive-dan o‘qing; natija ZIP Drive-da saqlanishi mumkin.
- **Bir nechta chiqishlar:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest va ZIP.

## Foydalanish tartibi

1. **1. Settings** bo‘limida `INPUT_MODE` ni tanlang va kerak bo‘lsa boshqa sozlamalarni sozlang.
2. **Runtime → Run all** ni tanlang.
3. `INPUT_MODE = "upload"` bilan **2. File selection / Google Drive mount** bo‘limida fayllarni tanlang.
4. Qayta ishlash tugagach, ZIP avtomatik yuklab olinadi.

## Chiqish uslubi, fokus rejimi va maxsus lug‘at

- `OUTPUT_STYLE`: `intended` (standart) ortiqcha so‘zlarsiz toza matn beradi; `verbatim` so‘zma-so‘z yozadi.
- `USE_FAST_ENGINE`: `True` bo‘lganda `haas_asr.fast.accelerate(model)` ni yoqadi (`False` standart).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: 2-bo‘limda 0.5–60 s klip yuklash uchun bo‘sh qoldiring yoki MyDrive yo‘lini (yoki to‘liq yo‘lni) ko‘rsating.
- `CUSTOM_VOCABULARY`: `Term=reading1,reading2; Term2=reading` kiriting (o‘qilishlar odatda kanada; `=reading` ixtiyoriy).

## Vaqt belgisi rejimlari

- `none`: vaqt ma’lumoti yo‘q.
- `subtitle`: audio bo‘laklarining taxminiy boshlanish/tugash vaqtlari bilan SRT (so‘z darajasida emas).

## Dekoder

Haas-ja-v1.5 faqat TDT dan foydalanadi; CTC mavjud emas.

## Uzun fayllar

`CHUNK_SECONDS` uzun fayllar uchun ichki bo‘lak davomiyligini boshqaradi. Ko‘p hollarda standart qiymat tavsiya etiladi.

## Mahalliylashtirilgan interfeys

ASR modelining o‘zi **faqat yapon tili uchun**. README va Colab interfeysini mahalliylashtirish **ISO 639 Set 1 ning barcha 183 faol tilini** (eskirgan `sh` dan tashqari) qamrab oladi.

Ingliz tili (`en`) kanonik tarjima manbasi hisoblanadi. Yapon tili (`ja`) tekshirilgan tarjima bo‘lib, asosiy `README.md` sifatida nusxalanadi. Qolgan 181 til ingliz tilidan tarjima qilingan.

## Eslatmalar

- GPU mavjud bo‘lmasa daftar to‘xtaydi.
- Birinchi ishga tushirishda NeMo va model (~1.29 GB) yuklab olinadi.
- Uzun audio ichki bo‘laklarda qayta ishlanadi, bu chegaralarda tanishga ta’sir qilishi mumkin.

## Kanonik manba va generatsiya

Tarjima qilinadigan kanonik manbalar:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` sinxronlangan kanonik nusxadir. Yapon tili `locales/ja.json` faylida saqlanadi.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Tarjimalarga xizmat ko‘rsatish oddiy CI dan ajratilgan.

## Litsenziya

Ushbu repozitoriy MIT litsenziyasi ostida. Third Intelligence modeli bu yerda qayta tarqatilmaydi va **Apache-2.0** litsenziyasiga bo‘ysunadi. Uchinchi tomon bog‘liqliklari o‘z litsenziyalarini saqlaydi.
