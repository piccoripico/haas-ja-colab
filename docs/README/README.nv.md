# Haas Japanese Colab

Google Colab naaltsoos Binááʼádaałtsʼózí bizaad audio dóó video akʼeʼalchí biniiyé **Haas-ja-v1.5** Third Intelligence bitsʼą́ą́dóó.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_nv.ipynb)

## Baa Haneʼígíí

- **Tʼáá jííkʼe:** Google Colab free GPU runtime biiʼ naalnish.
- **Binááʼádaałtsʼózí ASR:** [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters) choyoołʼįįh.
- **Akʼeʼalchí bikʼehgo:** `intended` (áłtséhígíí) dóó `verbatim` bitaʼ łahgo ánálnééh.
- **Focus mode:** Tʼáá łáʼí yáłtiʼí 0.5–60 s reference audio niiʼaah tʼáá éí tʼéiyá akʼeʼalchí biniiyé.
- **Custom vocabulary:** Yízhí dóó technical saad yáʼátʼéehgo bééhoozįįh.
- **Tsxį́įłgo engine (nínízingo):** `USE_FAST_ENGINE` áłtsé `False`; Colab T4 biiʼ áłtsé compilation ~2 minutes.
- **Ahééʼílkid dóó subtitles:** `subtitle` éí SRT áyósin; `none` éí timing yóóʼiiyeeh.
- **Files nineezígíí:** Audio dóó video files nineezígíí biiʼ naalnish.
- **Google Drive áká anáʼálwoʼ:** Upload tʼáá ákǫ́ǫ́ doodaiiʼ Google Drive bitsʼą́ą́dóó; ZIP éí Drive biiʼ dah siʼą́.
- **Outputs tʼóó ahayóí:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest, dóó ZIP.

## Choyoołʼįįhgo

1. **1. Settings** biiʼ `INPUT_MODE` náyiilááh.
2. **Runtime → Run all** náyiilááh.
3. `INPUT_MODE = "upload"` bił **2. File selection / Google Drive mount** biiʼ files náyiilááh.
4. Naanish ałtso ályaa bikʼijįʼ ZIP tʼáá bí download ádoolnííł.

## Output style, focus mode, dóó custom vocabulary

- `OUTPUT_STYLE`: `intended` (áłtsé) naaltsoos yáʼátʼéehgo; `verbatim` tʼáá hadzoodzíʼígíí.
- `USE_FAST_ENGINE`: `True` jį́įgo `haas_asr.fast.accelerate(model)` diiltłiʼ (`False` áłtsé).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: section 2 biiʼ 0.5–60 s upload biniiyé tʼáadoo biiʼ sinilígíí áńlééh, doodaiiʼ MyDrive path.
- `CUSTOM_VOCABULARY`: `Term=reading1,reading2; Term2=reading` (`=reading` nínízingo).

## Timestamp modes

- `none`: ahééʼílkid haneʼ ádin.
- `subtitle`: SRT chunk boundaries bikʼehgo.

## Decoder

Haas-ja-v1.5 éí TDT tʼéiyá choyoołʼįįh; CTC ádin.

## Files nineezígíí

`CHUNK_SECONDS` éí chunk duration yee naalnish. Áłtsé value yáʼátʼééh.

## Saad tʼóó ahayóí UI

ASR model éí **Binááʼádaałtsʼózí bizaad tʼéiyá**. README dóó Colab UI éí **183 saad ISO 639 Set 1** (`sh` ádin) biiʼ hólǫ́.

Bilagáana bizaad (`en`) éí áłtsé haneʼ. Binááʼádaałtsʼózí bizaad (`ja`) éí yáʼátʼéehgo hazhdítʼéego `README.md` yileeh. Náánáłah 181 saad éí Bilagáana bizaad bitsʼą́ą́dóó ályaa.

## Baa Ákonízin

- GPU ádingo naaltsoos niʼ kónééh.
- Áłtsé run éí NeMo dóó ~1.29 GB model download íidoolííł.
- Audio nineezígíí ałtsʼádaasdzohgo naalnish.

## Canonical source dóó generation

Bee áłts’íísí naaltsoos t’áá ajiłiił’į́į́łígíí:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` canonical; `locales/ja.json` reviewed Japanese.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Translation maintenance éí CI bitsʼą́ą́dóó ałtsʼáʼáłtʼą́.

## License

Díí repository éí MIT License biyaagi hólǫ́. Third Intelligence model doo kweʼé nínáádaʼiiltsóós da áádóó **Apache-2.0** biyaagi hólǫ́. Náánáłah dependencies tʼáá bí bi-licenses dahólǫ́.
