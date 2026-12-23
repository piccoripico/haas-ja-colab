# Haas Japanese Colab

Google Colab-notysjeboek foar it transkribearjen fan Japanske audio en fideo mei **Haas-ja-v1.5** fan Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_fy.ipynb)

## Funksjes

- **Fergees:** Rint op de fergese GPU-runtime fan Google Colab.
- **Japanske ASR:** Brûkt [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters) mei ferbettere lûdsbestindigens en ynterpunksje.
- **Útfierstilen:** Skeakelje tusken `intended` (standert) en `verbatim`.
- **Fokusmodus:** Jou in referinsjeklip fan 0.5–60 s fan ien sprekker om op dy persoan te fokusjen by oerlappende stimmen.
- **Oanpaste wurdskat:** Fersterkje nammen en technyske termen mei opsjonele lêswizen.
- **Opsjonele flugge motor:** `USE_FAST_ENGINE` is standert `False`; skeakelje yn foar lange of batch-taken (~2 minuten earste kompilaasje op Colab T4).
- **Tiidstimpels en ûndertitels:** `subtitle` makket SRT mei rûge segmintgrinzen; `none` skeakelet timing út.
- **Lange bestannen:** Ferwurket ek lange audio- en fideobestannen.
- **Google Drive-stipe:** Laad direkt op of lês út Google Drive; it útfier-ZIP kin opslein wurde yn Drive.
- **Meardere útfieren:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest en ZIP.

## Gebrûk

1. Kies `INPUT_MODE` yn **1. Settings** en pas oare ynstellingen oan as nedich.
2. Selektearje **Runtime → Run all**.
3. Mei `INPUT_MODE = "upload"`, kies bestannen yn **2. File selection / Google Drive mount**.
4. It útfier-ZIP wurdt automatysk ynladen nei ferwurking.

## Útfierstyl, fokusmodus en oanpaste wurdskat

- `OUTPUT_STYLE`: `intended` (standert) jout skjinne tekst sûnder opfolwurden; `verbatim` transkribearret letterlik.
- `USE_FAST_ENGINE`: skeakelet `haas_asr.fast.accelerate(model)` yn by `True` (`False` standert).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: lit leech om 0.5–60 s op te laden yn seksje 2 of jou in paad ûnder MyDrive (of absolút paad).
- `CUSTOM_VOCABULARY`: fier `Term=reading1,reading2; Term2=reading` yn (lêswizen meast yn kana; `=reading` is opsjoneel).

## Tiidstimpelmodi

- `none`: gjin tiidynformaasje.
- `subtitle`: SRT mei rûge begjin-/eintiden fan stikken (gjin wurdnivo-útrjochting).

## Dekoder

Haas-ja-v1.5 brûkt allinnich TDT; CTC is net beskikber.

## Lange bestannen

`CHUNK_SECONDS` bepaalt de doer fan ynterne stikken foar lange bestannen. De standertwearde wurdt yn de measte gefallen oanrikkemandearre.

## Lokalisearre ynterface

It ASR-model sels is **allinnich foar it Japansk**. De lokalisaasje fan README en Colab-UI beslacht alle **183 aktive talen fan ISO 639 Set 1** (`sh` útsletten).

Ingelsk (`en`) is de kanonike oersetboarne. Japansk (`ja`) is in neisjoene oersetting en wurdt kopiearre as `README.md`. De oare 181 talen binne oerset út it Ingelsk.

## Opmerkings

- It notysjeboek stoppet as gjin GPU beskikber is.
- De earste kear wurde NeMo en it model (~1.29 GB) ynladen.
- Lange audio wurdt yn stikken ferwurke, wat de werkenning by grinzen beynfloedzje kin.

## Kanonike boarne en generaasje

Kanonike oersetbere boarnen:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` is de syngronisearre kanonike kopy. Japansk wurdt byhâlden yn `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Oersetûnderhâld is skieden fan gewoane CI.

## Lisinsje

Dizze repository falt ûnder de MIT-lisinsje. It Third Intelligence-model wurdt hjir net fierder ferspraat en falt ûnder **Apache-2.0**. Ofhinklikheden fan tredden behâlde har eigen lisinsjes.
