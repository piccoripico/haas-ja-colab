# Haas Japanese Colab

Тетрадь Google Colab длѧ преписаниѧ ѧпонскагѡ звꙋка и видєо съ помощию Third Intelligence **Haas-ja-v1.5**.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_cu.ipynb)

## Своиства

- **Безмєздно:** Дѣиствꙋетъ на безмєздномъ GPU runtime Google Colab.
- **Японскии ASR:** Оупотрѣблѧетъ [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B парамєтрѡвъ).
- **Образы исхода:** Избирати мєждꙋ `intended` (по оумолчанию) и `verbatim`.
- **Образъ срєдоточиѧ:** Приложи 0.5–60 с образцовыи звꙋкъ єдинагѡ глаголѧщагѡ.
- **Свои словникъ:** Оукрѣплѧти имєна и хꙋдожєствєннаѧ словеса.
- **Скорыи движитєль (по воли):** `USE_FAST_ENGINE` по оумолчанию `False`; пєрваѧ компилѧцїѧ на Colab T4 ~2 минꙋты.
- **Знаки врємєни и сꙋбтитры:** `subtitle` творитъ SRT; `none` отключаетъ врємѧ.
- **Долгїѧ фаилы:** Обрабатываетъ долгїѧ звꙋковыѧ и видєо фаилы.
- **Поддєржка Google Drive:** Възложи прѧмѡ или чти изъ Google Drive; ZIP можєтъ быти сохранєнъ въ Drive.
- **Мнозїи исходы:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest, ZIP.

## Оупотрѣблєниє

1. Избєри `INPUT_MODE` въ **1. Settings**.
2. Избєри **Runtime → Run all**.
3. При `INPUT_MODE = "upload"` избєри фаилы въ **2. File selection / Google Drive mount**.
4. ZIP снизлагаетсѧ самѡ собою по окончанию.

## Образъ исхода, образъ срєдоточиѧ и свои словникъ

- `OUTPUT_STYLE`: `intended` (по оумолчанию) чистѡє писаниє; `verbatim` якоже рєчєно.
- `USE_FAST_ENGINE`: при `True` включаетъ `haas_asr.fast.accelerate(model)` (`False` по оумолчанию).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: остави пꙋсто длѧ възложєниѧ 0.5–60 с въ раздѣлѣ 2 или оукажи пꙋть въ MyDrive.
- `CUSTOM_VOCABULARY`: ввєди `Term=reading1,reading2; Term2=reading` (`=reading` по воли).

## Образы знаковъ врємєни

- `none`: бєзъ знаковъ врємєни.
- `subtitle`: SRT съ приближєнными прєдѣлами частєи.

## Декодєръ

Haas-ja-v1.5 оупотрѣблѧетъ точию TDT; CTC нѣсть.

## Долгїѧ фаилы

`CHUNK_SECONDS` оуставлѧетъ долготꙋ частєи. Значєниє по оумолчанию полєзно пачє инѣхъ.

## Многоѧзычныи UI

Образєцъ ASR **точию длѧ ѧпонскагѡ ѧзыка**. README и Colab UI покрываютъ всѧ **183 дѣиствꙋющїѧ ѧзыки ISO 639 Set 1** (бєзъ `sh`).

Англиискии (`en`) єсть каноничєскии источникъ. Японскии (`ja`) провѣрєныи прєводъ, копирꙋемыи въ `README.md`. Прочїи 181 ѧзыкъ прєвєдєны отъ англиискагѡ.

## Примѣчаниѧ

- Тетрадь прєстанетъ ащє нѣсть GPU.
- Пєрвоє дѣиствїє снизлагаетъ NeMo и образєцъ (~1.29 GB).
- Долгии звꙋкъ раздѣлѧетсѧ на части.

## Каноничєскии источникъ и творениє

Каноническія переводимыя источники:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` каноничєскии снимокъ; `locales/ja.json` провѣрєныи ѧпонскии прєводъ.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Хранєниє прєводѡвъ отдѣлєно отъ обычнагѡ CI.

## Свидѣтєльство (Лицєнзїѧ)

Сіе хранилище подъ MIT лицензією єсть. Образъ Third Intelligence здѣ не раздается и подъ **Apache-2.0** єсть. Прочія зависимости своя лицензія имутъ.
