# Haas Japanese Colab

Puta Google Colab no te pāpa'i i te haruru e te video Tāpōnē mā te **Haas-ja-v1.5** no Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_ty.ipynb)

## Mau Huru Ohipa

- **Tāmoni 'ore:** E tere i ni'a i te GPU runtime tāmoni 'ore o Google Colab.
- **ASR Tāpōnē:** E fa'aohipa i te [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters).
- **Mau huru pāpa'ira'a:** Mā'iti i rotopū i te `intended` (mātāmua) 'e te `verbatim`.
- **Focus mode:** Tu'u mai i hō'ē haruru hi'ora'a (0.5–60 s) o hō'ē ta'ata parau no te pāpa'i i tāna noa parau.
- **Pu'e parau ta'a 'ē:** Ha'apūai i te mau i'oa e te mau parau 'ihi.
- **Mātini vitiviti (mā'itira'a):** `USE_FAST_ENGINE` e `False` i te mātāmua; i ni'a i Colab T4 ~2 miniti te compilation mātāmua.
- **Mau tāpa'o taime e te subtitles:** E hāmani te `subtitle` i te SRT; e tāpo'i te `none` i te taime.
- **Mau pu'e roa:** E tūru ato'a i te mau pu'e haruru e video roa.
- **Tūru Google Drive:** Tu'u 'āfaro 'aore rā tai'o mai Google Drive; e nehenehe e tāpe'a i te ZIP i ni'a i Drive.
- **Mau huru pu'e e rave rahi:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest 'e ZIP.

## Huru Fa'aohipara'a

1. Mā'iti i te `INPUT_MODE` i roto i **1. Settings**.
2. Mā'iti **Runtime → Run all**.
3. Mā te `INPUT_MODE = "upload"`, mā'iti i te mau pu'e i roto i **2. File selection / Google Drive mount**.
4. E tīkihia mai te ZIP i muri a'e i te otira'a.

## Huru pāpa'ira'a, focus mode 'e pu'e parau ta'a 'ē

- `OUTPUT_STYLE`: `intended` (mātāmua) pāpa'ira'a mā; `verbatim` mai tei parauhia.
- `USE_FAST_ENGINE`: mai te peu `True`, e fa'a'ora i te `haas_asr.fast.accelerate(model)` (`False` mātāmua).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: vaiiho 'ia pāpū 'ore no te tu'u 0.5–60 s i te tuha'a 2, 'aore rā pāpa'i i te 'ē'a MyDrive.
- `CUSTOM_VOCABULARY`: pāpa'i `Term=reading1,reading2; Term2=reading` (`=reading` mā'itira'a).

## Mau huru taime

- `none`: 'aore e parau no te taime.
- `subtitle`: SRT ma te taime o te mau tuha'a.

## Decoder

E fa'aohipa noa te Haas-ja-v1.5 i te TDT; 'aore e CTC.

## Mau pu'e roa

E fa'atere te `CHUNK_SECONDS` i te roara'a o te mau tuha'a i roto. E maita'i te nūmera mātāmua i te rahira'a o te taime.

## UI i roto i te mau reo rau

Te model ASR iho no te **reo Tāpōnē ana'e**. Te hurira'a o README e Colab UI e tāpo'i i te **mau reo 183 ato'a o ISO 639 Set 1** ('aore e `sh`).

Reo Peretāne (`en`) te tumu o te hurira'a. Reo Tāpōnē (`ja`) te hurira'a hi'opo'ahia 'e te `README.md`. E 181 atu mau reo i hurihia mai te reo Peretāne.

## Ha'apa'ora'a

- E fa'aea te puta mai te peu 'aore e GPU.
- E tīki mai te terera'a mātāmua i te NeMo 'e te model (~1.29 GB).
- E ravera'ahia te haruru roa nā roto i te mau tuha'a i roto.

## Tumu e te hāmanira'a

Mau puna canonical e hurihia:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` te tumu; `locales/ja.json` te hurira'a Tāpōnē hi'opo'ahia.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Ua taa 'ē te fa'a'āfarora'a hurira'a mai te CI.

## Parau Fa'ati'a

Tei raro a'e teie pū'ohu i te Parau Fa'ati'a MIT. E 'ore e tufa fa'ahouhia te model Third Intelligence i'ō nei e tei raro a'e i te **Apache-2.0**. Te tāpe'a nei te tahi atu mau tauiha'a i tō rātou iho parau fa'ati'a.
