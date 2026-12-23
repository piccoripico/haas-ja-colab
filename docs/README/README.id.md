# Haas Japanese Colab

Notebook Google Colab untuk mentranskripsi audio dan video berbahasa Jepang dengan **Haas-ja-v1.5** dari Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_id.ipynb)

## Fitur

- **Gratis:** Berjalan di runtime GPU gratis Google Colab.
- **ASR Bahasa Jepang:** Menggunakan [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameter) dengan ketahanan kebisingan dan tanda baca yang ditingkatkan.
- **Gaya keluaran:** Pilih antara `intended` (bawaan) dan `verbatim`.
- **Mode fokus:** Berikan klip referensi 0.5–60 detik dari satu pembicara untuk berfokus padanya saat suara tumpang tindih.
- **Kosakata kustom:** Tingkatkan pengenalan nama dan istilah teknis dengan cara baca opsional.
- **Mesin cepat opsional:** `USE_FAST_ENGINE` bernilai `False` secara bawaan; aktifkan untuk file panjang atau batch (~2 menit kompilasi pertama di Colab T4).
- **Penanda waktu dan takarir:** `subtitle` menghasilkan SRT dengan batas segmen perkiraan; `none` menonaktifkan penanda waktu.
- **Pemrosesan file panjang:** Mendukung file audio dan video berdurasi panjang.
- **Dukungan Google Drive:** Unggah langsung atau baca dari Google Drive; ZIP keluaran dapat disimpan ke Drive.
- **Berbagai keluaran:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest, dan ZIP.

## Cara Penggunaan

1. Pilih `INPUT_MODE` di **1. Settings** dan sesuaikan pengaturan lain jika perlu.
2. Pilih **Runtime → Run all**.
3. Dengan `INPUT_MODE = "upload"`, pilih file di **2. File selection / Google Drive mount**.
4. ZIP keluaran diunduh otomatis setelah pemrosesan selesai.

## Gaya keluaran, mode fokus, dan kosakata kustom

- `OUTPUT_STYLE`: `intended` (bawaan) menghasilkan teks bersih tanpa kata pengisi; `verbatim` mentranskripsi secara harfiah.
- `USE_FAST_ENGINE`: mengaktifkan `haas_asr.fast.accelerate(model)` saat `True` (`False` bawaan).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: kosongkan untuk mengunggah klip 0.5–60 detik di bagian 2, atau tentukan jalur di MyDrive (atau jalur absolut).
- `CUSTOM_VOCABULARY`: masukkan `Term=reading1,reading2; Term2=reading` (cara baca biasanya dalam kana; `=reading` opsional).

## Mode penanda waktu

- `none`: tanpa informasi waktu.
- `subtitle`: SRT dengan perkiraan waktu mulai/akhir segmen (bukan penyelarasan tingkat kata).

## Dekoder

Haas-ja-v1.5 hanya menggunakan TDT; CTC tidak tersedia.

## File panjang

`CHUNK_SECONDS` mengatur durasi segmen internal untuk file panjang. Nilai bawaan disarankan untuk sebagian besar kasus.

## Antarmuka terlokalisasi

Model ASR sendiri **khusus bahasa Jepang**. Lokalisasi README dan antarmuka Colab mencakup seluruh **183 bahasa aktif ISO 639 Set 1** (tidak termasuk `sh` yang usang).

Bahasa Inggris (`en`) adalah sumber terjemahan kanonis. Bahasa Jepang (`ja`) merupakan terjemahan yang telah ditinjau dan disalin sebagai `README.md` utama. 181 bahasa lainnya diterjemahkan dari bahasa Inggris.

## Catatan

- Notebook berhenti jika GPU tidak tersedia.
- Eksekusi pertama mengunduh NeMo dan model (~1.29 GB).
- Audio panjang diproses dalam segmen internal sehingga pengenalan di sekitar batas segmen dapat terpengaruh.

## Sumber kanonis dan pembuatan

Sumber kanonik yang dapat diterjemahkan:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` adalah salinan kanonis tersinkronisasi. Bahasa Jepang dipelihara di `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Pemeliharaan terjemahan dipisahkan dari CI biasa.

## Lisensi

Repositori ini berlisensi MIT. Model Third Intelligence tidak didistribusikan ulang di sini dan tunduk pada lisensi **Apache-2.0**. Dependensi pihak ketiga tetap mengikuti lisensinya masing-masing.
