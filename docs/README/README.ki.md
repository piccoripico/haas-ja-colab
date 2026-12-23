# Haas Japanese Colab

Ibuku rĩa Google Colab rĩa kwandĩka mũgambo na video cia Kĩjapani na **Haas-ja-v1.5** kuuma Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_ki.ipynb)

## Maũndũ manene

- **Tũhũ:** Rĩrutaga wĩra harĩ GPU runtime ya tũhũ ya Google Colab.
- **ASR ya Kĩjapani:** Rĩhũthagĩra [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters).
- **Mĩthemba ya maandĩko:** Garũrĩra gatagatĩ ka `intended` (ya mbere) na `verbatim`.
- **Focus mode:** Ikĩra mũgambo wa 0.5–60 s wa mwaria ũmwe nĩgetha ũrũmĩrĩre o we tu.
- **Ciugo ciaku mwene:** Tĩtĩrithia marĩĩtwa na ciugo cia kĩũgo.
- **Injini ya ihenya (gũthuura):** `USE_FAST_ENGINE` nĩ `False` mbere; harĩ Colab T4 compilation ya mbere ~2 ndagĩka.
- **Mahinda na subtitles:** `subtitle` ĩthondekaga SRT; `none` ĩhoragia mahinda.
- **Faili ndaihu:** Ĩrutaga wĩra na faili ndaihu cia mũgambo na video.
- **Ũteithio wa Google Drive:** Tũma ĩmwe kwa ĩmwe kana ũthome kuuma Google Drive; ZIP no ĩigwo Drive.
- **Maumĩrĩra maingĩ:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest na ZIP.

## Ũrĩa ĩhũthagĩrwo

1. Thuura `INPUT_MODE` harĩ **1. Settings**.
2. Thuura **Runtime → Run all**.
3. Harĩ `INPUT_MODE = "upload"`, thuura faili harĩ **2. File selection / Google Drive mount**.
4. ZIP ĩgũtũmwo o yene wĩra warĩka.

## Mũthemba wa maandĩko, focus mode na ciugo ciaku mwene

- `OUTPUT_STYLE`: `intended` (ya mbere) maandĩko matheru; `verbatim` o ta ũrĩa kwario.
- `USE_FAST_ENGINE`: rĩrĩa ĩrĩ `True` ĩhingũraga `haas_asr.fast.accelerate(model)` (`False` mbere).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: tiga hatarĩ kĩndũ nĩgetha ũtũme 0.5–60 s gĩcunjĩ-inĩ kĩa 2, kana wandĩke njĩra ya MyDrive.
- `CUSTOM_VOCABULARY`: andĩka `Term=reading1,reading2; Term2=reading` (`=reading` ya gũthuura).

## Mĩthemba ya mahinda

- `none`: gũtirĩ ũhoro wa mahinda.
- `subtitle`: SRT na mahinda ma icunjĩ.

## Decoder

Haas-ja-v1.5 ĩhũthagĩra o TDT tu; CTC ndĩrĩ ho.

## Faili ndaihu

`CHUNK_SECONDS` ĩtũmaga ũraihu wa icunjĩ. Mũigana wa mbere nĩ mwega kaingĩ.

## UI ya thiomi nyingĩ

Model ya ASR nĩ ya **Kĩjapani tu**. Ũtaũri wa README na Colab UI ũhumbĩrĩte **thiomi ciothe 183 cia ISO 639 Set 1** (`sh` ĩtarĩ ho).

Kĩngeretha (`en`) nĩ kĩhumo kĩa mbere kĩa ũtaũri. Kĩjapani (`ja`) nĩ ũtaũri ũrĩa ũrorĩtwo na ũkandĩkwo `README.md`. Thiomi 181 ingĩ itaũrĩtwo kuuma Kĩngeretha.

## Menyerera

- Ibuku rĩrũgamaga angĩkorwo gũtirĩ GPU.
- Rĩita rĩa mbere rĩrutaga NeMo na model (~1.29 GB).
- Mũgambo mũraihu ũrutagwo wĩra na icunjĩ.

## Kĩhumo na ũthondeki

Mĩthĩingi ya mbere ya gũtaũrwo:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` nĩ kĩhumo; `locales/ja.json` nĩ ũtaũri wa Kĩjapani ũrĩa ũrorĩtwo.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Ũmenyereri wa ũtaũri nĩ mũgayanie na CI.

## Rũtha

Kĩgĩna gĩkĩ kĩrĩ rungu rwa rũtha rwa MIT. Model ya Third Intelligence ndĩgaayagwo rĩngĩ haha na ĩrĩ rungu rwa **Apache-2.0**. Indo ingĩ irĩ na marũtha maacio.
