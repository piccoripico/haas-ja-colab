# Haas Japanese Colab

Third Intelligence **Haas-ja-v1.5** ахархәарала иапон бызшәала иҟоу абжьытәи авидеотәи фаилқәа рыҩразы Google Colab атетрад.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_ab.ipynb)

## Аҷыдарақәа

- **Хәыда-ԥсада:** Google Colab ахәыда-ԥсадатәи GPU runtime аҿы аус ауеит.
- **Иапон ASR:** [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) ахархәара ауеит, 0.63B апараметрқәа змоу амодел.
- **Аҭыжьратә стильқәа:** `intended` (шаблонла) насгьы `verbatim` рыбжьара аиҭакра.
- **Афокус арежим:** 0.5–60 с ҿырԥштә бжьы ахархәарала иалкаау ацәажәаҩ иажәақәа рымацара рыҩра.
- **Ахархәаҩ ижәар:** Ахатә хьӡқәеи атерминқәеи рыздырра арӷәӷәара.
- **Ирласу аинференс амотор (алхрала):** `USE_FAST_ENGINE` шаблонла `False`; аус дуқәа рзы аҿакра алшоит (Colab T4 аҿы раԥхьатәи акомпилациа ~2 минуҭ).
- **Аамҭа дыргақәеи асубтитрқәеи:** `subtitle` SRT аԥнаҵоит афрагментқәа рҳәаақәа рыла; `none` аамҭа дыргақәа аҿынахуеит.
- **Афаил дуқәа:** Абжьытәи авидеотәи фаил дуқәа аус рыдулара алшоит.
- **Google Drive адгылара:** Афаилқәа рыҭагалара ма Google Drive аҟынтә рыԥхьара; ZIP Drive ахь аиқәырхара алшоит.
- **Аформатқәа:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest, ZIP.

## Ахархәашьа

1. **1. Settings** аҿы `INPUT_MODE` алх.
2. **Runtime → Run all** алх.
3. `INPUT_MODE = "upload"` акәзар, **2. File selection / Google Drive mount** аҿы афаилқәа алх.
4. Аус анхыркәшахалак, ZIP архив автоматла иҭагалахоит.

## Аҭыжьратә стиль, афокус арежим, ахархәаҩ ижәар

- `OUTPUT_STYLE`: `intended` (шаблонла) ицқьоу атекст; `verbatim` ишҳәоу еиԥш.
- `USE_FAST_ENGINE`: `True` аан `haas_asr.fast.accelerate(model)` аҿанакуеит (шаблонла `False`).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: иҭацәны иаанрыжь 2-тәи ахәҭаҿы 0.5–60 с абжьы аҭагаларазы, ма MyDrive амҩа арба.
- `CUSTOM_VOCABULARY`: `Term=reading1,reading2; Term2=reading` форматла иҭагал (`=reading` алыхратәуп).

## Аамҭа дыргақәа ррежим

- `none`: аамҭа дыргақәа амам.
- `subtitle`: афрагментқәа рҳәаақәа рыла SRT.

## Адекодер

Haas-ja-v1.5 TDT мацара ахархәара ауеит; CTC аҟам.

## Афаил дуқәа

`CHUNK_SECONDS` афаил дуқәа ршара аамҭа шьақәнаргылоит. Еиҳарак ашаблон ҵакы бжьагалоуп.

## Абызшәа рацәа UI

ASR амодел **иапон бызшәа мацаразы** ауп. README насгьы Colab UI **183 active ISO 639 Set 1** бызшәақәа рыла иҟоуп (`sh` аламкәа).

Англыз бызшәа (`en`) каноникатә хыҵхырҭоуп. Иапон бызшәа (`ja`) гәаҭоу еиҭагауп, `README.md` ахь иагоуп. Егьырҭ 181 бызшәа англыз аҟынтә еиҭагоуп.

## Азгәаҭақәа

- GPU аҟамзар атетрад аангылоит.
- Раԥхьатәи алагамҭазы NeMo насгьы ~1.29 GB амодел ҭагалахоит.
- Абжьы ду хәҭа-хәҭала ишаны аус адулахоит.

## Каноникатә хыҵхырҭеи аԥҵареи

Canonical а翻訳 зылшо sources:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` каноникатә ҭыхымҭоуп. `locales/ja.json` гәаҭоу иапон еиҭагауп.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Аиҭагара аиқәыршәара CI аҟынтә иалкаауп.

## Алицензиа

Ари арепозитори MIT лицензиа аҵаҟа иҟоуп. Third Intelligence амодель ара еиҭашам, **Apache-2.0** аҵаҟа иҟоуп. Егьырҭ ахьыԥшрақәа рхатәы лицензиақәа рымоуп.
