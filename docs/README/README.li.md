# Haas Japanese Colab

Google Colab-notitiebook óm Japanse audio en video te transcribere mit **Haas-ja-v1.5** van Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_li.ipynb)

## Functies

- **Gratis:** Luip op de gratis GPU-runtime van Google Colab.
- **Japanse ASR:** Gebroek [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters) mit verbaeterde ruisbestendigheid en interpunctie.
- **Oetveursjtile:** Sjakel tösse `intended` (sjtandaard) en `verbatim`.
- **Focusmodus:** Gief 'n referentieclip van 0.5–60 s van eine sjpraeker óm op häöm te focussen bie euverlappende sjtömme.
- **Aangepasde wäördesjat:** Versjterk name en technische terme mit optionele laeswieze.
- **Optionele sjnelle motor:** `USE_FAST_ENGINE` is sjtandaard `False`; zèt aan veur lang of batch-take (~2 minute ierste compilatie op Colab T4).
- **Tiedsjtempels en óngertitels:** `subtitle` maak SRT mit globale segmentgrenze; `none` zèt tied oet.
- **Lang besjtande:** Verwirk ouch lang audio- en videobesjtande.
- **Google Drive-óngersjteuning:** Upload direk of laes oet Google Drive; 't oetveur-ZIP kèn op Drive waere opgesjlage.
- **Mierdere oetveur:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest en ZIP.

## Gebroek

1. Kees `INPUT_MODE` in **1. Settings** en pas anger insjtellinge aan es nuudig.
2. Kees **Runtime → Run all**.
3. Mit `INPUT_MODE = "upload"`, kees besjtande in **2. File selection / Google Drive mount**.
4. 't Oetveur-ZIP weurt automatisch gedownload nao afloep.

## Oetveursjtiel, focusmodus en aangepasde wäördesjat

- `OUTPUT_STYLE`: `intended` (sjtandaard) gief sjoene teks zónger opvölwäörd; `verbatim` transcribeert letterlik.
- `USE_FAST_ENGINE`: zèt `haas_asr.fast.accelerate(model)` aan bie `True` (`False` sjtandaard).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: laot laeg óm 0.5–60 s in sectie 2 te uploade of gief 'n paad ónger MyDrive (of absoluut).
- `CUSTOM_VOCABULARY`: veur `Term=reading1,reading2; Term2=reading` in (laeswieze meistal in kana; `=reading` is optioneel).

## Tiedsjtempelmodi

- `none`: gein tiedinformatie.
- `subtitle`: SRT mit globale begin-/eindtiede van sjtökke (gein wäördniveau).

## Decoder

Haas-ja-v1.5 gebroek allein TDT; CTC is neet besjikbaar.

## Lang besjtande

`CHUNK_SECONDS` bepaolt de doer van interne sjtökke veur lang besjtande. De sjtandaardwaerde weurt meistal aanbevole.

## Gelokaliseerde interface

't ASR-model zelf is **allein veur Japans**. De lokalisatie van README en Colab-UI dèk alle **183 actieve tale van ISO 639 Set 1** (`sh` oetgesjlaote).

Ingels (`en`) is de kanonieke vertaalbrón. Japans (`ja`) is 'n gecontroleerde vertaling en weurt gekopieerd es `README.md`. De anger 181 tale zeen vertaald oet 't Ingels.

## Opmèrkinge

- 't Notitiebook sjtop es gein GPU besjikbaar is.
- D'n ierste kier waere NeMo en 't model (~1.29 GB) gedownload.
- Lang audio weurt in interne sjtökke verwirk.

## Kanonieke brón en generatie

Canonieke vertaolbare brónne:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` is de gesynchroniseerde kanonieke kopie. Japans weurt óngerhaje in `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Vertaalóngerhaud is gesjeie van gewoene CI.

## Licentie

Dees repository vèlt ónger de MIT-licentie. 't Third Intelligence-model wurt hie neet opnuuj verspreid en vèlt ónger **Apache-2.0**. Aafhenkelikhede van derden behaje hun eige licenties.
