# Haas Japanese Colab

Tohi Google Colab ke hiki ʻa e leʻo mo e vitiō faka-Siapaní ʻaki ʻa e **Haas-ja-v1.5** mei he Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_to.ipynb)

## Ngaahi Meʻa Mahuʻinga

- **Taʻetotongi:** ʻOku lele ʻi he GPU runtime taʻetotongi ʻa e Google Colab.
- **ASR faka-Siapani:** ʻOku ngāueʻaki ʻa e [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters) kuo fakaleleiʻi ʻene matuʻuaki ʻa e longoaʻá mo e fakaʻilonga tohí.
- **Ngaahi sīpinga tohí:** Fili ʻi he vahaʻa ʻo e `intended` (tuʻumaʻu) mo e `verbatim`.
- **Focus mode:** Fakahū ha leʻo sīpinga (0.5–60 s) ʻo ha tokotaha lea ʻe taha ke tokanga pē kiate ia ʻi he taimi ʻoku fio ai ʻa e leʻó.
- **Lisi lea makehe:** Fakamālohia ʻa e ngaahi hingoá mo e ngaahi lea fakatekinikalé ʻaki ʻa e founga laú.
- **Mīsini vave (fili pē):** `USE_FAST_ENGINE` ko e `False` ʻi he kamataʻangá; fakamoʻui ki he ngaahi faile lōloa pe lahi (~miniti ʻe 2 ʻuluaki compilation ʻi Colab T4).
- **Fakaʻilonga taimi mo e subtitles:** ʻOku faʻu ʻe he `subtitle` ʻa e SRT; ʻoku tāmateʻi ʻe he `none` ʻa e taimí.
- **Ngaahi faile lōloa:** ʻOku poupouʻi foki ʻa e ngaahi faile leʻo mo e vitiō lōloa.
- **Poupou Google Drive:** Fakahū hangatonu pe lau mei he Google Drive; ʻe lava ke tauhi ʻa e ZIP ʻi Drive.
- **Ngaahi ola kehekehe:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest mo e ZIP.

## Founga Ngāueʻakí

1. Fili ʻa e `INPUT_MODE` ʻi he **1. Settings** pea liliu ʻa e ngaahi fokotuʻutuʻu kehé.
2. Fili ʻa e **Runtime → Run all**.
3. ʻI he `INPUT_MODE = "upload"`, fili ʻa e ngaahi failé ʻi he **2. File selection / Google Drive mount**.
4. ʻE hiki hifo pē ʻiate ia ʻa e ZIP ʻi he ʻosi ʻa e ngāué.

## Sīpinga tohí, focus mode mo e lisi lea makehe

- `OUTPUT_STYLE`: `intended` (tuʻumaʻu) tohi maʻa; `verbatim` foʻi lea ki he foʻi lea.
- `USE_FAST_ENGINE`: kapau ko e `True`, ʻoku fakamoʻui ʻa e `haas_asr.fast.accelerate(model)` (`False` ʻi he kamataʻangá).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: tuku ke maha ke fakahū 0.5–60 s ʻi he konga 2, pe tohi ha hala ʻi MyDrive.
- `CUSTOM_VOCABULARY`: tohi `Term=reading1,reading2; Term2=reading` (ko e laú ʻoku faʻa ʻi he kana; `=reading` ko e fili pē).

## Ngaahi founga taimi

- `none`: ʻikai ha fakamatala taimi.
- `subtitle`: SRT mo e taimi fakafuofua ʻo e ngaahi kongá (ʻikai ko e foʻi lea takitaha).

## Decoder

Haas-ja-v1.5 ʻoku ngāueʻaki pē ʻa e TDT; ʻoku ʻikai ha CTC.

## Ngaahi faile lōloa

`CHUNK_SECONDS` ʻoku puleʻi ai ʻa e lōloa ʻo e ngaahi konga ʻi lotó. ʻOku fokotuʻu atu ʻa e fika tuʻumaʻú ʻi he lahi taha ʻo e ngaahi taimí.

## UI ʻi he ngaahi lea lahi

Ko e mōtolo ASR ko e **lea faka-Siapani pē**. Ko hono liliu ʻo e README mo e Colab UI ʻoku aʻu ki he **ngaahi lea ʻe 183 kotoa ʻo e ISO 639 Set 1** (tukukehe ʻa e `sh`).

Lea faka-Pilitānia (`en`) ko e matavai tefito ia ʻo e liliú. Lea faka-Siapani (`ja`) ko e liliu kuo vakaiʻi pea ʻoku hoko ko e `README.md`. Ko e ngaahi lea kehe ʻe 181 naʻe liliu ia mei he lea faka-Pilitāniá.

## Fakatokanga

- ʻE tuʻu ʻa e tohí kapau ʻoku ʻikai ha GPU.
- ʻOku hiki hifo ʻi he ʻuluaki taimí ʻa e NeMo mo e mōtoló (~1.29 GB).
- ʻOku ngāueʻaki ʻa e leʻo lōloá ʻi ha ngaahi konga ʻi loto.

## Matavai tefito mo e faʻú

Maʻuʻanga fakavae ʻe lava ke liliu lea:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` ko e tatau tefito ia. ʻOku tauhi ʻa e lea faka-Siapaní ʻi he `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Ko hono tauhi ʻo e liliú ʻoku mavahe ia mei he CI angamahení.

## Laiseni

Ko e tukuʻanga failé ni ʻoku ʻi he malumalu ʻo e Laiseni MIT. ʻOku ʻikai toe tufaki atu heni ʻa e mōtolo Third Intelligence pea ʻoku ʻi he malumalu ia ʻo e **Apache-2.0**. ʻOku tauhi pē ʻe he ngaahi meʻa kehé ʻenau laiseni totonú.
