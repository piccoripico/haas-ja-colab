# Haas Japanese Colab

ປຶ້ມບັນທຶກ Google Colab ສຳລັບຖອດສຽງ ແລະ ວິດີໂອພາສາຍີ່ປຸ່ນດ້ວຍ **Haas-ja-v1.5** ຂອງ Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_lo.ipynb)

## ຄຸນສົມບັດ

- **ຟຣີ:** ໃຊ້ງານໄດ້ເທິງ GPU runtime ຟຣີຂອງ Google Colab.
- **ASR ພາສາຍີ່ປຸ່ນ:** ໃຊ້ [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B ພາຣາມິເຕີ) ທີ່ທົນທານຕໍ່ສຽງລົບກວນ ແລະ ໃສ່ເຄື່ອງໝາຍວັກຕອນໄດ້ດີຂຶ້ນ.
- **ຮູບແບບຜົນລັບ:** ສະຫຼັບລະຫວ່າງ `intended` (ຄ່າເລີ່ມຕົ້ນ) ແລະ `verbatim`.
- **ໂໝດໂຟກັສ:** ໃຫ້ຄລິບອ້າງອີງ 0.5–60 ວິນາທີຂອງຜູ້ເວົ້າຄົນດຽວ ເພື່ອໂຟກັສໃສ່ຜູ້ນັ້ນເມື່ອສຽງຊ້ອນກັນ.
- **ຄຳສັບກຳນົດເອງ:** ເພີ່ມການຮູ້ຈຳຊື່ ແລະ ຄຳສັບເຕັກນິກພ້ອມຄຳອ່ານ.
- **ເອັນຈິນໄວ (ທາງເລືອກ):** `USE_FAST_ENGINE` ເປັນ `False` ຕາມຄ່າເລີ່ມຕົ້ນ; ເປີດໃຊ້ສຳລັບໄຟລ໌ຍາວ ຫຼື ຫຼາຍໄຟລ໌ (~2 ນາທີຄອມໄພລ໌ຄັ້ງທຳອິດເທິງ Colab T4).
- **ເວລາ ແລະ ຄຳບັນຍາຍ:** `subtitle` ສ້າງ SRT ດ້ວຍຂອບເຂດເວລາໂດຍປະມານ; `none` ປິດເວລາ.
- **ໄຟລ໌ຍາວ:** ຮອງຮັບໄຟລ໌ສຽງ ແລະ ວິດີໂອຍາວ.
- **ຮອງຮັບ Google Drive:** ອັບໂຫຼດໂດຍກົງ ຫຼື ອ່ານຈາກ Google Drive; ສາມາດບັນທຶກ ZIP ລົງ Drive ໄດ້.
- **ຜົນລັບຫຼາຍຮູບແບບ:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest ແລະ ZIP.

## ວິທີໃຊ້ງານ

1. ເລືອກ `INPUT_MODE` ໃນ **1. Settings** ແລະ ປັບຕັ້ງຄ່າອື່ນໆຖ້າຈຳເປັນ.
2. ເລືອກ **Runtime → Run all**.
3. ດ້ວຍ `INPUT_MODE = "upload"`, ເລືອກໄຟລ໌ໃນ **2. File selection / Google Drive mount**.
4. ໄຟລ໌ ZIP ຈະດາວໂຫຼດອັດຕະໂນມັດຫຼັງປະມວນຜົນແລ້ວ.

## ຮູບແບບຜົນລັບ, ໂໝດໂຟກັສ ແລະ ຄຳສັບກຳນົດເອງ

- `OUTPUT_STYLE`: `intended` (ຄ່າເລີ່ມຕົ້ນ) ໃຫ້ຂໍ້ຄວາມສະອາດບໍ່ມີຄຳສອດແຊກ; `verbatim` ຖອດສຽງຕາມຄຳເວົ້າທຸກຄຳ.
- `USE_FAST_ENGINE`: ເປີດໃຊ້ `haas_asr.fast.accelerate(model)` ເມື່ອເປັນ `True` (`False` ຄ່າເລີ່ມຕົ້ນ).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: ປະວ່າງໄວ້ເພື່ອອັບໂຫຼດ 0.5–60 ວິນາທີໃນສ່ວນທີ 2 ຫຼື ລະບຸເສັ້ນທາງໃນ MyDrive (ຫຼື ເສັ້ນທາງເຕັມ).
- `CUSTOM_VOCABULARY`: ໃສ່ `Term=reading1,reading2; Term2=reading` (ຄຳອ່ານມັກເປັນຄານະ; `=reading` ເປັນທາງເລືອກ).

## ໂໝດເວລາ

- `none`: ບໍ່ມີຂໍ້ມູນເວລາ.
- `subtitle`: SRT ພ້ອມເວລາເລີ່ມ/ສິ້ນສຸດໂດຍປະມານຂອງແຕ່ລະຊ່ວງ (ບໍ່ແມ່ນລະດັບຄຳ).

## ຕົວຖອດລະຫັດ

Haas-ja-v1.5 ໃຊ້ສະເພາະ TDT; ບໍ່ມີ CTC.

## ໄຟລ໌ຍາວ

`CHUNK_SECONDS` ຄວບຄຸມຄວາມຍາວຂອງຊ່ວງພາຍໃນສຳລັບໄຟລ໌ຍາວ. ແນະນຳໃຫ້ໃຊ້ຄ່າເລີ່ມຕົ້ນໃນກໍລະນີສ່ວນໃຫຍ່.

## UI ຫຼາຍພາສາ

ໂມເດວ ASR ເອງຮອງຮັບ **ສະເພາະພາສາຍີ່ປຸ່ນເທົ່ານັ້ນ**. ການແປ README ແລະ Colab UI ຄອບຄຸມ **183 ພາສາທີ່ໃຊ້ງານຂອງ ISO 639 Set 1** (ບໍ່ລວມ `sh`).

ພາສາອັງກິດ (`en`) ເປັນແຫຼ່ງຕົ້ນສະບັບ. ພາສາຍີ່ປຸ່ນ (`ja`) ເປັນການແປທີ່ກວດສອບແລ້ວ ແລະ ຖືກຄັດລອກເປັນ `README.md`. ອີກ 181 ພາສາແມ່ນແປມາຈາກພາສາອັງກິດ.

## ໝາຍເຫດ

- ປຶ້ມບັນທຶກຈະຢຸດຖ້າບໍ່ມີ GPU.
- ການແລ່ນຄັ້ງທຳອິດຈະດາວໂຫຼດ NeMo ແລະ ໂມເດວ (~1.29 GB).
- ສຽງຍາວຖືກປະມວນຜົນເປັນຊ່ວງພາຍໃນ.

## ແຫຼ່ງຕົ້ນສະບັບ ແລະ ການສ້າງ

Canonical sources ທີ່ແປໄດ້:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` ເປັນສະບັບຕົ້ນສະບັບທີ່ຊິ້ງແລ້ວ. ພາສາຍີ່ປຸ່ນເກັບໄວ້ໃນ `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

ການດູແລການແປແຍກອອກຈາກ CI ປົກກະຕິ.

## ໃບອະນຸຍາດ

ຄັງຂໍ້ມູນນີ້ຢູ່ພາຍໃຕ້ໃບອະນຸຍາດ MIT. ໂມເດວ Third Intelligence ບໍ່ໄດ້ຖືກແຈກຢາຍຊ້ຳຢູ່ທີ່ນີ້ ແລະ ຢູ່ພາຍໃຕ້ **Apache-2.0**. ສ່ວນປະກອບພາຍນອກອື່ນໆຍັງຄົງໃຊ້ໃບອະນຸຍາດຂອງຕົນເອງ.
