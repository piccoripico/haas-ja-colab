# Haas Japanese Colab

Third Intelligence **Haas-ja-v1.5** моделе белән япон аудио һәм видеосын транскрипцияләү өчен Google Colab дәфтәре.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_tt.ipynb)

## Мөмкинлекләр

- **Бушлай:** Google Colab-ның бушлай GPU мохитендә эшли.
- **Япон ASR:** Шау-шуга чыдамлылыгы һәм тыныш билгеләре яхшыртылган [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B параметр) куллана.
- **Чыгару стильләре:** `intended` (гадәти) һәм `verbatim` арасында күчегез.
- **Фокус режимы:** Тавышлар кабатланганда бер сөйләүчегә юнәлтү өчен 0.5–60 сек үрнәк клип бирегез.
- **Үз сүзлегең:** Исемнәрне һәм техник терминнарны укылышлары белән көчәйтегез.
- **Өстәмә тиз движок:** `USE_FAST_ENGINE` гадәттә `False`; озын яки күп файллы эшләр өчен кабызыгыз (Colab T4-тә беренче компиляция ~2 минут).
- **Вакыт билгеләре һәм субтитрлар:** `subtitle` кисәкләрнең якынча чикләре белән SRT ясый; `none` вакытны сүндерә.
- **Озын файлларны эшкәртү:** Озын аудио һәм видео файлларны да эшкәртә.
- **Google Drive ярдәме:** Турыдан-туры йөкләгез яки Google Drive-тан укыгыз; нәтиҗә ZIP Drive-та саклана ала.
- **Берничә чыгару:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest һәм ZIP.

## Куллану тәртибе

1. **1. Settings** бүлегендә `INPUT_MODE` сайлагыз һәм кирәк булса башка көйләүләрне үзгәртегез.
2. **Runtime → Run all** сайлагыз.
3. `INPUT_MODE = "upload"` булганда **2. File selection / Google Drive mount** бүлегендә файлларны сайлагыз.
4. Эшкәртү тәмамлангач, ZIP автоматик рәвештә йөкләнә.

## Чыгару стиле, фокус режимы һәм үз сүзлегең

- `OUTPUT_STYLE`: `intended` (гадәти) чиста текст бирә; `verbatim` сүзгә-сүз яза.
- `USE_FAST_ENGINE`: `True` булганда `haas_asr.fast.accelerate(model)` кабыза (`False` гадәттә).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: 2 нче бүлектә 0.5–60 сек клип йөкләү өчен буш калдырыгыз яки MyDrive юлын (яки тулы юлны) күрсәтегез.
- `CUSTOM_VOCABULARY`: `Term=reading1,reading2; Term2=reading` кертегез (укылышлар гадәттә кана белән; `=reading` мәҗбүри түгел).

## Вакыт билгесе режимнары

- `none`: вакыт мәгълүматы юк.
- `subtitle`: аудио кисәкләренең якынча башлану/тәмамлану вакыты белән SRT (сүз дәрәҗәсендә түгел).

## Декодер

Haas-ja-v1.5 бары тик TDT куллана; CTC юк.

## Озын файллар

`CHUNK_SECONDS` озын файллар өчен эчке кисәк озынлыгын көйли. Күп очракта гадәти кыйммәт киңәш ителә.

## Локализацияләнгән интерфейс

ASR моделе үзе **япон теле өчен генә**. README һәм Colab интерфейсын локализацияләү **ISO 639 Set 1-нең барлык 183 актив телен** (`sh` искергән кодыннан тыш) колачлый.

Инглиз теле (`en`) — каноник тәрҗемә чыганагы. Япон теле (`ja`) — тикшерелгән тәрҗемә һәм төп `README.md` итеп күчерелә. Калган 181 тел инглиз теленнән тәрҗемә ителгән.

## Искәрмәләр

- GPU булмаса дәфтәр туктый.
- Беренче җибәрүдә NeMo һәм модель (~1.29 GB) йөкләнә.
- Озын аудио эчке кисәкләр белән эшкәртелә, бу чикләрдә тануга тәэсир итә ала.

## Каноник чыганак һәм генерация

Тәрҗемә ителә торган каноник чыганаклар:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` — синхронлаштырылган каноник күчермә. Япон теле `locales/ja.json` файлында саклана.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Тәрҗемәләргә хезмәт күрсәтү гадәти CI-дан аерылган.

## Лицензия

Бу репозиторий MIT лицензиясе астында. Third Intelligence моделе монда яңадан таратылмый һәм **Apache-2.0** лицензиясенә буйсына. Өченче як бәйлелекләр үз лицензияләрен саклый.
