# Haas Japanese Colab

Embo lya Google Colab okushanga omawi novideo mOshijapani no **Haas-ja-v1.5** ya Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_ng.ipynb)

## Oinima ya simana

- **Oshali:** Otali longo mo Google Colab free GPU runtime.
- **ASR yOshijapani:** Otali longitha [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters).
- **Omikalo dhokupititha:** Lulula pokati ka `intended` (otete) na `verbatim`.
- **Focus mode:** Yandja 0.5–60 s ewi lyomupopi gumwe opo ku shangwe ye awike.
- **Embo lyiitya:** Koleka omadhina niitya yopauteknika.
- **Oshilongitho shokweendelela (hogolola):** `USE_FAST_ENGINE` o-`False` potango; mo Colab T4 compilation yotango ~2 ominite.
- **Ethimbo no-subtitle:** `subtitle` otali shange SRT; `none` otali pate ethimbo.
- **Omafayela omale:** Otali longo omafayela omale omawi novideo.
- **Ekwafo lya Google Drive:** Tuma odirekta nenge lesha mo Google Drive; ZIP otayi vulu okukala mo Drive.
- **Oikupititha oyindji:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest na ZIP.

## Osho to li longitha

1. Hogolola `INPUT_MODE` mo **1. Settings**.
2. Hogolola **Runtime → Run all**.
3. Ngele `INPUT_MODE = "upload"`, hogolola omafayela mo **2. File selection / Google Drive mount**.
4. O-ZIP otayi kondo yo yene konima yiilonga.

## Omukalo gwokupititha, focus mode nembo lyiitya

- `OUTPUT_STYLE`: `intended` (otete) oshishangwa shayela; `verbatim` ngaashi sha popiwa.
- `USE_FAST_ENGINE`: ngele `True` otali egulula `haas_asr.fast.accelerate(model)` (`False` potango).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: etha po owala okutuma 0.5–60 s mo section 2, nenge shanga ondjila mo MyDrive.
- `CUSTOM_VOCABULARY`: shanga `Term=reading1,reading2; Term2=reading` (`=reading` ehogololo).

## Omikalo dethimbo

- `none`: kape na uuyelele wethimbo.
- `subtitle`: SRT nomathimbo giitopolwa.

## Decoder

Haas-ja-v1.5 otali longitha TDT ayike; CTC kayi po.

## Omafayela omale

`CHUNK_SECONDS` otali pangela uule wiitopolwa. Otete oyiwanawa olundji.

## UI yomalaka ogendji

Model ya ASR oyi li **kOshijapani alike**. Omatoloko ga README na Colab UI otaga kwatele mo **omalaka 183 ga ISO 639 Set 1** (`sh` inayi kwatelwa mo).

Oshiingilisha (`en`) osho onzo yotango yomatoloko. Oshijapani (`ja`) etoloko lya talwa nawa notali kala `README.md`. Omalaka 181 gamwe oga tolokwa okuza mOshiingilisha.

## Omalondodho

- Embo otali kanghama ngele kape na GPU.
- Oshikando shotango otashi kondo NeMo nomodel (~1.29 GB).
- Ewi ele ohali longwa miitopolwa meni.

## Onzo yotango nokushanga

Omithombo dhopamutemo dhi li mokutolokwa:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` onzo yotango; `locales/ja.json` etoloko lOshijapani lya talwa nawa.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Okupashukila omatoloko okwa topolwa ko CI.

## Elisensa

Ompungululo ndjika oyi li koshi yelisensa ya MIT. Model ya Third Intelligence itayi topolwa ishewe mpaka noyi li koshi ya **Apache-2.0**. Iilongitho yilwe oyi na omalisensa gayo yene.
