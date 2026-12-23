# Haas Japanese Colab

Bok in jeje Google Colab ñan jeje ļo̧k audio im video ilo kajin Jepaan kōn **Haas-ja-v1.5** jān Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_mh.ipynb)

## Men ko Emaron̄ Kōm̧m̧ani

- **Ejjeļo̧k wōņāān:** Ej jerbal ilo Google Colab GPU runtime eo ejjeļo̧k wōņāān.
- **ASR kajin Jepaan:** Ej kōjerbal [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters).
- **Wāween jeje:** Ukōt ikōtaan `intended` (jinoin) im `verbatim`.
- **Focus mode:** Leļo̧k 0.5–60 s ainikien waanjoñak an juon rikkōnono.
- **Naan ko am̧ make:** Kōkajoorļo̧k āt ko im naan in jerbal ko.
- **Injin em̧ōkaj (kāālōt):** `USE_FAST_ENGINE` ej `False` ilo jinoin; ilo Colab T4 compilation m̧oktata ~2 minit.
- **Kōkaļļe in iien im subtitle:** `subtitle` ej kōm̧m̧an SRT; `none` ej kun iien.
- **Pail raetok:** Ej barāinwōt jerbal kōn pail raetok an audio im video.
- **Jipañ Google Drive:** Upload kajju ak riiti jān Google Drive; ZIP emaron̄ pād ilo Drive.
- **Elōñ wāween diwōj:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest im ZIP.

## Wāween Kōjerbal

1. Kāālōt `INPUT_MODE` ilo **1. Settings**.
2. Kāālōt **Runtime → Run all**.
3. Kōn `INPUT_MODE = "upload"`, kāālōt pail ko ilo **2. File selection / Google Drive mount**.
4. ZIP enaaj make download ālikin an dedeļo̧k.

## Wāween jeje, focus mode im naan ko am̧ make

- `OUTPUT_STYLE`: `intended` (jinoin) jeje erreo; `verbatim` āinwōt kar ba.
- `USE_FAST_ENGINE`: ñe `True` ej kōtōļo̧k `haas_asr.fast.accelerate(model)` (`False` ilo jinoin).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: kōtļo̧k bwe en ejjeļo̧k kobban ñan upload 0.5–60 s ilo section 2, ak je iaļ ilo MyDrive.
- `CUSTOM_VOCABULARY`: je `Term=reading1,reading2; Term2=reading` (`=reading` kāālōt).

## Wāween iien

- `none`: ejjeļo̧k meļeļe in iien.
- `subtitle`: SRT ippān iien in m̧ōttan ko.

## Decoder

Haas-ja-v1.5 ej kōjerbal TDT wōt; ejjeļo̧k CTC.

## Pail raetok

`CHUNK_SECONDS` ej kōm̧m̧an aetokan m̧ōttan ko. Oran eo m̧oktata em̧m̧an ilo eļōñ iien.

## UI ilo elōñ kajin

Model ASR ej ñan **kajin Jepaan wōt**. Ukook in README im Colab UI ej kobaik **183 kajin ko an ISO 639 Set 1** (`sh` ejjab koba).

Kajin Pālle (`en`) ej unin ukook. Kajin Jepaan (`ja`) ej ukook em̧ōj lale im pād ilo `README.md`. 181 kajin ko jet kar ukōti jān kajin Pālle.

## Kōmeļeļe ko

- Bok in jeje enaaj bōjrak eļaññe ejjeļo̧k GPU.
- Jinoin eo m̧oktata ej download NeMo im model (~1.29 GB).
- Audio eaetok ej jerbal ilo m̧ōttan ko ilowaan.

## Unin im kōm̧m̧an

Jikin jān eo emool im emaroñ ukote:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` ej unin; `locales/ja.json` ej ukook kajin Jepaan em̧ōj lale.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Kōjparok ukook ej jepel jān CI.

## Laisens

Repository in ej pād ium̧win MIT License. Model eo an Third Intelligence ejjab bar ajej ijin im ej pād ium̧win **Apache-2.0**. Kein jipañ ko jet rej dāpij wōt laajrak in mālim ko aer.
