# Haas Japanese Colab

Mukanda wa Google Colab bua kufunda audio ne video bia Japon ne **Haas-ja-v1.5** wa Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_lu.ipynb)

## Malu a mushinga

- **Tshianana:** Udi wenza mudimu ku GPU runtime wa tshianana wa Google Colab.
- **ASR wa Japon:** Udi utumika ne [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters).
- **Mishindu ya kupatula:** Shintulula pankatshi pa `intended` (tshia kumpala) ne `verbatim`.
- **Focus mode:** Fila diyi dia tshilejilu (0.5–60 s) dia muakudi umue bua kufunda anu yeye.
- **Mushikankunde wa pa buawu:** Kolesha mena ne miaku ya tekiniki.
- **Mashini wa lubilu (dia kusungula):** `USE_FAST_ENGINE` udi `False` ku ntuadijilu; ku Colab T4 compilation ya kumpala ~2 minite.
- **Bimanyinu bia tshikondo ne subtitles:** `subtitle` udi wenza SRT; `none` udi ukanga tshikondo.
- **Bafishe bile:** Udi wenza mudimu ne bafishe bile bia audio ne video.
- **Diambuluisha dia Google Drive:** Tuma buludiludi anyi bala mu Google Drive; ZIP udi mua kulamibua mu Drive.
- **Dipatula dia bungi:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest ne ZIP.

## Mushindu wa kutumika

1. Sungula `INPUT_MODE` mu **1. Settings**.
2. Sungula **Runtime → Run all**.
3. Ne `INPUT_MODE = "upload"`, sungula bafishe mu **2. File selection / Google Drive mount**.
4. ZIP neapueke nkayende panyima pa mudimu.

## Mushindu wa kupatula, focus mode ne mushikankunde

- `OUTPUT_STYLE`: `intended` (tshia kumpala) mfundilu mutoke; `verbatim` anu muvuabi biakudibue.
- `USE_FAST_ENGINE`: padi `True`, udi ukangula `haas_asr.fast.accelerate(model)` (`False` ku ntuadijilu).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: leka tshianana bua kutuma 0.5–60 s mu tshitupa 2, anyi funda njila wa MyDrive.
- `CUSTOM_VOCABULARY`: funda `Term=reading1,reading2; Term2=reading` (`=reading` bua kusungula).

## Mishindu ya tshikondo

- `none`: kakuena malu a tshikondo.
- `subtitle`: SRT ne bikondo bia bitupa bia audio.

## Decoder

Haas-ja-v1.5 udi utumika anu ne TDT; CTC kena to.

## Bafishe bile

`CHUNK_SECONDS` udi ulombola bule bua bitupa munda. Tshia kumpala tshidi tshimpe misangu ya bungi.

## UI wa miakulu ya bungi

Model wa ASR udi **anu bua tshiakuidi tshia Japon**. Dikudimuna dia README ne Colab UI didi ne **miakulu 183 ya ISO 639 Set 1** (`sh` kayimu).

Anglais (`en`) ke mpokolo wa kumpala wa dikudimuna. Japon (`ja`) ndikudimuna ditangila ne didi `README.md`. Miakulu 181 mikuabu yakudimunibua ku Anglais.

## Malu a kumanya

- Mukanda newimane bikalaku kakuyi GPU.
- Musangu wa kumpala udi wangata NeMo ne model (~1.29 GB).
- Diyi dile didi dienzibua mu bitupa munda.

## Mpokolo ne dienza

Mishimi mikulu idi ya kukudimuna:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` ke mpokolo; `locales/ja.json` ndikudimuna dia Japon ditangila.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Dilama dia makudimuna didi ditapulula ne CI.

## License

Tshilaminu etshi tshidi muinshi mua dianyisha dia MIT. Model wa Third Intelligence kena upanangana kabidi apa to ne udi muinshi mua **Apache-2.0**. Bintu bikuabu bidi ne manyisha abi.
