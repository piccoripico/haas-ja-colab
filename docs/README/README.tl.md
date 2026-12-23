# Haas Japanese Colab

Google Colab notebook para sa pag-transcribe ng audio at video sa wikang Hapon gamit ang **Haas-ja-v1.5** ng Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_tl.ipynb)

## Mga Tampok

- **Libre:** Tumatakbo sa libreng GPU runtime ng Google Colab.
- **ASR sa Wikang Hapon:** Gumagamit ng [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameter) na may pinahusay na paglaban sa ingay at bantas.
- **Mga istilo ng output:** Magpalipat-lipat sa `intended` (default) at `verbatim`.
- **Focus mode:** Magbigay ng 0.5–60 s reference clip ng isang tagapagsalita upang ituon sa kanya ang transkripsyon kapag nagpapatong-patong ang mga boses.
- **Pasadyang bokabularyo:** Palakasin ang mga pangalan at teknikal na termino na may opsyonal na pagbasa.
- **Opsyonal na mabilis na engine:** Ang `USE_FAST_ENGINE` ay `False` bilang default; i-on para sa mahahabang file o batch (~2 minuto unang compilation sa Colab T4).
- **Mga timestamp at subtitle:** Gumagawa ang `subtitle` ng SRT na may tinatayang hangganan ng bahagi; pinapatay ng `none` ang oras.
- **Pagproseso ng mahahabang file:** Sumusuporta rin sa mahahabang audio at video file.
- **Suporta sa Google Drive:** Direktang mag-upload o magbasa mula sa Google Drive; maaaring i-save ang output ZIP sa Drive.
- **Maraming output:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest at ZIP.

## Paggamit

1. Piliin ang `INPUT_MODE` sa **1. Settings** at ayusin ang iba pang setting kung kinakailangan.
2. Piliin ang **Runtime → Run all**.
3. Kapag `INPUT_MODE = "upload"`, pumili ng mga file sa **2. File selection / Google Drive mount**.
4. Awtomatikong mada-download ang output ZIP pagkatapos ng pagproseso.

## Istilo ng output, focus mode at pasadyang bokabularyo

- `OUTPUT_STYLE`: nagbibigay ang `intended` (default) ng malinis na teksto nang walang filler words; literal na nagsasalin ang `verbatim`.
- `USE_FAST_ENGINE`: pinapagana ang `haas_asr.fast.accelerate(model)` kapag `True` (`False` bilang default).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: iwang blangko upang mag-upload ng 0.5–60 s clip sa seksyon 2, o maglagay ng path sa MyDrive (o kumpletong path).
- `CUSTOM_VOCABULARY`: ilagay ang `Term=reading1,reading2; Term2=reading` (karaniwang nasa kana ang pagbasa; opsyonal ang `=reading`).

## Mga mode ng timestamp

- `none`: walang impormasyon ng oras.
- `subtitle`: SRT na may tinatayang oras ng simula/wakas ng mga bahagi (hindi sa antas ng salita).

## Decoder

Gumagamit lamang ang Haas-ja-v1.5 ng TDT; walang CTC.

## Mahahabang file

Kinokontrol ng `CHUNK_SECONDS` ang tagal ng panloob na bahagi para sa mahahabang file. Inirerekomenda ang default na halaga sa karamihan ng mga kaso.

## Lokal na UI

Ang ASR model mismo ay **para sa wikang Hapon lamang**. Sinasaklaw ng lokalisasyon ng README at Colab UI ang lahat ng **183 aktibong wika ng ISO 639 Set 1** (hindi kasama ang lumang `sh`).

Ingles (`en`) ang kanonikal na pinagmulan ng pagsasalin. Hapon (`ja`) ang nasuring salin at kinokopya bilang pangunahing `README.md`. Ang iba pang 181 wika ay isinalin mula sa Ingles.

## Mga Tala

- Hihinto ang notebook kung walang GPU.
- Ida-download sa unang pagtakbo ang NeMo at ang modelo (~1.29 GB).
- Pinoproseso ang mahabang audio sa mga panloob na bahagi, na maaaring makaapekto sa pagkilala sa mga hangganan.

## Kanonikal na pinagmulan at pagbuo

Mga canonical translatable source:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

Ang `locales/en.json` ang naka-sync na kanonikal na kopya. Pinapanatili ang Hapon sa `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Nakahiwalay ang pagpapanatili ng mga salin sa karaniwang CI.

## Lisensya

Ang repositoryong ito ay lisensyado sa ilalim ng Lisensyang MIT. Hindi muling ipinamamahagi rito ang modelo ng Third Intelligence at saklaw ito ng **Apache-2.0**. Pinapanatili ng mga third-party dependency ang kani-kanilang lisensya.
