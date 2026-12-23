# Haas Japanese Colab

Igitabu ca Google Colab co kwandika amajwi n'amasanamu y'Ikiyapani ukoresheje **Haas-ja-v1.5** ya Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_rn.ipynb)

## Ibikiranga

- **Ku buntu:** Gikorera kuri GPU runtime y'ubuntu ya Google Colab.
- **ASR y'Ikiyapani:** Gikoresha [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters).
- **Uburyo bwo gusohora:** Hitamwo hagati ya `intended` (ubusanzwe) na `verbatim`.
- **Focus mode:** Tanga ijwi ry'akarorero (0.5–60 s) ry'uwuvuga umwe kugira ngo ushime kuri we amajwi avanganye.
- **Inkoranyamajambo yawe:** Komeza amazina n'amajambo y'ubuhinga.
- **Imashini inyaruka (guhitamwo):** `USE_FAST_ENGINE` ni `False` ubusanzwe; kuri Colab T4 compilation ya mbere ~iminota 2.
- **Ibihe na subtitles:** `subtitle` ikora SRT; `none` ikuraho ibihe.
- **Amadosiye maremare:** Ikora no ku madosiye maremare y'amajwi n'amasanamu.
- **Ubufasha bwa Google Drive:** Ohereza ubwo nyene canke usome muri Google Drive; ZIP irashobora kubikwa muri Drive.
- **Ibisohorwa vyinshi:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest na ZIP.

## Uburyo bwo gukoresha

1. Hitamwo `INPUT_MODE` muri **1. Settings**.
2. Hitamwo **Runtime → Run all**.
3. Na `INPUT_MODE = "upload"`, hitamwo amadosiye muri **2. File selection / Google Drive mount**.
4. ZIP iramanuka yo nyene igikorwa giheze.

## Uburyo bwo gusohora, focus mode n'inkoranyamajambo

- `OUTPUT_STYLE`: `intended` (ubusanzwe) inyandiko itomoye; `verbatim` ijambo kw'ijambo.
- `USE_FAST_ENGINE`: igihe ari `True`, yugurura `haas_asr.fast.accelerate(model)` (`False` ubusanzwe).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: siga ubusa kugira ngo wohereze 0.5–60 s mu gice ca 2, canke wandike inzira muri MyDrive.
- `CUSTOM_VOCABULARY`: andika `Term=reading1,reading2; Term2=reading` (`=reading` ubushake).

## Uburyo bw'ibihe

- `none`: nta makuru y'ibihe.
- `subtitle`: SRT n'ibihe bigereranywa vy'ibice.

## Decoder

Haas-ja-v1.5 ikoresha TDT gusa; CTC ntibaho.

## Amadosiye maremare

`CHUNK_SECONDS` igenzura uburebure bw'ibice imbere. Igiharuro c'ubusanzwe kirasabwa kenshi.

## UI y'indimi nyinshi

Model ya ASR ni **y'Ikiyapani gusa**. Ubusobanuro bwa README na Colab UI bukwira **indimi zose 183 zikora za ISO 639 Set 1** (udashizemwo `sh`).

Icongereza (`en`) ni yo soko nyamukuru y'ubusobanuro. Ikiyapani (`ja`) ni ubusobanuro bwasuzumwe kandi bukaba `README.md`. Izindi ndimi 181 zasobanuwe zivuye mu Congereza.

## Ivyo kumenya

- Igitabu gihagarara ata GPU ihari.
- Ubwa mbere gimanura NeMo na model (~1.29 GB).
- Ijwi rirerire rikorwa mu bice imbere.

## Isoko nyamukuru n'ikora

Amasoko nyamukuru yo guhindura:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` ni isoko nyamukuru; `locales/ja.json` ni ubusobanuro bw'Ikiyapani bwasuzumwe.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Kubungabunga ubusobanuro biratandukanijwe na CI isanzwe.

## Uruhusha

Iki kigega kiri munsi y'uruhusha rwa MIT. Model ya Third Intelligence ntisubira gutangwa hano kandi iri munsi ya **Apache-2.0**. Ibindi bikoresho bigumana impusha zavyo.
