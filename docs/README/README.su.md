# Haas Japanese Colab

Buku catetan Google Colab pikeun nranskripsi audio jeung video basa Jepang ku **Haas-ja-v1.5** ti Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_su.ipynb)

## Fitur

- **Haratis:** Jalan dina runtime GPU haratis Google Colab.
- **ASR Basa Jepang:** Ngagunakeun [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B paraméter) kalawan daya tahan kana sora gandéng jeung tanda baca anu leuwih hadé.
- **Gaya kaluaran:** Pilih antara `intended` (standar) jeung `verbatim`.
- **Modeu fokus:** Bikeun klip rujukan 0.5–60 detik ti hiji panyatur sangkan fokus ka anjeunna nalika sora patumpuk.
- **Kosakata khusus:** Nguatkeun ngaran jeung istilah téknis kalawan cara baca opsional.
- **Mesin gancang opsional:** `USE_FAST_ENGINE` nyaéta `False` sacara standar; aktipkeun pikeun pagawéan panjang atawa loba (~2 menit kompilasi munggaran dina Colab T4).
- **Tanda waktu jeung subtitle:** `subtitle` ngahasilkeun SRT kalawan wates ségmén perkiraan; `none` mareuman waktu.
- **Prosés file panjang:** Ngarojong ogé file audio jeung video anu panjang.
- **Rojongan Google Drive:** Unggah langsung atawa baca ti Google Drive; ZIP hasilna bisa disimpen dina Drive.
- **Rupa-rupa kaluaran:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest jeung ZIP.

## Cara Ngagunakeun

1. Pilih `INPUT_MODE` dina **1. Settings** tuluy saluyukeun setélan séjénna upama perlu.
2. Pilih **Runtime → Run all**.
3. Kalawan `INPUT_MODE = "upload"`, pilih file dina **2. File selection / Google Drive mount**.
4. ZIP hasilna diunduh otomatis sanggeus réngsé.

## Gaya kaluaran, modeu fokus, jeung kosakata khusus

- `OUTPUT_STYLE`: `intended` (standar) méré téks beresih tanpa kecap panyelang; `verbatim` nranskripsi sacara harfiah.
- `USE_FAST_ENGINE`: ngaktipkeun `haas_asr.fast.accelerate(model)` nalika `True` (`False` standar).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: kosongkeun pikeun ngunggah 0.5–60 detik dina bagian 2 atawa bikeun jalur di MyDrive (atawa jalur lengkep).
- `CUSTOM_VOCABULARY`: lebetkeun `Term=reading1,reading2; Term2=reading` (cara baca biasana kana; `=reading` opsional).

## Modeu tanda waktu

- `none`: teu aya informasi waktu.
- `subtitle`: SRT kalawan waktu awal/ahir ségmén perkiraan (lain tingkat kecap).

## Dékoder

Haas-ja-v1.5 ngan ngagunakeun TDT; CTC teu sadia.

## File panjang

`CHUNK_SECONDS` ngatur lilana ségmén internal pikeun file panjang. Nilai standar disarankeun dina kalolobaan kasus.

## Antarmuka multi-basa

Modél ASR sorangan **ngan pikeun basa Jepang**. Lokalisasi README jeung Colab UI ngawengku sakabéh **183 basa aktip ISO 639 Set 1** (iwal `sh`).

Basa Inggris (`en`) mangrupa sumber tarjamahan utama. Basa Jepang (`ja`) mangrupa tarjamahan anu parantos dipariksa sarta disalin jadi `README.md`. 181 basa séjénna ditarjamahkeun tina basa Inggris.

## Catetan

- Buku catetan eureun upama GPU teu sadia.
- Jalanna munggaran ngunduh NeMo jeung modél (~1.29 GB).
- Audio panjang diprosés dina ségmén internal, nu bisa mangaruhan pangwanoh di wates ségmén.

## Sumber utama jeung pangwangunan

Canonical sources anu bisa ditarjamahkeun:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` nyaéta salinan utama anu disingkronkeun. Basa Jepang dijaga dina `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Pangropéa tarjamahan dipisahkeun tina CI biasa.

## Lisénsi

Répositori ieu ngagunakeun Lisénsi MIT. Modél Third Intelligence teu disebarkeun deui di dieu sarta tunduk kana **Apache-2.0**. Katergantungan pihak katilu tetep ngagunakeun lisénsina séwang-séwangan.
