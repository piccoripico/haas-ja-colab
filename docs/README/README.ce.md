# Haas Japanese Colab

Third Intelligence **Haas-ja-v1.5** лелош япон аудио а, видео а дӀаяздан Google Colab тетрадь.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_ce.ipynb)

## Таронаш

- **Маьхаза:** Google Colab маьхаза GPU runtime тӀехь болх бо.
- **Япон ASR:** [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B параметр) лелайо.
- **Арахецаран стилаш:** `intended` (Ӏадда йитинарг) а, `verbatim` а юкъахь хийца.
- **Фокус режим:** Цхьана къамелхочунна тӀе тидам бахийта 0.5–60 сек аудио дала йиш ю.
- **Шен дошам:** ЦӀераш а, техникин терминаш а чӀагӀйо.
- **Сиха мотор (харжамца):** `USE_FAST_ENGINE` Ӏадда `False` ю; Colab T4 тӀехь дуьххьарлера компиляци ~2 минот йоьду.
- **Хенан билгалонаш а, субтитраш а:** `subtitle`-о SRT кхуллу; `none`-о хан дӀайоккху.
- **Еха файлаш:** Еха аудио а, видео а файлаш лелайо.
- **Google Drive гӀо:** Файлаш дуьххьал чуяха я Google Drive чуьра еша; ZIP Drive чохь Ӏалашъян мегар ду.
- **Тайп-тайпана арахецарш:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest, ZIP.

## Лелоран кеп

1. **1. Settings** чохь `INPUT_MODE` харжа.
2. **Runtime → Run all** харжа.
3. `INPUT_MODE = "upload"` хилча, **2. File selection / Google Drive mount** чохь файлаш харжа.
4. Болх чекхбаьлча ZIP ша схьайогӀу.

## Арахецаран стиль, фокус режим, шен дошам

- `OUTPUT_STYLE`: `intended` (Ӏадда йитинарг) цӀена текст; `verbatim` аьлла ма-дарра.
- `USE_FAST_ENGINE`: `True` делахь `haas_asr.fast.accelerate(model)` латадо (`False` Ӏадда).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: 2-чу декъехь 0.5–60 сек аудио чуяккха яьсса йита я MyDrive некъ язбе.
- `CUSTOM_VOCABULARY`: `Term=reading1,reading2; Term2=reading` язбе (`=reading` тӀедожийна дац).

## Хенан режимаш

- `none`: хенан хаам бац.
- `subtitle`: декъийн герггара хан йолу SRT.

## Декодер

Haas-ja-v1.5-о TDT бен ца лелайо; CTC яц.

## Еха файлаш

`CHUNK_SECONDS` еха файлийн декъийн хан нисйо. Дукхахьолехь Ӏадда йитина барам дика бу.

## Дукха меттанийн UI

ASR модель **япон маттана бен яц**. README а, Colab UI а **183 активни ISO 639 Set 1** меттанашкахь ю (`sh` доцуш).

Ингалс мотт (`en`) коьрта хьост ду. Япон мотт (`ja`) теллина гочдар ду, `README.md` хилла лаьтта. Важа 181 мотт ингалс маттера гочдина ду.

## Билгалдаккхарш

- GPU яцахь тетрадь сацор ю.
- Дуьххьарлера запускахь NeMo а, ~1.29 GB модель а чуйоккху.
- Деха аудио декъашка декъна болх бо.

## Коьрта хьост а, кхоллар а

Гочдан йолу коьрта хьосташ:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` коьрта копи ю. `locales/ja.json` теллина япон гочдар ду.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Гочдарш Ӏалашдар CI-х къастийна ду.

## Лицензи

ХӀара репозиторий MIT лицензица ю. Third Intelligence модель кхузахь юха дӀаса ца яржайо, иза **Apache-2.0** лицензица ю. Кхин долчу дакъойн шайн лицензеш ю.
