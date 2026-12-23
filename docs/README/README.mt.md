# Haas Japanese Colab

Notebook ta' Google Colab biex tittraskrivi awdjo u vidjo bil-Ġappuniż b'**Haas-ja-v1.5** ta' Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_mt.ipynb)

## Karatteristiċi

- **B'xejn:** Jaħdem fuq il-GPU b'xejn ta' Google Colab.
- **ASR Ġappuniż:** Juża [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parametri) b'reżistenza mtejba għall-istorbju u punteġġjatura aħjar.
- **Stili ta' output:** Aqleb bejn `intended` (awtomatiku) u `verbatim`.
- **Modalità fokus:** Ipprovdi klipp ta' referenza (0.5–60 s) ta' kelliem wieħed biex tiffoka fuqu meta jikkoinċidu l-ilħna.
- **Vokabolarju personalizzat:** Saħħaħ ismijiet u termini tekniċi b'qari fakultattiv.
- **Magna veloċi fakultattiva:** `USE_FAST_ENGINE` huwa `False` b'mod awtomatiku; attiva għal xogħlijiet twal jew gruppi (~2 minuti għall-ewwel kompilazzjoni fuq Colab T4).
- **Timbri tal-ħin u sottotitli:** `subtitle` jiġġenera SRT b'limiti approssimattivi ta' segmenti; `none` itfi l-ħin.
- **Fajls twal:** Jipproċessa wkoll fajls twal ta' awdjo u vidjo.
- **Appoġġ Google Drive:** Tella' direttament jew aqra minn Google Drive; il-ZIP jista' jiġi ssejvjat f'Drive.
- **Diversi outputs:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest u ZIP.

## Użu

1. Agħżel `INPUT_MODE` f'**1. Settings** u aġġusta settings oħra jekk meħtieġ.
2. Agħżel **Runtime → Run all**.
3. B'`INPUT_MODE = "upload"`, agħżel fajls f'**2. File selection / Google Drive mount**.
4. Il-ZIP tal-output jitniżżel awtomatikament wara l-ipproċessar.

## Stil ta' output, modalità fokus u vokabolarju personalizzat

- `OUTPUT_STYLE`: `intended` (awtomatiku) jagħti test nadif mingħajr kliem żejjed; `verbatim` jittraskrivi kelma b'kelma.
- `USE_FAST_ENGINE`: jattiva `haas_asr.fast.accelerate(model)` meta jkun `True` (`False` awtomatiku).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: ħalli vojt biex ittella' klipp ta' 0.5–60 s fit-taqsima 2 jew agħti mogħdija taħt MyDrive (jew assoluta).
- `CUSTOM_VOCABULARY`: daħħal `Term=reading1,reading2; Term2=reading` (qari normalment bil-kana; `=reading` fakultattiv).

## Modalitajiet tat-timbri tal-ħin

- `none`: ebda informazzjoni tal-ħin.
- `subtitle`: SRT b'ħinijiet approssimattivi tal-bidu/tmiem tas-segmenti (mhux allinjament b'kelma).

## Dekoder

Haas-ja-v1.5 juża TDT biss; CTC mhux disponibbli.

## Fajls twal

`CHUNK_SECONDS` jikkontrolla t-tul tas-segmenti interni għal fajls twal. Il-valur awtomatiku huwa rakkomandat fil-biċċa l-kbira tal-każijiet.

## Interface lokalizzata

Il-mudell ASR innifsu huwa **għall-Ġappuniż biss**. Il-lokalizzazzjoni ta' README u Colab UI tkopri l-**183 lingwa attiva kollha ta' ISO 639 Set 1** (`sh` eskluża).

L-Ingliż (`en`) huwa s-sors kanoniku tat-traduzzjoni. Il-Ġappuniż (`ja`) huwa traduzzjoni riveduta u jiġi kkupjat bħala `README.md`. Il-181 lingwa l-oħra huma tradotti mill-Ingliż.

## Noti

- In-notebook jieqaf jekk ma jkunx hemm GPU.
- L-ewwel tħaddim iniżżel NeMo u l-mudell (~1.29 GB).
- Awdjo twil jiġi pproċessat f'segmenti interni, li jista' jaffettwa r-rikonoxximent fil-limiti.

## Sors kanoniku u ġenerazzjoni

Sorsi kanoniċi li jistgħu jiġu tradotti:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` huwa l-kopja kanonika sinkronizzata. Il-Ġappuniż jinżamm f'`locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Il-manutenzjoni tat-traduzzjonijiet hija separata minn CI ordinarja.

## Liċenzja

Dan ir-repożitorju huwa liċenzjat taħt il-Liċenzja MIT. Il-mudell ta' Third Intelligence mhux ridistribwit hawn u huwa rregolat minn **Apache-2.0**. Dipendenzi ta' partijiet terzi jżommu l-liċenzji tagħhom.
