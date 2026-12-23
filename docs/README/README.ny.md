# Haas Japanese Colab

Buku la Google Colab lolembera mawu ndi makanema a Chijapani ndi **Haas-ja-v1.5** ya Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_ny.ipynb)

## Zinthu zofunika

- **Zaulere:** Zimagwira ntchito pa GPU runtime yaulere ya Google Colab.
- **ASR ya Chijapani:** Chimagwiritsa ntchito [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters) ndi mphamvu yopirira phokoso ndi zizindikiro zolembera zabwino.
- **Masitayilo otulutsira:** Sinthani pakati pa `intended` (yoyambira) ndi `verbatim`.
- **Focus mode:** Perekani mawu achitsanzo (0.5–60 s) a wolankhula mmodzi kuti muyang'ane pa iye mawu akasakanikirana.
- **Mawu apadera:** Limbitsani kuzindikira mayina ndi mawu aukadaulo.
- **Injini yachangu yosankha:** `USE_FAST_ENGINE` ndi `False` poyambira; tsegulani pamafayilo aatali kapena ambiri (~mphindi 2 compilation yoyamba pa Colab T4).
- **Nthawi ndi subtitles:** `subtitle` imapanga SRT ndi malire a zigawo; `none` imatseka nthawi.
- **Mafayilo aatali:** Imathandizanso mafayilo aatali a mawu ndi makanema.
- **Thandizo la Google Drive:** Kwezani mwachindunji kapena werengani ku Google Drive; ZIP ikhoza kusungidwa ku Drive.
- **Zotuluka zambiri:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest ndi ZIP.

## Momwe mungagwiritsire ntchito

1. Sankhani `INPUT_MODE` mu **1. Settings** ndikusintha zoikamo zina ngati kuli kofunika.
2. Sankhani **Runtime → Run all**.
3. Ndi `INPUT_MODE = "upload"`, sankhani mafayilo mu **2. File selection / Google Drive mount**.
4. ZIP idzatsitsidwa yokha ntchito ikatha.

## Sitayilo yotulutsira, focus mode ndi mawu apadera

- `OUTPUT_STYLE`: `intended` (yoyambira) imapereka mawu oyera; `verbatim` imalemba liwu ndi liwu.
- `USE_FAST_ENGINE`: ikakhala `True`, imatsegula `haas_asr.fast.accelerate(model)` (`False` poyambira).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: siyani chopanda kanthu kuti mukweze 0.5–60 s mu gawo 2 kapena lembani njira ku MyDrive (kapena njira yonse).
- `CUSTOM_VOCABULARY`: lembani `Term=reading1,reading2; Term2=reading` (kuwelenga nthawi zambiri mu kana; `=reading` ndi chosankha).

## Mitundu ya nthawi

- `none`: palibe chidziwitso cha nthawi.
- `subtitle`: SRT yokhala ndi nthawi yoyambira/yothera ya zigawo (osati pa liwu).

## Decoder

Haas-ja-v1.5 imagwiritsa ntchito TDT yokha; CTC palibe.

## Mafayilo aatali

`CHUNK_SECONDS` imayang'anira kutalika kwa zigawo mkati. Mtengo woyambira ndi wovomerezeka nthawi zambiri.

## UI ya zinenero zambiri

Chitsanzo cha ASR chokha ndi **cha Chijapani chokha**. Kumasulira kwa README ndi Colab UI kumaphimba **zinenero zonse 183 za ISO 639 Set 1** (kupatula `sh`).

Chingerezi (`en`) ndiye gwero loyambira la kumasulira. Chijapani (`ja`) ndi kumasulira kowunikiridwa ndipo kumatengedwa ngati `README.md`. Zinenero zina 181 zidasandulizidwa kuchokera ku Chingerezi.

## Zindikirani

- Bukuli limaima ngati palibe GPU.
- Ulendo woyamba umatsitsa NeMo ndi chitsanzo (~1.29 GB).
- Mawu aatali amakonzedwa m'zigawo mkati, zomwe zingakhudze kuzindikira pamalire.

## Gwero loyambira ndi kupanga

Magwero a canonical omasuliridwa:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` ndiye kope yoyambira. Chijapani chimasungidwa mu `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Kusamalira kumasulira kwalekanitsidwa ndi CI yanthawi zonse.

## Chilolezo

Nkhokwe iyi ili pansi pa chilolezo cha MIT. Chitsanzo cha Third Intelligence sichigawidwanso pano ndipo chili pansi pa **Apache-2.0**. Zinthu zina zodaliridwa zimasunga zilolezo zawo.
