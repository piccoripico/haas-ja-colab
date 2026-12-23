# Haas Japanese Colab

Kayee Google Colab ngir bind audio ak wideo yu Sapone ak **Haas-ja-v1.5** bu Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_wo.ipynb)

## Màndarga yi

- **Amul fay:** Dafay dox ci GPU runtime bu amul fay bu Google Colab.
- **ASR Sapone:** Dafay jëfandikoo [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters) bu gëna mëna dékku coow.
- **Fasoŋi génne:** Tànnal ci diggante `intended` (bi njëkk) ak `verbatim`.
- **Focus mode:** Joxe audio bu misaal (0.5–60 s) bu kenn ku wax ngir bind moom rekk su ay baat jaxasoo.
- **Baatukaay bu kenn:** Dooleel tur yi ak baati xarala yi.
- **Masin bu gaaw (tànn):** `USE_FAST_ENGINE` dafay `False` ci ndoorte; ci Colab T4 compilation bu njëkk ~2 simili.
- **Waxtu ak subtitles:** `subtitle` dafay sos SRT; `none` dafay tëj waxtu.
- **Dencukaay yu gudd:** Dafay liggéey ak dencukaay yu gudd yu audio ak wideo.
- **Ndimbalu Google Drive:** Yeb ci saa si walla jàng ci Google Drive; ZIP mën na dencu ci Drive.
- **Génne yu bare:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest ak ZIP.

## Ni ñu koy jëfandikoo

1. Tànnal `INPUT_MODE` ci **1. Settings** te soppi yeneen parameetar yi su laajee.
2. Tànnal **Runtime → Run all**.
3. Ak `INPUT_MODE = "upload"`, tànnal dencukaay yi ci **2. File selection / Google Drive mount**.
4. ZIP bi dina wàcc boppam su liggéey bi jeexee.

## Fasoŋu génne, focus mode ak baatukaay bu kenn

- `OUTPUT_STYLE`: `intended` (bi njëkk) mbind mu set; `verbatim` baat ci baat.
- `USE_FAST_ENGINE`: su doonee `True`, dafay ubbi `haas_asr.fast.accelerate(model)` (`False` ci ndoorte).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: bàyyi ko muy weex ngir yeb 0.5–60 s ci xaaj 2, walla joxe yoon ci MyDrive.
- `CUSTOM_VOCABULARY`: bindal `Term=reading1,reading2; Term2=reading` (jàng mi li ci gëna bare ci kana la; `=reading` tànn la).

## Fasoŋi waxtu

- `none`: amul xibaaru waxtu.
- `subtitle`: SRT ak waxtuy tàmbali/jeex yu xaaj yi (du ci baat bu nekk).

## Decoder

Haas-ja-v1.5 dafay jëfandikoo TDT rekk; CTC amul.

## Dencukaay yu gudd

`CHUNK_SECONDS` dafay saytu guddaayu xaaj yi ci biir. Lim bu njëkk bi moo gën ci lu bare.

## UI bu ay làkk yu bare

Model bu ASR boppam **làkku Sapone rekk** la. Tekkib README ak Colab UI dafay dajale **183 làkk yi dox ci ISO 639 Set 1** (`sh` bokkul).

Àngale (`en`) mooy cosaanu tekki bi. Sapone (`ja`) mooy tekki bi ñu seetaat te def ko `README.md`. Yeneen 181 làkk yi ñu ngi leen tekki jóge ci Àngale.

## Xelal yi

- Kayee bi dina taxaw su GPU amul.
- Yoon bu njëkk bi dafay wàcce NeMo ak model bi (~1.29 GB).
- Audio bu gudd ci ay xaaj lañu koy liggéeye.

## Cosaan ak sos

Gongikuwaay yu sax yi ñu man a tekki:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` mooy cosaan; `locales/ja.json` mooy tekki Sapone bi ñu seetaat.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Toppatoo tekki yi dafay wuute ak CI bi.

## License

Dencukaay bii mu ngi ci ron yoonu MIT. Model bu Third Intelligence duñu ko séddalewaat fii te mu ngi ci ron **Apache-2.0**. Yeneen jumtukaay yi dañuy bàyyi seen yoonu bopp.
