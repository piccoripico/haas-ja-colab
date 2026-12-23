# Haas Japanese Colab

Buku nota Google Colab untuk mentranskripsi audio dan video berbahasa Jepun dengan **Haas-ja-v1.5** daripada Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_ms.ipynb)

## Ciri-ciri

- **Percuma:** Berjalan pada masa jalan GPU percuma Google Colab.
- **ASR Bahasa Jepun:** Menggunakan [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameter) dengan ketahanan bunyi bising dan tanda baca yang dipertingkatkan.
- **Gaya output:** Tukar antara `intended` (lalai) dan `verbatim`.
- **Mod fokus:** Berikan klip rujukan 0.5–60 saat bagi seorang penutur untuk memfokus kepadanya apabila suara bertindih.
- **Perbendaharaan kata tersuai:** Kukuhkan pengecaman nama dan istilah teknikal dengan bacaan pilihan.
- **Enjin pantas pilihan:** `USE_FAST_ENGINE` adalah `False` secara lalai; aktifkan untuk fail panjang atau berkelompok (~2 minit kompilasi pertama pada Colab T4).
- **Cap masa dan sari kata:** `subtitle` menjana SRT dengan sempadan segmen anggaran; `none` menyahdayakan masa.
- **Pemprosesan fail panjang:** Menyokong fail audio dan video yang panjang.
- **Sokongan Google Drive:** Muat naik terus atau baca dari Google Drive; ZIP output boleh disimpan ke Drive.
- **Pelbagai output:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest dan ZIP.

## Cara Penggunaan

1. Pilih `INPUT_MODE` dalam **1. Settings** dan laraskan tetapan lain jika perlu.
2. Pilih **Runtime → Run all**.
3. Dengan `INPUT_MODE = "upload"`, pilih fail dalam **2. File selection / Google Drive mount**.
4. ZIP output dimuat turun secara automatik selepas pemprosesan.

## Gaya output, mod fokus dan perbendaharaan kata tersuai

- `OUTPUT_STYLE`: `intended` (lalai) menghasilkan teks bersih tanpa kata pengisi; `verbatim` mentranskripsi secara harfiah.
- `USE_FAST_ENGINE`: mengaktifkan `haas_asr.fast.accelerate(model)` apabila `True` (`False` lalai).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: biarkan kosong untuk memuat naik klip 0.5–60 saat di bahagian 2, atau berikan laluan di bawah MyDrive (atau laluan mutlak).
- `CUSTOM_VOCABULARY`: masukkan `Term=reading1,reading2; Term2=reading` (bacaan biasanya dalam kana; `=reading` adalah pilihan).

## Mod cap masa

- `none`: tiada maklumat masa.
- `subtitle`: SRT dengan anggaran masa mula/tamat segmen (bukan penjajaran peringkat perkataan).

## Penyahkod

Haas-ja-v1.5 hanya menggunakan TDT; CTC tidak tersedia.

## Fail panjang

`CHUNK_SECONDS` mengawal tempoh segmen dalaman untuk fail panjang. Nilai lalai disyorkan dalam kebanyakan kes.

## Antara muka setempat

Model ASR sendiri adalah **untuk bahasa Jepun sahaja**. Penyetempatan README dan UI Colab merangkumi semua **183 bahasa aktif ISO 639 Set 1** (tidak termasuk `sh` yang lapuk).

Bahasa Inggeris (`en`) ialah sumber terjemahan kanonik. Bahasa Jepun (`ja`) ialah terjemahan yang disemak dan disalin sebagai `README.md` utama. 181 bahasa lain diterjemahkan daripada bahasa Inggeris.

## Nota

- Buku nota berhenti jika GPU tidak tersedia.
- Larian pertama memuat turun NeMo dan model (~1.29 GB).
- Audio panjang diproses dalam segmen dalaman, yang boleh menjejaskan pengecaman di sempadan.

## Sumber kanonik dan penjanaan

Sumber canonical yang boleh diterjemah:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` ialah salinan kanonik yang disegerakkan. Bahasa Jepun diselenggara dalam `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Penyelenggaraan terjemahan dipisahkan daripada CI biasa.

## Lesen

Repositori ini dilesenkan di bawah Lesen MIT. Model Third Intelligence tidak diedarkan semula di sini dan tertakluk kepada **Apache-2.0**. Kebergantungan pihak ketiga mengekalkan lesen masing-masing.
