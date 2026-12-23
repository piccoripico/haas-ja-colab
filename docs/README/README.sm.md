# Haas Japanese Colab

Tusi Google Colab e liu ai leo ma vitiō Iapani i tusitusiga ma le **Haas-ja-v1.5** a le Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_sm.ipynb)

## Vaega Taua

- **E leai se totogi:** E galue i le GPU runtime e leai se totogi a le Google Colab.
- **ASR Iapani:** E fa'aaogā le [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters) ua fa'aleleia le tete'e i le pisa ma fa'ailoga tusitusiga.
- **Sitaili o tusitusiga:** Suia i le va o le `intended` (masani) ma le `verbatim`.
- **Focus mode:** Tu'u mai se fasi leo (0.5–60 s) o se failauga e to'atasi e taula'i ai ia te ia pe a fefiloi leo.
- **Lisi o upu fa'apitoa:** Fa'amalosia igoa ma upu fa'apitoa ma faitauga.
- **Inisini vave (filifiliga):** `USE_FAST_ENGINE` e `False` i le amataga; ki mo faila uumi po'o faila e tele (~2 minute compilation muamua i Colab T4).
- **Fa'ailoga taimi ma subtitles:** `subtitle` e fausia ai le SRT; `none` e tapē ai le taimi.
- **Faila uumi:** E mafai ona fa'agasolo faila uumi leo ma vitiō.
- **Lagolago Google Drive:** La'u sa'o pe faitau mai Google Drive; e mafai ona teu le ZIP i Drive.
- **Tele ituaiga faila:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest ma ZIP.

## Auala e Fa'aaogā ai

1. Filifili le `INPUT_MODE` i le **1. Settings** ma fetu'una'i isi fa'atulagaga.
2. Filifili le **Runtime → Run all**.
3. Fa'atasi ma `INPUT_MODE = "upload"`, filifili faila i le **2. File selection / Google Drive mount**.
4. E otometi lava ona la'u mai le ZIP pe a mae'a.

## Sitaili o tusitusiga, focus mode ma le lisi o upu fa'apitoa

- `OUTPUT_STYLE`: `intended` (masani) tusitusiga mamā; `verbatim` e pei lava ona tautala mai.
- `USE_FAST_ENGINE`: pe a `True` e ki ai le `haas_asr.fast.accelerate(model)` (`False` i le amataga).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: tu'u avanoa e la'u ai 0.5–60 s i le vaega 2, pe tusi le ala i MyDrive.
- `CUSTOM_VOCABULARY`: tusi `Term=reading1,reading2; Term2=reading` (faitauga e masani i le kana; `=reading` e filifiliga).

## Faiga o taimi

- `none`: leai se fa'amatalaga taimi.
- `subtitle`: SRT ma taimi fa'atatau o vaega (lē o upu ta'itasi).

## Decoder

Haas-ja-v1.5 e na'o le TDT e fa'aaogā; e leai se CTC.

## Faila uumi

`CHUNK_SECONDS` e pulea le umi o vaega laiti i totonu. O le numera masani e fautuaina i le tele o taimi.

## UI i gagana eseese

O le ASR lava ia e **mo na'o le gagana Iapani**. O fa'aliliuga o le README ma le Colab UI e aofia uma ai **gagana galulue e 183 o le ISO 639 Set 1** (e leai le `sh`).

Fa'aperetania (`en`) o le puna autū o fa'aliliuga. Iapani (`ja`) o le fa'aliliuga ua iloiloina ma fa'aaogā e fai ma `README.md`. O isi gagana e 181 na fa'aliliuina mai le Fa'aperetania.

## Fa'amanatu

- E taofi le tusi pe a leai se GPU.
- O le taimi muamua e la'u mai ai le NeMo ma le fa'ata'ita'iga (~1.29 GB).
- O leo uumi e galue i vaega laiti i totonu.

## Puna autū ma le fausiaina

Punaoa autū e mafai ona faaliliuina:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` o le kopi autū. O le gagana Iapani o lo'o i le `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

O le tausiga o fa'aliliuga e vavaeeseina mai le CI masani.

## Laisene

O lenei teugāfaila o lo'o i lalo o le Laisene MIT. E lē o toe tufatufaina atu le fa'ata'ita'iga a le Third Intelligence iinei ma o lo'o i lalo o le **Apache-2.0**. O isi vaega fa'alagolago e tumau i a latou lava laisene.
