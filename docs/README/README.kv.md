# Haas Japanese Colab

Third Intelligence **Haas-ja-v1.5** отсӧгӧн япон аудио да видео гижӧмлы Google Colab тетрадь.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_kv.ipynb)

## Позянлунъяс

- **Донтӧг:** Уджалӧ Google Colab донтӧг GPU runtime вылын.
- **Япон ASR:** Видзӧ [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B параметр).
- **Петкӧдлан стильяс:** Веж `intended` (водзвыв индӧм) да `verbatim` костын.
- **Фокус режим:** Сет 0.5–60 с пример аудио ӧти сёрнитысьлысь.
- **Аслад кывкуд:** Нимъяс да техническӧй терминъяс вынсьӧдӧм.
- **Ӧдйӧ двигатель (бӧрйӧм серти):** `USE_FAST_ENGINE` водзвыв `False`; Colab T4 вылын медводдза компиляция ~2 минут.
- **Кад пасъяс да субтитръяс:** `subtitle` лӧсьӧдӧ SRT; `none` кусӧдӧ кад.
- **Кузь файлъяс:** Уджалӧ кузь аудио да видео файлъясӧн.
- **Google Drive отсӧг:** Сӧвт веськыда либӧ лыддьы Google Drive-ысь; ZIP позьӧ видзны Drive-ын.
- **Уна формат:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest, ZIP.

## Кыдзи вӧдитчыны

1. **1. Settings** юкӧнын бӧрйы `INPUT_MODE`.
2. Бӧрйы **Runtime → Run all**.
3. `INPUT_MODE = "upload"` дырйи бӧрйы файлъяс **2. File selection / Google Drive mount** юкӧнын.
4. Удж помласигӧн ZIP ачыс босьтчас.

## Петкӧдлан стиль, фокус режим да кывкуд

- `OUTPUT_STYLE`: `intended` (водзвыв) сӧстӧм текст; `verbatim` кыдзи шуӧма.
- `USE_FAST_ENGINE`: `True` дырйи ӧзтӧ `haas_asr.fast.accelerate(model)` (`False` водзвыв).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: коль тыртӧмӧн 2-ӧд юкӧнын 0.5–60 с сӧвтны либӧ инды MyDrive туй.
- `CUSTOM_VOCABULARY`: гиж `Term=reading1,reading2; Term2=reading` (`=reading` колӧкӧ).

## Кад пас режимъяс

- `none`: кад йылысь юӧр абу.
- `subtitle`: юкӧнъяслӧн матыса кадъясӧн SRT.

## Декодер

Haas-ja-v1.5 видзӧ сӧмын TDT; CTC абу.

## Кузь файлъяс

`CHUNK_SECONDS` индӧ пытшкӧсса юкӧн кузьта. Водзвыв индӧм лыд бурджык унджык дырйи.

## Уна кывъя UI

ASR модельыс **сӧмын япон кывлы**. README да Colab UI вуджӧдӧма **183 активнӧй ISO 639 Set 1 кыв** вылӧ (`sh` босьттӧг).

Англичан (`en`) — медшӧр вуджӧдан ӧшмӧс. Япон (`ja`) — видлалӧм вуджӧдӧм да пыртӧма `README.md`-ӧ. Мукӧд 181 кыв вуджӧдӧма англичан кывйысь.

## Пасйӧдъяс

- GPU абу кӧ тетрадь сувтас.
- Медводдза лэдзигӧн босьтсьӧны NeMo да ~1.29 GB модель.
- Кузь аудио юкӧнъясӧн уджалӧ.

## Медшӧр ӧшмӧс да лӧсьӧдӧм

Вуджӧдны позян каноническӧй источникъяс:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` — медшӧр копия; `locales/ja.json` — видлалӧм япон вуджӧдӧм.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Вуджӧдӧмъяс видзӧм торйӧдӧма CI-ысь.

## Лицензия

Тайӧ репозиторийыс MIT лицензия улын. Third Intelligence модель татӧн оз паськӧдчы да **Apache-2.0** улын. Мукӧд тӧдчӧмъяслӧн асланыс лицензияяс.
