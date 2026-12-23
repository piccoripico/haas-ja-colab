# Haas Japanese Colab

Third Intelligence **Haas-ja-v1.5** ярҙамында япон аудио һәм видео файлдарын текстҡа әйләндереү өсөн Google Colab дәфтәре.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_ba.ipynb)

## Үҙенсәлектәр

- **Бушлай:** Google Colab-тың бушлай GPU мөхитендә эшләй.
- **Япон ASR:** [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B параметр) моделен ҡуллана.
- **Сығарыу стилдәре:** `intended` (ғәҙәттәге) һәм `verbatim` араһында алмаштырыу.
- **Фокус режимы:** Бер спикерға йүнәлтеү өсөн 0.5–60 сек өлгө аудио бирергә була.
- **Махсус һүҙлек:** Исемдәрҙе һәм терминдарҙы уҡылышы менән көсәйтеү.
- **Өҫтәмә тиҙ двигатель:** `USE_FAST_ENGINE` ғәҙәттә `False`; оҙон йәки күп файлдар өсөн тоҡандырығыҙ (Colab T4-тә беренсе компиляция ~2 минут).
- **Ваҡыт тамғалары һәм субтитрҙар:** `subtitle` яҡынса өлөш сиктәре менән SRT яһай; `none` ваҡытты һүндерә.
- **Оҙон файлдар:** Оҙон аудио һәм видео файлдар эшкәртелә.
- **Google Drive ярҙамы:** Файлдарҙы туранан-тура тейәгеҙ йәки Google Drive-тан уҡығыҙ; ZIP Drive-та һаҡлана ала.
- **Күп сығарыу форматтары:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest, ZIP.

## Ҡулланыу тәртибе

1. **1. Settings** бүлегендә `INPUT_MODE` һайлағыҙ.
2. **Runtime → Run all** һайлағыҙ.
3. `INPUT_MODE = "upload"` менән **2. File selection / Google Drive mount** бүлегендә файлдарҙы һайлағыҙ.
4. Эш тамамланғас, ZIP үҙенән-үҙе күсереп алына.

## Сығарыу стиле, фокус режимы һәм махсус һүҙлек

- `OUTPUT_STYLE`: `intended` (ғәҙәттәге) таҙа текст бирә; `verbatim` әйтелгәнсә яҙа.
- `USE_FAST_ENGINE`: `True` булғанда `haas_asr.fast.accelerate(model)` тоҡандырыла (ғәҙәттә `False`).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: 2-се бүлектә 0.5–60 сек өлгө тейәү өсөн буш ҡалдырығыҙ йәки MyDrive юлын күрһәтегеҙ.
- `CUSTOM_VOCABULARY`: `Term=reading1,reading2; Term2=reading` форматында индерегеҙ (`=reading` мотлаҡ түгел).

## Ваҡыт тамғаһы режимдары

- `none`: ваҡыт мәғлүмәте юҡ.
- `subtitle`: өлөштәрҙең яҡынса башланыу/тамамланыу ваҡыты менән SRT.

## Декодер

Haas-ja-v1.5 тик TDT ҡуллана; CTC юҡ.

## Оҙон файлдар

`CHUNK_SECONDS` оҙон файлдарҙың эске өлөш оҙонлоғон билдәләй. Күп осраҡта ғәҙәттәге ҡиммәт кәңәш ителә.

## Локаллаштырылған интерфейс

ASR моделе үҙе **тик япон теле өсөн**. README һәм Colab интерфейсы **183 актив ISO 639 Set 1 телен** (`sh` индермәйенсә) үҙ эсенә ала.

Инглиз теле (`en`) төп тәржемә сығанағы булып тора. Япон теле (`ja`) тикшерелгән тәржемә һәм төп `README.md` булараҡ күсерелә. Ҡалған 181 тел инглиз теленән тәржемә ителгән.

## Иҫкәрмәләр

- GPU булмаһа, дәфтәр туҡтай.
- Беренсе тапҡыр эшләткәндә NeMo һәм яҡынса 1.29 GB модель күсереп алына.
- Оҙон аудио өлөштәргә бүленеп эшкәртелә.

## Төп сығанаҡ һәм генерация

Тәржемә ителә торған төп сығанаҡтар:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` — синхронлаштырылған төп күсермә. Япон теле `locales/ja.json` файлында һаҡлана.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Тәржемәләрҙе яңыртыу ғәҙәти CI-нан айырылған.

## Лицензия

Был репозиторий MIT лицензияһы аҫтында. Third Intelligence моделе бында ҡабаттан таратылмай һәм **Apache-2.0** лицензияһы менән көйләнә. Өсөнсө яҡ бәйлелектәр үҙ лицензияларын һаҡлай.
