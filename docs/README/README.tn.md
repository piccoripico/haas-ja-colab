# Haas Japanese Colab

Buka ya Google Colab ya go kwala modumo le bidio ya Sejapane ka **Haas-ja-v1.5** ya Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_tn.ipynb)

## Dipharologantsho

- **Mahala:** E dira mo tikologong ya mahala ya GPU ya Google Colab.
- **ASR ya Sejapane:** E dirisa [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters) e e nang le maatla a a tokafaditsweng a go emelana le modumo le matshwao a puiso.
- **Mekgwa ya dipholo:** Tlhopha magareng ga `intended` (ya tlwaelo) le `verbatim`.
- **Mokgwa wa go itebaganya:** Tsenya modumo wa sekai (0.5–60 s) wa mmui a le mongwe go itebaganya le ene fa mantswe a tlhakatlhakana.
- **Tlotlofoko e e kgethegileng:** Nonotsha maina le mareo a thekenoloji ka mekgwa ya go bala.
- **Enjene e e bonako ya boitlhophelo:** `USE_FAST_ENGINE` ke `False` ka tlwaelo; e bule mo ditirong tse ditelele kgotsa tse dintsi (~metsotso e 2 compilation ya ntlha mo Colab T4).
- **Matshwao a nako le di-subtitle:** `subtitle` e dira SRT ka melelwane e e fopholediwang; `none` e tima nako.
- **Difaele tse ditelele:** E tshegetsa le difaele tse ditelele tsa modumo le bidio.
- **Tshegetso ya Google Drive:** Tsenya ka tlhamalalo kgotsa bala mo Google Drive; ZIP e ka bolokiwa mo Drive.
- **Dipholo tse dintsi:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest le ZIP.

## Mokgwa wa go e dirisa

1. Tlhopha `INPUT_MODE` mo **1. Settings** o bo o fetole dipeo tse dingwe fa go tlhokega.
2. Tlhopha **Runtime → Run all**.
3. Ka `INPUT_MODE = "upload"`, tlhopha difaele mo **2. File selection / Google Drive mount**.
4. ZIP e tla kopololwa ka bo yone fa tiro e wela.

## Mokgwa wa dipholo, focus mode le tlotlofoko e e kgethegileng

- `OUTPUT_STYLE`: `intended` (ya tlwaelo) mokwalo o o phepa; `verbatim` lefoko ka lefoko.
- `USE_FAST_ENGINE`: fa e le `True`, e bula `haas_asr.fast.accelerate(model)` (`False` ka tlwaelo).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: tlogela go se na sepe go tsenya 0.5–60 s mo karolong ya 2 kgotsa naya tsela mo MyDrive (kgotsa tsela e e feletseng).
- `CUSTOM_VOCABULARY`: tsenya `Term=reading1,reading2; Term2=reading` (puiso gantsi e mo kana; `=reading` ke boitlhophelo).

## Mekgwa ya matshwao a nako

- `none`: ga go na tshedimosetso ya nako.
- `subtitle`: SRT e e nang le dinako tse di fopholediwang tsa tshimologo/bokhutlo tsa dikarolo (e seng lefoko ka lefoko).

## Decoder

Haas-ja-v1.5 e dirisa TDT fela; CTC ga e yo.

## Difaele tse ditelele

`CHUNK_SECONDS` e laola boleele jwa dikarolo tsa mo teng mo difaeleng tse ditelele. Boleng jwa tlwaelo bo rotloediwa mo mabakeng a mantsi.

## UI ya dipuo tse dintsi

Motlhala wa ASR ka boone ke wa **Sejapane fela**. Thanolo ya README le Colab UI e akaretsa **dipuo tsotlhe tse 183 tse di dirang tsa ISO 639 Set 1** (ntle le `sh`).

Sekgoa (`en`) ke motswedi o mogolo wa thanolo. Sejapane (`ja`) ke thanolo e e sekasekilweng mme e kopilwe jaaka `README.md`. Dipuo tse dingwe tse 181 di ranotswe go tswa mo Sekgoeng.

## Dintlha

- Buka e tla ema fa go se na GPU.
- Tiriso ya ntlha e kopolola NeMo le motlhala (~1.29 GB).
- Modumo o moleele o dirwa ka dikarolo mo teng.

## Motswedi o mogolo le go tlhagisa

Metswedi ya konokono e e ka ranolwang:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` ke khopi ya mantlha. Sejapane se bolokiwa mo `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Tlhokomelo ya dithanolo e kgaogantswe le CI ya tlwaelo.

## Laesense

Bobolokelo jono bo mo tlase ga Laesense ya MIT. Motlhala wa Third Intelligence ga o anamisiwe gape fano mme o mo tlase ga **Apache-2.0**. Didirisiwa tse dingwe di boloka dilaesense tsa tsone.
