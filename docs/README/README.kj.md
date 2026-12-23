# Haas Japanese Colab

Embo la Google Colab okushanga omawi novideo mOshijapani no **Haas-ja-v1.5** ya Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_kj.ipynb)

## Oinima ya fimana

- **Oshali:** Otali longo mo Google Colab free GPU runtime.
- **ASR yOshijapani:** Otali longifa [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters).
- **Omikalo dokupitifa:** Lulula pokati ka `intended` (otete) na `verbatim`.
- **Focus mode:** Yandja 0.5–60 s ewi lomupopi umwe opo ku shangwe ye aeke.
- **Embo leendjovo:** Koleka omadina neendjovo dopauteknika.
- **Oshilongifo shokweendelela (toorora):** `USE_FAST_ENGINE` o-`False` potete; mo Colab T4 compilation yotete ~2 omunute.
- **Eefimbo no-subtitle:** `subtitle` otali shange SRT; `none` otali pate efimbo.
- **Omafayela male:** Otali longo omafayela male omawi novideo.
- **Ekwafo la Google Drive:** Tuma odirekta ile lesha mo Google Drive; ZIP otai dulu okukala mo Drive.
- **Oikupitifa ihapu:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest na ZIP.

## Osho to li longifa

1. Hoolola `INPUT_MODE` mo **1. Settings**.
2. Hoolola **Runtime → Run all**.
3. Ngeenge `INPUT_MODE = "upload"`, hoolola omafayela mo **2. File selection / Google Drive mount**.
4. O-ZIP otai kondo yo yene konima yoilonga.

## Omukalo wokupitifa, focus mode nembo leendjovo

- `OUTPUT_STYLE`: `intended` (otete) oshishangwa shayela; `verbatim` ngaashi sha popiwa.
- `USE_FAST_ENGINE`: ngeenge `True` otali patulula `haas_asr.fast.accelerate(model)` (`False` potete).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: efa po pamwe okutuma 0.5–60 s mo section 2, ile shanga ondjila mo MyDrive.
- `CUSTOM_VOCABULARY`: shanga `Term=reading1,reading2; Term2=reading` (`=reading` ehoololo).

## Omikalo deefimbo

- `none`: kape na ouyelele wefimbo.
- `subtitle`: SRT neefimbo doitukulwa.

## Decoder

Haas-ja-v1.5 otali longifa TDT aike; CTC kai po.

## Omafayela male

`CHUNK_SECONDS` otali pangela oule woitukulwa. Otete oiwa luhapu.

## UI yomalaka mahapu

Model ya ASR oi li **kOshijapani alike**. Omatoloko wa README na Colab UI otaa kwatele mo **omalaka 183 ya ISO 639 Set 1** (`sh` inai kwatelwa mo).

Oshiingilisha (`en`) osho odjo yotete yomatoloko. Oshijapani (`ja`) etoloko la talwa nawa ndele tali kala `README.md`. Omalaka 181 makwao okwa tolokwa okuza mOshiingilisha.

## Omalondwelo

- Embo otali kanghama ngeenge kape na GPU.
- Oshikando shotete otashi kondo NeMo nomodel (~1.29 GB).
- Ewi lile ohali longwa moitukulwa meni.

## Odjo yotete nokushanga

Omithombo dhopamutemo dhi li mokutolokwa:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` odjo yotete; `locales/ja.json` etoloko lOshijapani la talwa nawa.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Okupashukila omatoloko okwa tukulwa ko CI.

## Elisensa

Ombaanga ei oyi li koshi yelisensa ya MIT. Model ya Third Intelligence itai tandavelifwa vali apa noyi li koshi ya **Apache-2.0**. Oilongifo ikwao oi na omalisensa ayo vene.
