# Haas Japanese Colab

Buku cathetan Google Colab kanggo transkripsi audio lan video basa Jepang nganggo **Haas-ja-v1.5** saka Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_jv.ipynb)

## Fitur

- **Gratis:** Mlaku ing runtime GPU gratis Google Colab.
- **ASR Basa Jepang:** Nggunakake [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameter) kanthi ketahanan swara rame lan tandha waca sing luwih apik.
- **Gaya asil:** Ganti antarane `intended` (standar) lan `verbatim`.
- **Mode fokus:** Wenehna klip referensi 0.5–60 detik saka siji pamicara kanggo fokus marang dheweke nalika swara numpuk.
- **Kamus khusus:** Nguatake jeneng lan istilah teknis kanthi cara waca opsional.
- **Mesin cepet opsional:** `USE_FAST_ENGINE` iku `False` kanthi standar; aktifake kanggo proses dawa utawa akeh (~2 menit kompilasi pisanan ing Colab T4).
- **Tandha wektu lan subtitle:** `subtitle` ngasilake SRT nganggo wates segmen kira-kira; `none` mateni tandha wektu.
- **File dawa:** Uga ndhukung file audio lan video dawa.
- **Dhukungan Google Drive:** Unggah langsung utawa waca saka Google Drive; ZIP asil bisa disimpen ing Drive.
- **Maneka asil:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest, lan ZIP.

## Cara Nggunakake

1. Pilih `INPUT_MODE` ing **1. Settings** lan atur setelan liyane yen perlu.
2. Pilih **Runtime → Run all**.
3. Kanthi `INPUT_MODE = "upload"`, pilih file ing **2. File selection / Google Drive mount**.
4. ZIP asil diundhuh kanthi otomatis sawise rampung.

## Gaya asil, mode fokus, lan kamus khusus

- `OUTPUT_STYLE`: `intended` (standar) ngasilake teks resik tanpa tembung selingan; `verbatim` nulisake kabeh persis kaya ucapan.
- `USE_FAST_ENGINE`: ngaktifake `haas_asr.fast.accelerate(model)` nalika `True` (`False` standar).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: kosongake kanggo ngunggah 0.5–60 detik ing bagian 2 utawa tulis dalan ing MyDrive (utawa dalan lengkap).
- `CUSTOM_VOCABULARY`: tulis `Term=reading1,reading2; Term2=reading` (cara waca biasane kana; `=reading` opsional).

## Mode tandha wektu

- `none`: ora ana informasi wektu.
- `subtitle`: SRT kanthi wektu wiwitan/pungkasan segmen kira-kira (dudu saben tembung).

## Dekoder

Haas-ja-v1.5 mung nggunakake TDT; CTC ora kasedhiya.

## File dawa

`CHUNK_SECONDS` ngatur dawa segmen internal kanggo file dawa. Nilai standar disaranake ing akeh kahanan.

## Antarmuka multi-basa

Model ASR dhewe **mung kanggo basa Jepang**. Lokalisasi README lan Colab UI nyakup kabeh **183 basa aktif ISO 639 Set 1** (`sh` ora kalebu).

Basa Inggris (`en`) minangka sumber terjemahan utama. Basa Jepang (`ja`) minangka terjemahan sing wis diteliti lan disalin dadi `README.md`. 181 basa liyane diterjemahake saka basa Inggris.

## Cathetan

- Buku cathetan mandheg yen GPU ora kasedhiya.
- Panggunaan pisanan ngundhuh NeMo lan model (~1.29 GB).
- Audio dawa diproses ing segmen internal sing bisa mengaruhi pangenalan ing wates segmen.

## Sumber utama lan panggawean

Sumber canonical sing bisa diterjemahake:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` minangka salinan utama sing disinkronake. Basa Jepang dijaga ing `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Pangopènan terjemahan dipisahake saka CI biasa.

## Lisensi

Repositori iki nduwèni lisènsi MIT. Modèl Third Intelligence ora disebaraké manèh ing kéné lan tundhuk marang **Apache-2.0**. Dependènsi pihak katelu tetep nduwèni lisènsi dhéwé-dhéwé.
