# Haas Japanese Colab

Third Intelligence **Haas-ja-v1.5** хӀалтӀизабун япон аудио ва видео хъвай-хъвагӀи гьабизе Google Colab даптар.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_av.ipynb)

## Хасиятал

- **ЧӀобого:** Google Colab чӀобогояб GPU runtime-алда хӀалтӀула.
- **Япон ASR:** [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5), гӀага-шагарго 0.63B параметр бугеб модель.
- **КъватӀибе кьолеб стиль:** `intended` (гӀадатаб) ва `verbatim` гьоркьоб хиси.
- **Фокус режим:** Цо кӀалъалев чиясул 0.5–60 с аудио кьезе бегьула.
- **Хасаб рагӀабазул сияхӀ:** ЦӀарал ва техникиял терминал лъикӀлъизаризе.
- **Хехаб мотор (тӀасабищи):** `USE_FAST_ENGINE` гӀадатго `False`; Colab T4-алда тӀоцебесеб компиляция ~2 минут уна.
- **Заманалъул гӀаламатал ва субтитрал:** `subtitle` SRT гьабула; `none` заман нахъе гьабула.
- **Халатал файлал:** Халатал аудио ва видео файлал хӀалтӀизаризе бегьула.
- **Google Drive:** Файлал рахе яги Google Drive-алдаса цӀале; ZIP Drive-алда цӀунизе бегьула.
- **ГӀемерал форматал:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest, ZIP.

## ХӀалтӀизабиялъул куц

1. **1. Settings** жаниб `INPUT_MODE` тӀасабище.
2. **Runtime → Run all** тӀасабище.
3. `INPUT_MODE = "upload"` батани, **2. File selection / Google Drive mount** жаниб файлал тӀасарище.
4. ХӀалтӀи лъугӀидал ZIP жибго бачӀина.

## Стиль, фокус режим ва хасаб рагӀабазул сияхӀ

- `OUTPUT_STYLE`: `intended` (гӀадатаб) бацӀцӀадаб текст; `verbatim` абураб куцалда.
- `USE_FAST_ENGINE`: `True` бугони `haas_asr.fast.accelerate(model)` хӀалтӀизабула (гӀадатго `False`).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: 2-леб бутӀаялда 0.5–60 с аудио бахине чӀобого те яги MyDrive нух бихьизабе.
- `CUSTOM_VOCABULARY`: `Term=reading1,reading2; Term2=reading` (`=reading` тӀасабищи).

## Заманалъул режимал

- `none`: заманалъул баян гьечӀо.
- `subtitle`: бутӀабазул заманалда рекъон SRT.

## Декодер

Haas-ja-v1.5-алъ гӀицӀго TDT хӀалтӀизабула; CTC гьечӀо.

## Халатал файлал

`CHUNK_SECONDS` халатал файлазул бутӀабазул заман чӀезабула. ГӀадатаб къимат лъикӀаб буго.

## ГӀемерал мацӀазул UI

ASR модель **гӀицӀго япон мацӀалъе** буго. README ва Colab UI **183 активнияб ISO 639 Set 1** мацӀалъе руго (`sh` гьечӀого).

Ингилис мацӀ (`en`) аслияб ицц буго. Япон мацӀ (`ja`) халгьабураб таржама буго ва `README.md` хӀисабалда лъун буго. Цогидал 181 мацӀ ингилис мацӀалдаса таржама гьарун руго.

## Баянал

- GPU гьечӀони даптар чӀола.
- ТӀоцебесеб нухалъ NeMo ва ~1.29 GB модель бачӀуна.
- Халатаб аудио бутӀабазде бикьун хӀалтӀизабула.

## Аслияб ицц ва гьаби

Таржама гьабулел аслиял иццал:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` аслияб копия буго. `locales/ja.json` халгьабураб япон таржама буго.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Таржама гьаби CI-ялдаса батӀа гьабун буго.

## Лицензия

Гьаб репозиторий MIT лицензиялда гъоркь буго. Third Intelligence модель гьаниб цӀидасан тӀибитӀизабулеб гьечӀо ва **Apache-2.0** лицензиялда гъоркь буго. Цогидал багьабазул жидерго лицензиял руго.
