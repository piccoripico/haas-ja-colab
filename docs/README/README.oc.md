# Haas Japanese Colab

Quasèrn Google Colab per transcrire l'àudio e la vidèo en japonés amb **Haas-ja-v1.5** de Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_oc.ipynb)

## Foncionalitats

- **Gratuit :** Fonciona sus la GPU gratuita de Google Colab.
- **ASR japonés :** Utiliza [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B paramètres) amb resisténcia al bruch e pontuacion melhoradas.
- **Estils de sortida :** Alternatz entre `intended` (per defaut) e `verbatim`.
- **Mòde fòcus :** Provesissètz un extrach de referéncia (0.5–60 s) d'un locutor per vos concentrar sus el quand las voses se superpausan.
- **Vocabulari personalizat :** Refortissètz los noms e tèrmes tecnics amb de lecturas opcionalas.
- **Motor rapid opcional :** `USE_FAST_ENGINE` es `False` per defaut ; activatz-lo pels tractaments longs o per lòts (~2 minutas de compilacion iniciala sus Colab T4).
- **Oradatatges e sostítols :** `subtitle` genèra un SRT amb de bòrnas aproximativas de segments ; `none` desactiva lo temps.
- **Fichièrs longs :** Tracta tanben los fichièrs longs d'àudio e de vidèo.
- **Supòrt Google Drive :** Mandatz dirèctament o legissètz dempuèi Google Drive ; lo ZIP de sortida pòt èsser enregistrat sus Drive.
- **Sortidas multiplas :** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest e ZIP.

## Utilizacion

1. Causissètz `INPUT_MODE` dins **1. Settings** e ajustatz los autres paramètres se cal.
2. Seleccionatz **Runtime → Run all**.
3. Amb `INPUT_MODE = "upload"`, causissètz los fichièrs dins **2. File selection / Google Drive mount**.
4. Lo ZIP de sortida se telecarga automaticament a la fin del tractament.

## Estil de sortida, mòde fòcus e vocabulari personalizat

- `OUTPUT_STYLE` : `intended` (per defaut) produís un tèxt net sens mots d'esitacion ; `verbatim` transcriu mot per mot.
- `USE_FAST_ENGINE` : activa `haas_asr.fast.accelerate(model)` quand es `True` (`False` per defaut).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH` : daissatz void per mandar un extrach (0.5–60 s) a la seccion 2 o indicatz un camin jos MyDrive (o absolut).
- `CUSTOM_VOCABULARY` : picatz `Term=reading1,reading2; Term2=reading` (lecturas generalament en kana ; `=reading` es opcional).

## Mòdes d'oradatatge

- `none` : cap d'informacion temporala.
- `subtitle` : SRT amb començament/fin aproximatius dels segments àudio (pas d'alinhament al mot).

## Descodador

Haas-ja-v1.5 utiliza sonque TDT ; CTC es pas disponible.

## Fichièrs longs

`CHUNK_SECONDS` contraròtla la durada dels segments intèrnes pels fichièrs longs. La valor per defaut es recomandada dins la màger part dels cases.

## Interfàcia localizada

Lo modèl ASR el meteis es **sonque pel japonés**. La localizacion del README e de l'interfàcia Colab cobrís totas las **183 lengas activas d'ISO 639 Set 1** (`sh` exclusa).

L'anglés (`en`) es la font canonica de traduccion. Lo japonés (`ja`) es una traduccion revisada e copiada coma `README.md`. Las autras 181 lengas son traduchas de l'anglés.

## Nòtas

- Lo quasèrn s'arrèsta se cap de GPU es pas disponible.
- La primièra execucion telecarga NeMo e lo modèl (~1.29 GB).
- L'àudio long es tractat per segments intèrnes, çò que pòt influenciar la reconeissença a las bòrnas.

## Font canonica e generacion

Fonts canonicas tradusiblas:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` es la còpia canonica sincronizada. Lo japonés es mantengut dins `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

La mantenença de las traduccions es separada de la CI ordinària.

## Licéncia

Aqueste depaus es jos licéncia MIT. Lo modèl de Third Intelligence es pas redistribuït aicí e relèva d'**Apache-2.0**. Las dependéncias tèrças consèrvan lors pròprias licéncias.
