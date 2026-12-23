# Haas Japanese Colab

Google Colab gafe Zapɔnkan kuman ani wideyo sɛbɛnni kama ni Third Intelligence **Haas-ja-v1.5** ye.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_bm.ipynb)

## Nafaw

- **Gansan:** A bɛ baara kɛ Google Colab GPU runtime gansan kan.
- **Zapɔnkan ASR:** A bɛ [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B paramɛtɛri) baara.
- **Sɛbɛnni cogoyaw:** Yɛlɛma `intended` (kɔrɔlen) ani `verbatim` cɛ.
- **Focus mode:** Kuma-kɛla kelen kan (0.5–60 s) bila walasa ka sinsin o mɔgɔ kan.
- **Daɲɛ-gafe kɛrɛnkɛrɛnnen:** Tɔgɔw ni baara-daɲɛw sabati.
- **Baara-teliya masini (sugandili):** `USE_FAST_ENGINE` ye `False` kɔrɔlen na; Colab T4 kan compilation fɔlɔ bɛ miniti 2 ɲɔgɔn ta.
- **Waati ani subtitiri:** `subtitle` bɛ SRT dilan; `none` bɛ waati datugu.
- **Dosiye janw:** Kuman ani wideyo janw bɛ baara.
- **Google Drive dɛmɛ:** Dosiyew bila tɛrɛmɛ wala ka u kalan Google Drive kɔnɔ; ZIP bɛ se ka mara Drive la.
- **Sɛbɛnni caman:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest, ani ZIP.

## Baarakɛcogo

1. `INPUT_MODE` sugandi **1. Settings** kɔnɔ.
2. **Runtime → Run all** sugandi.
3. Ni `INPUT_MODE = "upload"` ye, dosiyew sugandi **2. File selection / Google Drive mount** kɔnɔ.
4. ZIP bɛ jigin a yɛrɛ ma baara banin kɔ.

## Sɛbɛnni cogoya, focus mode, ani daɲɛ-gafe

- `OUTPUT_STYLE`: `intended` (kɔrɔlen) sɛbɛnni saniyalen; `verbatim` i ko a fɔra cogo min na.
- `USE_FAST_ENGINE`: ni `True` ye, a bɛ `haas_asr.fast.accelerate(model)` dayɛlɛ (`False` kɔrɔlen).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: a to lankolon walasa ka 0.5–60 s kan bila yɔrɔ 2 na, wala ka MyDrive sira jira.
- `CUSTOM_VOCABULARY`: `Term=reading1,reading2; Term2=reading` sɛbɛn (`=reading` tɛ wajibi ye).

## Waati-taamasiɲɛ cogoyaw

- `none`: waati tɛ yen.
- `subtitle`: SRT ni yɔrɔ-tilalen waatiw ye.

## Decoder

Haas-ja-v1.5 bɛ TDT dɔrɔn baara; CTC tɛ yen.

## Dosiye janw

`CHUNK_SECONDS` bɛ yɔrɔ-tilalen waati kɔlɔsi. Kɔrɔlen hakɛ de ka ɲi tuma caman.

## Kan caman UI

ASR modɛli yɛrɛ ye **Zapɔnkan dɔrɔn** ye. README ani Colab UI bɛ **183 ISO 639 Set 1 kan** bɛɛ la (`sh` tɛ a la).

Angilɛkan (`en`) ye bayɛlɛmali kunfɔlɔ ye. Zapɔnkan (`ja`) ye bayɛlɛmali sɛgɛsɛgɛlen ye min bɛ kɛ `README.md` ye. Kan 181 tɔw bayɛlɛmana ka bɔ Angilɛkan na.

## Kɔlɔsiliw

- Ni GPU tɛ yen, gafe bɛ jɔ.
- Baara fɔlɔ bɛ NeMo ani 1.29 GB modɛli jigin.
- Kuman jan bɛ tila yɔrɔw la kɔnɔna na.

## Kunfɔlɔ ani dilanni

Canonical source minnu bɛ se ka translate:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` ye kunfɔlɔ ye; `locales/ja.json` ye Zapɔnkan bayɛlɛmali sɛgɛsɛgɛlen ye.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Bayɛlɛmali ladonni faralen don CI la.

## Yamaruya

Nin kɛnɛ (repository) bɛ MIT License kɔnɔ. Third Intelligence model tɛ tila yan tugun, a bɛ **Apache-2.0** kɔnɔ. Dɛmɛnan wɛrɛw bɛ ni u yɛrɛ ka yamaruya ye.
