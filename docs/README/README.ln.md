# Haas Japanese Colab

Kayi ya Google Colab mpo na kokoma audio mpe video ya lokota ya Japon na **Haas-ja-v1.5** ya Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_ln.ipynb)

## Makoki

- **Ofelɛ:** Esalaka na GPU runtime ya ofelɛ ya Google Colab.
- **ASR ya Japon:** Esalelaka [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters).
- **Mitindo ya kobimisa:** Bongola kati na `intended` (ya liboso) mpe `verbatim`.
- **Focus mode:** Pesa 0.5–60 s audio ya molobi moko mpo na kokoma kaka ye tango mingongo esangani.
- **Diksionɛrɛ ya yo moko:** Lendisaka bankombo mpe maloba ya tekiniki.
- **Masini ya mbangu (ya kopona):** `USE_FAST_ENGINE` ezali `False` na ebandeli; na Colab T4 compilation ya liboso ~2 miniti.
- **Bilembo ya tango mpe subtitles:** `subtitle` esalaka SRT; `none` ekangaka tango.
- **Bafisye milai:** Esalaka mpe bafisye milai ya audio mpe video.
- **Lisungi ya Google Drive:** Tinda mbala moko to tanga na Google Drive; ZIP ekoki kobombama na Drive.
- **Mbuma mingi:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest mpe ZIP.

## Ndenge ya kosalela

1. Pona `INPUT_MODE` na **1. Settings** mpe bongola baparamɛtrɛ mosusu soki esengeli.
2. Pona **Runtime → Run all**.
3. Na `INPUT_MODE = "upload"`, pona bafisye na **2. File selection / Google Drive mount**.
4. ZIP ekokita yango moko nsima ya mosala.

## Motindo ya kobimisa, focus mode mpe diksionɛrɛ ya yo moko

- `OUTPUT_STYLE`: `intended` (ya liboso) makomi ya peto; `verbatim` ndenge elobamaki.
- `USE_FAST_ENGINE`: soki `True`, efungolaka `haas_asr.fast.accelerate(model)` (`False` na ebandeli).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: tika mpamba mpo na kotinda 0.5–60 s na eteni 2 to lakisa nzela na MyDrive.
- `CUSTOM_VOCABULARY`: koma `Term=reading1,reading2; Term2=reading` (`=reading` ya kopona).

## Mitindo ya tango

- `none`: sango ya tango ezali te.
- `subtitle`: SRT na tango ya biteni ya audio.

## Decoder

Haas-ja-v1.5 esalelaka kaka TDT; CTC ezali te.

## Bafisye milai

`CHUNK_SECONDS` etambwisaka bolai ya biteni na kati. Motango ya ebandeli esengami mbala mingi.

## UI ya nkɔtá mingi

Modɛlɛ ya ASR ezali **kaka mpo na lokota ya Japon**. Bobongoli ya README mpe Colab UI ezali na **nkɔtá 183 ya ISO 639 Set 1** (`sh` te).

Lingelesi (`en`) ezali liziba ya liboso ya bobongoli. Lijapon (`ja`) ezali bobongoli oyo etalami mpe ekoki na `README.md`. Nkɔtá 181 mosusu ebongolami uta na Lingelesi.

## Maloba ya kokeba

- Kayi ekotelema soki GPU ezali te.
- Mbala ya liboso ezwaka NeMo mpe modɛlɛ (~1.29 GB).
- Mongongo molai esalemaka na biteni na kati.

## Liziba ya liboso mpe bokeli

Maziba ya moboko oyo ekoki kobongolama:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` ezali liziba ya liboso; `locales/ja.json` ezali bobongoli ya Lijapon oyo etalami.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Bobateli bobongoli ekabwani na CI ya momesano.

## Ndingisa

Ebombelo oyo ezali na nse ya ndingisa MIT. Modèle ya Third Intelligence ekabolamaka lisusu awa te mpe ezali na nse ya **Apache-2.0**. Bisaleli mosusu ezali na ndingisa na yango moko.
