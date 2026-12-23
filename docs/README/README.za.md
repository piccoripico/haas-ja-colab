# Haas Japanese Colab

Sawgei Google Colab yungq **Haas-ja-v1.5** youq Third Intelligence ma bienq yinhsingh caeuq sizbinz vah Yizbwnj baenz saw.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_za.ipynb)

## Gungnengz

- **Mienxfei:** Youq Google Colab mienxfei GPU runtime laj yungh.
- **Vah Yizbwnj ASR:** Yungq [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B canhsou).
- **Suhcuz yanghswz:** Ndaw `intended` (mozrwnh) caeuq `verbatim` bienq.
- **Focus mode:** Daih bouxcangq deuz 0.5–60 miau canhkao yinhsingh ma.
- **Swjdiengj daeujguh:** Giangzvaq sibiez mingzcoh caeuq gij swj cinhsiz.
- **Gvaq vaiq yinjcingz (swjconh):** `USE_FAST_ENGINE` mozrwnh `False`; youq Colab T4 daih it baez bienyiq ~2 fwnhzung.
- **Seizgen biauqciq caeuq swzmuq:** `subtitle` cangq SRT; `none` gvanq seizgen.
- **Vwnzgen raez:** Cwzci vwnzgen yinhsingh caeuq sizbinz raez.
- **Google Drive cwzci:** Cizciez sanghcoenz roxnaeuz doeg youq Google Drive; ZIP ndaej baujliuz youq Drive.
- **Lai cungj suhcuz:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest caeuq ZIP.

## Yungqfaep

1. Youq **1. Settings** conh `INPUT_MODE`.
2. Conh **Runtime → Run all**.
3. Yungq `INPUT_MODE = "upload"` youq **2. File selection / Google Drive mount** conh vwnzgen.
4. Cujli vanz liux ZIP swzdongh hiazcaij.

## Suhcuz yanghswz, focus mode caeuq swjdiengj daeujguh

- `OUTPUT_STYLE`: `intended` (mozrwnh) saw cinghgaij; `verbatim` yienzvanj gangj maz.
- `USE_FAST_ENGINE`: dwg `True` seiz hai `haas_asr.fast.accelerate(model)` (`False` mozrwnh).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: laengz hung youq duenh 2 sanghcoenz 0.5–60 miau, roxnaeuz sij luhgingq MyDrive.
- `CUSTOM_VOCABULARY`: sij `Term=reading1,reading2; Term2=reading` (`=reading` swjconh).

## Seizgen biauqciq mozswz

- `none`: mbouj miz seizgen sinqsiz.
- `subtitle`: SRT daih duenh seizgen (mbouj dwg gak swj).

## Decoder

Haas-ja-v1.5 cix yungq TDT; mbouj miz CTC.

## Vwnzgen raez

`CHUNK_SECONDS` gunghciq duenh raez. Mozrwnh ciz hab lai baez.

## Lai vah UI

ASR mozyingz **cix yungq vah Yizbwnj**. Fanhiz README caeuq Colab UI baumuh **183 vah ISO 639 Set 1** (`sh` mbouj bau).

Vah Yinghgoz (`en`) dwg yienzvenz fanhiz. Vah Yizbwnj (`ja`) dwg fanhiz cwnjcaq ma baenz `README.md`. 181 vah wnq fanhiz youq vah Yinghgoz.

## Cuhyi

- Mbouj miz GPU seiz sawgei dingz.
- Daih it baez hiazcaij NeMo caeuq mozyingz (~1.29 GB).
- Yinhsingh raez fwnh duenh cujli.

## Yienzvenz caeuq swhcangq

Yienzvenz fanhiz:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` dwg yienzvenz; `locales/ja.json` dwg fanhiz vah Yizbwnj.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Veizhu fanhiz fwnhli youq CI.

## Xijgoj

Gohsae neix youq MIT Xijgoj laj. Mozyingz Third Intelligence mbouj youq neix caiq faenhfaz caeuq youq **Apache-2.0** laj. Gij yilaiz wnq baujliuz xijgoj de.
