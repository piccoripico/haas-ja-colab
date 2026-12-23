# Haas Japanese Colab

Third Intelligence **Haas-ja-v1.5** пулăшăвĕпе япони аудио тата видео файлсене текста куçармалли Google Colab тетрачĕ.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_cv.ipynb)

## Майсем

- **Тӳлевсĕр:** Google Colab тӳлевсĕр GPU runtime-ĕнче ĕçлет.
- **Япони ASR:** [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B параметр) модельпе усă курать.
- **Кăлармалли стильсем:** `intended` (малтанлăха) тата `verbatim` хушшинче суйлăр.
- **Фокус режимĕ:** Пĕр калаçакан çине тимлеме 0.5–60 сек аудио тĕслĕхĕ пама пулать.
- **Хăйĕн сăмахсарĕ:** Ятсемпе терминсене вулавпа вăйлатăр.
- **Хăвăрт двигатель (суйламалла):** `USE_FAST_ENGINE` малтанлăха `False`; Colab T4 çинче пĕрремĕш компиляци ~2 минут.
- **Вăхăт паллисемпе субтитрсем:** `subtitle` SRT тăвать; `none` вăхăта сӳнтерет.
- **Вăрăм файлсем:** Вăрăм аудио тата видео файлсене тишкерет.
- **Google Drive пулăшăвĕ:** Файлсене тӳррĕн тиĕр е Google Drive-ран вулăр; ZIP Drive-ра упранма пултарать.
- **Тĕрлĕ кăларусем:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest, ZIP.

## Усă курмалли йĕрке

1. **1. Settings** пайра `INPUT_MODE` суйлăр.
2. **Runtime → Run all** суйлăр.
3. `INPUT_MODE = "upload"` чухне **2. File selection / Google Drive mount** пайра файлсене суйлăр.
4. Ĕç вĕçленсен ZIP хăй тĕллĕнех тиенет.

## Кăлармалли стиль, фокус режимĕ тата сăмахсар

- `OUTPUT_STYLE`: `intended` (малтанлăха) таса текст; `verbatim` каланă пекех.
- `USE_FAST_ENGINE`: `True` чухне `haas_asr.fast.accelerate(model)` хута ярать (`False` малтанлăха).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: 2-мĕш пайра 0.5–60 сек тиеме пушă хăварăр е MyDrive çулне кăтартăр.
- `CUSTOM_VOCABULARY`: `Term=reading1,reading2; Term2=reading` çырăр (`=reading` кирлĕ мар пулсан сиктерĕр).

## Вăхăт палли режимĕсем

- `none`: вăхăт хыпарĕ çук.
- `subtitle`: пайсен çывăх вăхăчĕпе SRT.

## Декодер

Haas-ja-v1.5 TDT кăна усă курать; CTC çук.

## Вăрăм файлсем

`CHUNK_SECONDS` вăрăм файлсен пай тăршшĕне палăртать. Малтанлăха панă пĕлтерĕш ытларах чухне чи лайăххи.

## Нумай чĕлхеллĕ UI

ASR моделĕ хăй **япони чĕлхи валли кăна**. README тата Colab UI **183 активлă ISO 639 Set 1 чĕлхене** (`sh` пуçне) пĕрлештереççĕ.

Акăлчан (`en`) — тĕп куçару çăлкуçĕ. Япони (`ja`) — тĕрĕсленĕ куçару, `README.md` пек усă курăнать. Ытти 181 чĕлхе акăлчан чĕлхинчен куçарнă.

## Асăрхаттарусем

- GPU çук пулсан тетрадь чарăнать.
- Пĕрремĕш хут хута янă чухне NeMo тата ~1.29 GB модель тиенет.
- Вăрăм аудиона шалта пайласа тишкерет.

## Тĕп çăлкуç тата туса кăлару

Куçармалли тĕп çăлкуçсем:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` — синхронизациленĕ тĕп копи. Япони чĕлхи `locales/ja.json` файлра упранать.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Куçарусене тытса тăрасси йăлана кĕнĕ CI-ран уйрăм.

## Лицензи

Ку репозиторий MIT лицензи айĕнче. Third Intelligence моделĕ кунта тепĕр хут сарăлмасть тата **Apache-2.0** лицензипе ĕçлет. Ытти пăхăнăçсен хăйсен лицензийĕсем пур.
