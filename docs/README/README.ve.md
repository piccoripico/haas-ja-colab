# Haas Japanese Colab

Bugu ya Google Colab ya u ṅwala mubvumo na vidio ya Tshijapani nga **Haas-ja-v1.5** ya Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_ve.ipynb)

## Zwipikwa

- **Mahala:** I shuma kha GPU runtime ya mahala ya Google Colab.
- **ASR ya Tshijapani:** I shumisa [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters).
- **Maitele a mvelelo:** Khethani vhukati ha `intended` (yo ḓoweleaho) na `verbatim`.
- **Focus mode:** Dzhenisani mubvumo wa tsumbo (0.5–60 s) wa muambi muthihi uri u livhe khae fhedzi.
- **Ṱhalusamaipfi yaṋu:** Khwaṱhisani madzina na maipfi a thekhiniki.
- **Inzhini ya u ṱavhanya (ya u khetha):** `USE_FAST_ENGINE` ndi `False` mathomoni; kha Colab T4 compilation ya u thoma ~minethe 2.
- **Zwiga zwa tshifhinga na dzisubtitle:** `subtitle` i ita SRT; `none` i vala tshifhinga.
- **Faela ndapfu:** I tikedza na faela ndapfu dza mubvumo na vidio.
- **Thikhedzo ya Google Drive:** Rumelani nga tshoṱhe kana ni vhale kha Google Drive; ZIP i nga vhulungwa kha Drive.
- **Mvelelo nnzhi:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest na ZIP.

## Mashumisele

1. Khethani `INPUT_MODE` kha **1. Settings**.
2. Khethani **Runtime → Run all**.
3. Nga `INPUT_MODE = "upload"`, khethani faela kha **2. File selection / Google Drive mount**.
4. ZIP i ḓo dzheniswa nga yone ine mushumo wo fhela.

## Maitele a mvelelo, focus mode na ṱhalusamaipfi

- `OUTPUT_STYLE`: `intended` (yo ḓoweleaho) maṅwalwa o kunaho; `verbatim` ipfi nga ipfi.
- `USE_FAST_ENGINE`: musi i `True`, i vula `haas_asr.fast.accelerate(model)` (`False` mathomoni).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: litshani hu si na tshithu u rumela 0.5–60 s kha tshipiḓa tsha 2, kana ni ṅwale nḓila kha MyDrive.
- `CUSTOM_VOCABULARY`: ṅwalani `Term=reading1,reading2; Term2=reading` (`=reading` ya u khetha).

## Maitele a tshifhinga

- `none`: a hu na mafhungo a tshifhinga.
- `subtitle`: SRT i re na zwifhinga zwa u thoma/u fhela zwa zwipiḓa.

## Decoder

Haas-ja-v1.5 i shumisa TDT fhedzi; CTC a i ho.

## Faela ndapfu

`CHUNK_SECONDS` i langa vhulapfu ha zwipiḓa nga ngomu. Tshivhalo tsho ḓoweleaho tshi themendelwa kanzhi.

## UI ya nyambo nnzhi

Model ya ASR ndi ya **Tshijapani fhedzi**. Ṱhalutshedzo ya README na Colab UI i katela **nyambo dzoṱhe dza 183 dza ISO 639 Set 1** (`sh` a i ho).

Luisimane (`en`) ndi tshisima tshihulwane tsha ṱhalutshedzo. Tshijapani (`ja`) ndi ṱhalutshedzo yo sedzwaho nahone i vha `README.md`. Dzinwe nyambo dza 181 dzo ṱalutshedzelwa u bva kha Luisimane.

## Nḓivhadzo

- Bugu i ḓo ima arali hu si na GPU.
- Lwa u thoma i dzhenisa NeMo na model (~1.29 GB).
- Mubvumo mulapfu u shumwa nga zwipiḓa nga ngomu.

## Tshisima tshihulwane na u ita

Zwiko zwa ndeme zwine zwa nga ṱalutshedzwa:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` ndi kopi ya tshisima; `locales/ja.json` ndi ṱhalutshedzo ya Tshijapani yo sedzwaho.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

U ṱhogomela ṱhalutshedzo zwo fhambanywa na CI yo ḓoweleaho.

## Laisentsi

Tshisima itshi tshi fhasi ha Laisentsi ya MIT. Model ya Third Intelligence a i phaḓaladzwi hafhu hafha nahone i fhasi ha **Apache-2.0**. Zwiṅwe zwishumiswa zwi vhulunga dzilaisentsi dzazwo.
