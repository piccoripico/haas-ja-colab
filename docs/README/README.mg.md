# Haas Japanese Colab

Kahie Google Colab handikana feo sy horonan-tsary amin'ny teny Japoney amin'ny **Haas-ja-v1.5** avy amin'ny Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_mg.ipynb)

## Endri-javatra

- **Maimaim-poana:** Mandeha amin'ny GPU maimaim-poana an'ny Google Colab.
- **ASR teny Japoney:** Mampiasa [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B paramètres) nohatsaraina ny fanoherana tabataba sy mari-piatoana.
- **Fomba fanoratana:** Mifidiana eo amin'ny `intended` (mahazatra) sy `verbatim`.
- **Maody fifantohana:** Omeo santionan-feo 0.5–60 s an'ny mpiteny iray mba hifantohana aminy rehefa mifangaro ny feo.
- **Voambolana manokana:** Hanamafisana ny anarana sy teny teknika miaraka amin'ny famakiana.
- **Motera haingana (safidy):** `USE_FAST_ENGINE` dia `False` amin'ny voalohany; velomy ho an'ny rakitra lava na maro (~2 minitra ny famoriana voalohany amin'ny Colab T4).
- **Mari-potoana sy dikanteny ambany:** `subtitle` dia mamorona SRT amin'ny fetr'ora manakaiky; `none` dia manafoana ny fotoana.
- **Rakitra lava:** Mahazaka rakitra feo sy horonan-tsary lava koa.
- **Fanohanana Google Drive:** Ampidiro mivantana na vakio avy amin'ny Google Drive; azo tehirizina ao amin'ny Drive ny ZIP.
- **Vokatra maro:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest ary ZIP.

## Fampiasana

1. Fidio ny `INPUT_MODE` ao amin'ny **1. Settings** ary ovay ny toe-javatra hafa raha ilaina.
2. Fidio ny **Runtime → Run all**.
3. Amin'ny `INPUT_MODE = "upload"`, fidio ny rakitra ao amin'ny **2. File selection / Google Drive mount**.
4. Misintona ho azy ny ZIP vokatra rehefa vita ny asa.

## Fomba fanoratana, maody fifantohana ary voambolana manokana

- `OUTPUT_STYLE`: `intended` (mahazatra) dia manome soratra madio tsy misy teny fameno; `verbatim` dia mandika ara-bakiteny.
- `USE_FAST_ENGINE`: mamelona ny `haas_asr.fast.accelerate(model)` rehefa `True` (`False` amin'ny voalohany).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: avelao ho banga mba hampidirana 0.5–60 s ao amin'ny fizarana 2, na manorata lalana ao amin'ny MyDrive (na lalana feno).
- `CUSTOM_VOCABULARY`: ampidiro `Term=reading1,reading2; Term2=reading` (famakiana matetika amin'ny kana; azo avela ny `=reading`).

## Maody mari-potoana

- `none`: tsy misy fampahalalana fotoana.
- `subtitle`: SRT misy fotoana fanombohana/famaranana manakaiky ny ampahany (tsy isaky ny teny).

## Decoder

Haas-ja-v1.5 dia mampiasa TDT ihany; tsy misy ny CTC.

## Rakitra lava

`CHUNK_SECONDS` dia mifehy ny halavan'ny ampahany anatiny ho an'ny rakitra lava. Ny sanda mahazatra no soso-kevitra amin'ny ankamaroan'ny toe-javatra.

## Fampisehoana amin'ny fiteny maro

Ny modely ASR dia **ho an'ny teny Japoney ihany**. Ny fandikana ny README sy ny Colab UI dia mahafaoka ny **fiteny 183 mavitrika ao amin'ny ISO 639 Set 1** (ankoatra ny `sh`).

Ny teny Anglisy (`en`) no loharano fototra. Ny teny Japoney (`ja`) dia dikanteny voamarina ary adika ho `README.md`. Ny fiteny 181 hafa dia nadika avy amin'ny teny Anglisy.

## Fanamarihana

- Mijanona ny kahie raha tsy misy GPU.
- Ny fandehanana voalohany dia misintona ny NeMo sy ny modely (~1.29 GB).
- Zaraina ho ampahany anatiny ny feo lava, izay mety hisy fiantraikany eo amin'ny sisiny.

## Loharano fototra sy famokarana

Loharano kanônika azo adika:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` no dika fototra. Ny teny Japoney dia tehirizina ao amin'ny `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Misaraka amin'ny CI mahazatra ny fikojakojana fandikana.

## Lisansa

Ity tahiry ity dia eo ambany fahazoan-dalana MIT. Tsy zaraina indray eto ny maodely Third Intelligence ary fehezin'ny **Apache-2.0**. Ny fiankinan-doha hafa dia mitazona ny fahazoan-dalany avy.
