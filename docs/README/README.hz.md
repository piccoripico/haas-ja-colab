# Haas Japanese Colab

Embo ra Google Colab okutjanga omaraka nozovideo zOtjijapana no **Haas-ja-v1.5** ya Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_hz.ipynb)

## Oviungurwa

- **Otyali:** Ri ungura mo Google Colab free GPU runtime.
- **ASR yOtjijapana:** Ri ungurisa [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters).
- **Omihoko vyokupitisa:** Pindura pokati ka `intended` (otjitenga) na `verbatim`.
- **Focus mode:** Yandja 0.5–60 s oraka rwomuhungire umwe okutjanga ye erike.
- **Embo romambo roye:** Kurisa omana nomambo wotjitekniki.
- **Omuungurisi omupupuruke (toorora):** `USE_FAST_ENGINE` o-`False` poutenga; mo Colab T4 compilation ondenga ~2 ominute.
- **Oruveze no-subtitle:** `subtitle` i ungura SRT; `none` i pata oruveze.
- **Omafayela omare:** Ri ungura omafayela omare womaraka nozovideo.
- **Ombatero ya Google Drive:** Yandja omafayela poo lesa okuza mo Google Drive; ZIP i yenena okutuurungwa mo Drive.
- **Ovipitisiwa ovingi:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest na ZIP.

## Omuano wokuungurisa

1. Toorora `INPUT_MODE` mo **1. Settings**.
2. Toorora **Runtime → Run all**.
3. Indu `INPUT_MODE = "upload"`, toorora omafayela mo **2. File selection / Google Drive mount**.
4. O-ZIP mai kohoerwa oini kombunda yotjiungura.

## Omuano wokupitisa, focus mode, nembo romambo

- `OUTPUT_STYLE`: `intended` (otjitenga) omatjangero omakohoke; `verbatim` tjimuna pwa hungirwa.
- `USE_FAST_ENGINE`: tji ya kara `True`, i paturura `haas_asr.fast.accelerate(model)` (`False` poutenga).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: esa ongombo okuyandja 0.5–60 s mo section 2, poo tjanga ondjira mo MyDrive.
- `CUSTOM_VOCABULARY`: tjanga `Term=reading1,reading2; Term2=reading` (`=reading` otjihorokwa).

## Omihoko vyoruveze

- `none`: kapena ondjivisiro yoruveze.
- `subtitle`: SRT noruveze rwovitupa.

## Decoder

Haas-ja-v1.5 i ungurisa TDT erike; CTC kai po.

## Omafayela omare

`CHUNK_SECONDS` i tungurura oure wovitupa. Otjitenga tji ri nawa potuingi.

## UI yomaraka omengi

Model ya ASR o-**Otjijapana erike**. Omapinduriro wa README na Colab UI ye kovera **omaraka 183 ya ISO 639 Set 1** (`sh` ya isewa mo).

Otjiingirisa (`en`) otji ri ombutiro yomapinduriro. Otjijapana (`ja`) omapinduriro nga tarwa na ye kara `README.md`. Omaraka 181 warwe ya pindurwa okuza mOtjiingirisa.

## Omatjivisiro

- Embo mari kurama indu GPU tji i hi po.
- Otyikando otjitenga mai kohoere NeMo nomodel (~1.29 GB).
- Oraka orure ru ungurwa movitupa moukoto.

## Ombutiro nomaunguriro

Ovinyakurwa vyokutja mbi mavi tjindjwa:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` otji ri ombutiro; `locales/ja.json` omapinduriro wOtjijapana nga tarwa.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Omatungururiro womapinduriro ye panguka ko CI.

## Elisensa

Orutjandja ndwi ru ri kehi yelisensa ya MIT. Model ya Third Intelligence kai rire okutukulwa rukwao mba nu i ri kehi ya **Apache-2.0**. Oviyandja vyarwe vi na omalisensa wavyo ovene.
