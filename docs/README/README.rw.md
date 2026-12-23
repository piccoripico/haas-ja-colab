# Haas Japanese Colab

Igitabo cya Google Colab cyo kwandika amajwi n'amashusho y'Ikiyapani hakoreshejwe **Haas-ja-v1.5** ya Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_rw.ipynb)

## Ibiranga

- **Ku buntu:** Gikorera kuri GPU runtime y'ubuntu ya Google Colab.
- **ASR y'Ikiyapani:** Gikoresha [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters) gifite ubushobozi bunoze bwo guhangana n'urusaku n'utumenyetso tw'imyandikire.
- **Uburyo bwo gusohora:** Hitamo hagati ya `intended` (ibisanzwe) na `verbatim`.
- **Focus mode:** Tanga ijwi ry'icyitegererezo (0.5–60 s) ry'uvuga umwe kugira ngo wibande kuri we igihe amajwi ahuriranye.
- **Inkoranyamagambo yihariye:** Ongera imbaraga mu kumenya amazina n'amagambo ya tekiniki.
- **Imashini yihuta (guhitamo):** `USE_FAST_ENGINE` ni `False` ku ikubitiro; kuri Colab T4 compilation ya mbere ~iminota 2.
- **Ibihe na subtitles:** `subtitle` ikora SRT ikoresheje imipaka igereranywa; `none` ihagarika ibihe.
- **Amadosiye maremare:** Gikora no ku madosiye maremare y'amajwi n'amashusho.
- **Ubufasha bwa Google Drive:** Ohereza ako kanya cyangwa usome muri Google Drive; ZIP ishobora kubikwa muri Drive.
- **Ibisohorwa byinshi:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest na ZIP.

## Uko gikoreshwa

1. Hitamo `INPUT_MODE` muri **1. Settings** maze uhindure ibindi byifuzo niba bikenewe.
2. Hitamo **Runtime → Run all**.
3. Na `INPUT_MODE = "upload"`, hitamo amadosiye muri **2. File selection / Google Drive mount**.
4. ZIP iramanuka ubwayo igikorwa kirangiye.

## Uburyo bwo gusohora, focus mode n'inkoranyamagambo

- `OUTPUT_STYLE`: `intended` (ibisanzwe) itanga inyandiko isukuye; `verbatim` yandika ijambo ku ijambo.
- `USE_FAST_ENGINE`: igihe ari `True`, ifungura `haas_asr.fast.accelerate(model)` (`False` ku ikubitiro).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: siga ubusa kugira ngo wohereze 0.5–60 s mu gice cya 2, cyangwa wandike inzira muri MyDrive (cyangwa inzira yuzuye).
- `CUSTOM_VOCABULARY`: andika `Term=reading1,reading2; Term2=reading` (uburyo bwo gusoma kenshi mu kana; `=reading` ni ubushake).

## Uburyo bw'ibihe

- `none`: nta makuru y'ibihe.
- `subtitle`: SRT n'ibihe bigereranywa by'ibice (atari ku rwego rw'ijambo).

## Decoder

Haas-ja-v1.5 ikoresha TDT gusa; CTC ntiboneka.

## Amadosiye maremare

`CHUNK_SECONDS` igenzura uburebure bw'ibice imbere. Umubare usanzwe urasabwa mu bihe byinshi.

## UI y'indimi nyinshi

Model ya ASR ubwayo ni **y'Ikiyapani gusa**. Ubusobanuro bwa README na Colab UI burimo **indimi zose 183 zikora za ISO 639 Set 1** (udashyizemo `sh`).

Icyongereza (`en`) ni isoko nyamukuru y'ubusobanuro. Ikiyapani (`ja`) ni ubusobanuro bwasuzumwe kandi bukaba `README.md`. Izindi ndimi 181 zahinduwe zivuye mu Cyongereza.

## Ibyo kwitondera

- Igitabo gihagarara nta GPU ihari.
- Ku nshuro ya mbere gimanura NeMo na model (~1.29 GB).
- Ijwi rirerire rikorwa mu bice imbere.

## Isoko nyamukuru n'ikora

Inkomoko nyamukuru zishobora guhindurwa:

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

Kubungabunga ubusobanuro bitandukanyijwe na CI isanzwe.

## Uruhushya

Iki kigega kiri munsi y'uruhushya rwa MIT. Model ya Third Intelligence ntisubira gukwirakwizwa hano kandi iri munsi ya **Apache-2.0**. Ibindi bikoresho bikomeza kugira impushya zabyo.
