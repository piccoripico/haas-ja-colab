# Haas Japanese Colab

Third Intelligence **Haas-ja-v1.5** ilə yapon audio və video fayllarını transkripsiya etmək üçün Google Colab bloknotu.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_az.ipynb)

## Xüsusiyyətlər

- **Pulsuz:** Google Colab-ın pulsuz GPU mühitində işləyir.
- **Yapon ASR:** Təkmilləşdirilmiş səs-küyə davamlılıq və durğu işarələri ilə [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parametr) modelindən istifadə edir.
- **Çıxış üslubları:** `intended` (standart) və `verbatim` arasında keçid edin.
- **Fokus rejimi:** Səslər üst-üstə düşdükdə bir spikerə fokuslanmaq üçün 0.5–60 san istinad klipi əlavə edin.
- **Xüsusi lüğət:** Adları və texniki terminləri istəyə bağlı oxunuşlarla gücləndirin.
- **İstəyə bağlı sürətli mühərrik:** `USE_FAST_ENGINE` standart olaraq `False`-dur; uzun və ya toplu işlər üçün aktivləşdirin (Colab T4-də ilk kompilyasiya ~2 dəqiqə).
- **Vaxt nişanları və altyazılar:** `subtitle` təxmini hissə sərhədləri ilə SRT yaradır; `none` vaxtı söndürür.
- **Uzun faylların emalı:** Uzun audio və video fayllar da emal olunur.
- **Google Drive dəstəyi:** Faylları birbaşa yükləyin və ya Google Drive-dan oxuyun; çıxış ZIP Drive-da saxlanıla bilər.
- **Çoxsaylı çıxışlar:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest və ZIP.

## İstifadə qaydası

1. **1. Settings** bölməsində `INPUT_MODE` seçin və lazım gəldikdə digər parametrləri tənzimləyin.
2. **Runtime → Run all** seçin.
3. `INPUT_MODE = "upload"` seçildikdə **2. File selection / Google Drive mount** bölməsində faylları seçin.
4. Emal bitdikdən sonra ZIP avtomatik endirilir.

## Çıxış üslubu, fokus rejimi və xüsusi lüğət

- `OUTPUT_STYLE`: `intended` (standart) təmiz və oxunaqlı mətn yaradır; `verbatim` hər şeyi deyildiyi kimi yazır.
- `USE_FAST_ENGINE`: `True` olduqda `haas_asr.fast.accelerate(model)` aktivləşir (standart `False`).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: aktiv olduqda 2-ci bölmədə 0.5–60 san klip yükləmək üçün boş saxlayın və ya MyDrive altında yol (yaxud mütləq yol) göstərin.
- `CUSTOM_VOCABULARY`: `Term=reading1,reading2; Term2=reading` formatında daxil edin (`=reading` istəyə bağlı).

## Vaxt nişanı rejimləri

- `none`: vaxt məlumatı yoxdur.
- `subtitle`: təxmini hissə başlanğıc/bitiş vaxtları ilə SRT (söz səviyyəli uyğunlaşdırma deyil).

## Dekoder

Haas-ja-v1.5 yalnız TDT istifadə edir; CTC mövcud deyil.

## Uzun fayllar

`CHUNK_SECONDS` uzun fayllar üçün daxili hissə müddətini tənzimləyir. Əksər hallarda standart dəyər tövsiyə olunur.

## Lokallaşdırılmış interfeys

ASR modelinin özü **yalnız yapon dili üçündür**. README və Colab interfeysinin lokallaşdırılması bütün **183 aktiv ISO 639 Set 1 dilini** (`sh` istisna olmaqla) əhatə edir.

İngilis dili (`en`) kanonik tərcümə mənbəyidir. Yapon dili (`ja`) yoxlanılmış tərcümədir və əsas `README.md` kimi kopyalanır. Digər 181 dil ingilis dilindən tərcümə olunur.

## Qeydlər

- GPU yoxdursa bloknot dayanır.
- İlk icrada NeMo və təxminən 1.29 GB model endirilir.
- Uzun audio daxili hissələrlə emal olunduğundan sərhədlərdə tanınma təsirlənə bilər.

## Kanonik mənbə və generasiya

Kanonik tərcümə olunan mənbələr:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` sinxronlaşdırılmış kanonik nüsxədir. Yapon dili `locales/ja.json` faylında saxlanılır.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Tərcümə xidməti adi CI prosesindən ayrıdır.

## Lisenziya

Bu repozitoriya MIT lisenziyası altındadır. Third Intelligence modeli burada yenidən paylanmır və **Apache-2.0** lisenziyası ilə tənzimlənir. Üçüncü tərəf asılılıqları öz lisenziyalarını qoruyur.
