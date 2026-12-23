# Haas Japanese Colab

Kaye Google Colab pou transkri odyo ak videyo an japonè ak **Haas-ja-v1.5** soti nan Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_ht.ipynb)

## Karakteristik

- **Gratis:** Li mache sou GPU gratis Google Colab la.
- **ASR japonè:** Li itilize [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B paramèt) ak pi bon rezistans kont bri ak ponktyasyon.
- **Stil sòti:** Chanje ant `intended` (pa defo) ak `verbatim`.
- **Mòd konsantrasyon:** Bay yon ti odyo referans (0.5–60 s) yon sèl moun pou konsantre sou li lè plizyè vwa melanje.
- **Vokabilè pèsonalize:** Ranfòse non ak tèm teknik ak lekti opsyonèl.
- **Motè rapid opsyonèl:** `USE_FAST_ENGINE` se `False` pa defo; aktive pou gwo travay oswa pakèt (~2 minit pou premye konpilasyon sou Colab T4).
- **Makè tan ak soutit:** `subtitle` jenere SRT ak limit apwoksimatif moso yo; `none` dezaktive tan.
- **Tretman fichye long:** Li trete fichye odyo ak videyo long tou.
- **Sipò Google Drive:** Voye dirèkteman oswa li depi Google Drive; ou ka sove ZIP la sou Drive.
- **Plizyè sòti:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest ak ZIP.

## Kijan pou itilize

1. Chwazi `INPUT_MODE` nan **1. Settings** epi ajiste lòt paramèt si sa nesesè.
2. Chwazi **Runtime → Run all**.
3. Ak `INPUT_MODE = "upload"`, chwazi fichye yo nan **2. File selection / Google Drive mount**.
4. ZIP sòti a telechaje otomatikman lè tretman an fini.

## Stil sòti, mòd konsantrasyon ak vokabilè pèsonalize

- `OUTPUT_STYLE`: `intended` (pa defo) bay yon tèks pwòp san mo ranpli; `verbatim` transkri mo pou mo.
- `USE_FAST_ENGINE`: aktive `haas_asr.fast.accelerate(model)` lè li `True` (`False` pa defo).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: kite vid pou voye yon klip 0.5–60 s nan seksyon 2 oswa bay yon chemen anba MyDrive (oswa konplè).
- `CUSTOM_VOCABULARY`: tape `Term=reading1,reading2; Term2=reading` (lekti anjeneral an kana; `=reading` opsyonèl).

## Mòd makè tan

- `none`: pa gen enfòmasyon tan.
- `subtitle`: SRT ak lè kòmansman/fen apwoksimatif moso yo (pa aliyaj pa mo).

## Dekodè

Haas-ja-v1.5 itilize TDT sèlman; CTC pa disponib.

## Fichye long

`CHUNK_SECONDS` kontwole dire moso entèn yo pou fichye long. Valè pa defo a rekòmande nan pifò ka yo.

## Entèfas lokalize

Modèl ASR la li menm se **pou japonè sèlman**. Lokalizasyon README ak entèfas Colab kouvri tout **183 lang aktif ISO 639 Set 1** yo (eksepte `sh`).

Anglè (`en`) se sous tradiksyon kanonik la. Japonè (`ja`) se yon tradiksyon revize epi li kopye kòm `README.md`. Lòt 181 lang yo tradui soti nan anglè.

## Nòt

- Kaye a rete si pa gen GPU disponib.
- Premye ekzekisyon an telechaje NeMo ak modèl la (~1.29 GB).
- Odyo long trete an moso entèn, sa ki ka afekte rekonesans lan nan limit yo.

## Sous kanonik ak jenerasyon

Sous canonical ki ka tradui:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` se kopi kanonik senkronize a. Japonè kenbe nan `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Antretyen tradiksyon yo separe ak CI nòmal.

## Lisans

Depo sa a anba lisans MIT. Modèl Third Intelligence la pa redistribiye isit la epi li anba **Apache-2.0**. Lòt depandans yo kenbe pwòp lisans pa yo.
