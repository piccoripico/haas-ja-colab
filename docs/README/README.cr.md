# Haas Japanese Colab

Google Colab masinahikan ta-masinaham Japan-ayimowin audio ekwa video Third Intelligence **Haas-ja-v1.5** ohci.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_cr.ipynb)

## Kekwaya ka-isi-totahk

- **Namoya tipahikan:** Atoskew Google Colab free GPU runtime ohci.
- **Japan ASR:** Apacihtaw [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters).
- **Output styles:** Kwahkotin `intended` (nistam) ekwa `verbatim`.
- **Focus mode:** Miyin 0.5–60 s reference audio peyak speaker ohci.
- **Custom vocabulary:** Sokihtaw wiyowina ekwa technical terms.
- **Optional fast engine:** `USE_FAST_ENGINE` nistam `False`; Colab T4 ohci nistam compilation ~2 minit.
- **Timestamps ekwa subtitles:** `subtitle` osihaw SRT chunk boundaries ohci; `none` wepinam timing.
- **Kinosiw files:** Atoskew kinosiw audio ekwa video files.
- **Google Drive support:** Upload direct ahpo read Google Drive ohci; ZIP save Drive ohci.
- **Outputs:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest, ZIP.

## Isi-apacihtawin

1. Nawasona `INPUT_MODE` **1. Settings** ohci.
2. Nawasona **Runtime → Run all**.
3. `INPUT_MODE = "upload"` ohci nawasona files **2. File selection / Google Drive mount**.
4. Poni-atoskewin ohci ZIP download.

## Output style, focus mode, ekwa custom vocabulary

- `OUTPUT_STYLE`: `intended` (nistam) clean text; `verbatim` as spoken.
- `USE_FAST_ENGINE`: `True` ohci `haas_asr.fast.accelerate(model)` (`False` nistam).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: blank section 2 upload (0.5–60 s) ahpo MyDrive path.
- `CUSTOM_VOCABULARY`: `Term=reading1,reading2; Term2=reading` (`=reading` optional).

## Timestamp modes

- `none`: namoya timing info.
- `subtitle`: SRT chunk start/end times ohci.

## Decoder

Haas-ja-v1.5 apacihtaw TDT piko; CTC namoya itakwan.

## Kinosiw files

`CHUNK_SECONDS` tipaham chunk duration. Nistam value miyo.

## Pīkiskwēwina UI

ASR model **Japan-ayimowin piko**. README ekwa Colab UI **183 active ISO 639 Set 1** ayimowina (`sh` wepinikatew).

Akayasimowin (`en`) canonical source. Japan (`ja`) reviewed translation `README.md` ohci. Kotaka 181 ayimowina translated Akayasimowin ohci.

## Kiskisitotakowina

- Kispin GPU namoya itakwan, masinahikan nakihow.
- Nistam run download NeMo ekwa ~1.29 GB model.
- Kinosiw audio pahkisihkewinihk atoskew.

## Canonical source ekwa generation

Kā-kīskimōcikātēki nistam-otinamākēwina:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` canonical snapshot; `locales/ja.json` reviewed Japanese translation.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Translation maintenance separated CI ohci.

## License

Ōma repository MIT License ohci tipēyihcikātēw. Third Intelligence model namōya ōta mīna mātinikātēw ēkwa **Apache-2.0** tipēyihcikātēw. Kotaka āpacihcikana tipiyawē tipēyihcikēwina ayāwak.
