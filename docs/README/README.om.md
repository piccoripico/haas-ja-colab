# Haas Japanese Colab

Kitaaba yaadannoo Google Colab sagalee fi viidiyoo Afaan Jaappaanii gara barreeffamaatti jijjiiruuf **Haas-ja-v1.5** kan Third Intelligence waliin.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_om.ipynb)

## Amaloota

- **Bilisaa:** Naannoo GPU bilisaa Google Colab irratti hojjeta.
- **ASR Afaan Jaappaanii:** [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters) kan dandamannaa wacaa fi sirna tuqaalee fooyya'aa qabu fayyadama.
- **Akkaataa bu'aa:** Gidduu `intended` (durtiidhaan) fi `verbatim` jijjiiri.
- **Haala xiyyeeffannoo:** Sagalee fakkeenyaa 0.5–60 s dubbataa tokkoo kennuun yeroo sagaleewwan walitti makaman isarratti xiyyeeffadhu.
- **Kuusaa jechootaa dhuunfaa:** Maqaalee fi jechoota teeknikaa haala dubbisaa waliin cimsi.
- **Mootora saffisaa filannoo:** `USE_FAST_ENGINE` durtiidhaan `False` dha; hojii dheeraa ykn hedduuf bani (~daqiiqaa 2 qindeessa jalqabaa Colab T4 irratti).
- **Mallattoo yeroo fi subtitles:** `subtitle` daangaa kutaa tilmaamamaan SRT uuma; `none` yeroo cufa.
- **Faayiloota dheeraa:** Faayiloota sagalee fi viidiyoo dheeraas ni hojjeta.
- **Deeggarsa Google Drive:** Kallattiin ol-fe'i ykn Google Drive irraa dubbisi; ZIP bu'aa Drive keessatti kuusuun ni danda'ama.
- **Bu'aawwan hedduu:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest fi ZIP.

## Akkaataa itti fayyadamaa

1. Kutaa **1. Settings** keessatti `INPUT_MODE` filadhuu, qindaa'inoota biroo yoo barbaachise sirreessi.
2. **Runtime → Run all** filadhu.
3. `INPUT_MODE = "upload"` waliin kutaa **2. File selection / Google Drive mount** keessatti faayiloota filadhu.
4. Hojiin erga xumuramee booda ZIP ofumaan buufama.

## Akkaataa bu'aa, haala xiyyeeffannoo fi kuusaa jechootaa dhuunfaa

- `OUTPUT_STYLE`: `intended` (durtiidhaan) barreeffama qulqulluu kenna; `verbatim` jecha jechaan barreessa.
- `USE_FAST_ENGINE`: yeroo `True` ta'u `haas_asr.fast.accelerate(model)` bana (`False` durtiidhaan).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: kutaa 2 keessatti 0.5–60 s ol-fe'uuf duwwaa dhiisi ykn karaa MyDrive (ykn guutuu) kenni.
- `CUSTOM_VOCABULARY`: `Term=reading1,reading2; Term2=reading` galchi (dubbisni yeroo baay'ee kana; `=reading` filannoodha).

## Haala mallattoo yeroo

- `none`: odeeffannoo yeroo hin qabu.
- `subtitle`: SRT yeroo jalqabaa/xumuraa tilmaamaa kutaalee waliin (sadarkaa jechaa miti).

## Decoder

Haas-ja-v1.5 TDT qofa fayyadama; CTC hin jiru.

## Faayiloota dheeraa

`CHUNK_SECONDS` dheerina kutaa keessoo faayiloota dheeraaf to'ata. Haala baay'ee keessatti gatiin durtii gorfama.

## UI afaanota hedduu

Moodeeliin ASR ofuma isaa **Afaan Jaappaanii qofaafi**. Hiikni README fi Colab UI **afaanota socho'oo 183 ISO 639 Set 1** hunda (`sh` ala) uwwisa.

Afaan Ingilizii (`en`) madda hiikaa bu'uuraati. Afaan Jaappaanii (`ja`) hiika sakatta'amee fi gara `README.md`tti garagalfamudha. Afaanonni 181 biroon Afaan Ingilizii irraa hiikaman.

## Yaadachiisa

- Yoo GPU hin jiraanne kitaabni yaadannoo ni dhaabbata.
- Hojii jalqabaa irratti NeMo fi moodeelii (~1.29 GB) ni buufama.
- Sagaleen dheeraan kutaalee keessoo ta'anii waan hojjetamaniif daangaa irratti hubannoo miidhuu danda'a.

## Madda bu'uuraa fi uumuu

Madda kaanoonikaa hiikamu:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` koppii bu'uuraa wal-simsiifameedha. Afaan Jaappaanii `locales/ja.json` keessatti eegama.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Kunuunsi hiikaa CI idilee irraa adda ba'eera.

## Hayyama

Kuusaan kun hayyama MIT jalatti argama. Moodeeliin Third Intelligence asitti hin raabsamu, **Apache-2.0** jalatti bula. Hirkatoonni qaama sadaffaa hayyama mataa isaanii qabu.
