# Haas Japanese Colab

Google Colab-notabók til niðurskriving av japanskum ljóði og video við **Haas-ja-v1.5** frá Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_fo.ipynb)

## Eginleikar

- **Ókeypis:** Koyrir í ókeypis GPU-umhvørvinum hjá Google Colab.
- **Japanskt ASR:** Brúkar [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parametrir) við betri mótstøðuføri móti larmi og betri teknseting.
- **Úttaksstílar:** Skift millum `intended` (sjálvsett) og `verbatim`.
- **Fokusstøða:** Gev eitt tilvísingarklipp á 0.5–60 s av einum talara fyri at savna um hann, tá røddir skarast.
- **Egin orðalisti:** Styrk nøvn og fakheiti við valfríum lesiháttum.
- **Valfríur skjótur motorur:** `USE_FAST_ENGINE` er `False` sum sjálvsett; tendra til langar ella nógvar fílur (~2 minuttir fyrsta kompilering á Colab T4).
- **Tíðarstempul og undirtekstir:** `subtitle` ger SRT við tilnærmaðum brotamørkum; `none` sløkkir tíð.
- **Langar fílur:** Viðger eisini langar ljóð- og videofílur.
- **Google Drive-stuðul:** Legg upp beinleiðis ella les úr Google Drive; úttaks-ZIP kann goymast í Drive.
- **Fleiri úttøk:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest og ZIP.

## Nýtsla

1. Vel `INPUT_MODE` í **1. Settings** og tillaga aðrar stillingar um neyðugt.
2. Vel **Runtime → Run all**.
3. Við `INPUT_MODE = "upload"`, vel fílur í **2. File selection / Google Drive mount**.
4. Úttaks-ZIP verður tikið niður sjálvvirkandi eftir viðgerð.

## Úttaksstílur, fokusstøða og egin orðalisti

- `OUTPUT_STYLE`: `intended` (sjálvsett) gevur reinan tekst uttan fylliorð; `verbatim` skrivar alt orðarætt.
- `USE_FAST_ENGINE`: tendrar `haas_asr.fast.accelerate(model)` tá `True` (`False` sjálvsett).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: lat vera tómt fyri at leggja upp 0.5–60 s í broti 2 ella gev leið undir MyDrive (ella fulla leið).
- `CUSTOM_VOCABULARY`: skriva `Term=reading1,reading2; Term2=reading` (lesihættir vanliga í kana; `=reading` kann latast burtur).

## Tíðarstempulstøður

- `none`: eingin tíðarupplýsing.
- `subtitle`: SRT við tilnærmaðum byrjanar-/endatíðum fyri brot (ikki orðastig).

## Dekodari

Haas-ja-v1.5 brúkar bert TDT; CTC er ikki tøkt.

## Langar fílur

`CHUNK_SECONDS` stýrir longdini á innanhýsis brotum. Sjálvsetta virðið verður viðmælt í flestu førum.

## Umsett brúkaramarkamót

ASR-modellið sjálvt er **bert fyri japanskt**. Umseting av README og Colab-UI fevnir um øll **183 virkin mál í ISO 639 Set 1** (uttan `sh`).

Enskt (`en`) er høvuðskelda fyri umseting. Japanskt (`ja`) er gjøgnumgingin umseting og verður avritað til `README.md`. Hini 181 málini eru umsett úr enskum.

## Viðmerkingar

- Notabókin steðgar, um eingin GPU er tøk.
- Fyrsta koyring tekur niður NeMo og modellið (~1.29 GB).
- Langt ljóð verður viðgjørt í innanhýsis brotum.

## Høvuðskelda og framleiðsla

Høvuðskeldur til umsetingar:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` er samstillaða høvuðsavritið. Japanskt verður hildið við líka í `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Umsetingarviðlíkahald er skilt frá vanligum CI.

## Loyvi

Henda goymslan er undir MIT-loyvinum. Third Intelligence-modellið verður ikki endurútgivið her og er undir **Apache-2.0**. Aðrar bundnar pakkar varðveita síni egnu loyvi.
