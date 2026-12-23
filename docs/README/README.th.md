# Haas Japanese Colab

สมุดบันทึก Google Colab สำหรับถอดเสียงและวิดีโอภาษาญี่ปุ่นด้วย **Haas-ja-v1.5** ของ Third Intelligence

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_th.ipynb)

## คุณสมบัติ

- **ฟรี:** ทำงานบนรันไทม์ GPU ฟรีของ Google Colab
- **ASR ภาษาญี่ปุ่น:** ใช้ [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B พารามิเตอร์) ที่ทนทานต่อเสียงรบกวนและใส่เครื่องหมายวรรคตอนได้ดีขึ้น
- **รูปแบบผลลัพธ์:** สลับระหว่าง `intended` (ค่าเริ่มต้น) และ `verbatim`
- **โหมดโฟกัส:** แนบคลิปอ้างอิง 0.5–60 วินาทีของผู้พูดหนึ่งคนเพื่อโฟกัสเฉพาะคนนั้นเมื่อเสียงซ้อนทับกัน
- **คำศัพท์กำหนดเอง:** เพิ่มการรู้จำชื่อและศัพท์เทคนิคพร้อมคำอ่าน
- **เอนจินเร็ว (ตัวเลือกเสริม):** `USE_FAST_ENGINE` เป็น `False` โดยค่าเริ่มต้น เปิดใช้สำหรับงานยาวหรือหลายไฟล์ (~2 นาทีสำหรับคอมไพล์ครั้งแรกบน Colab T4)
- **การประทับเวลาและคำบรรยาย:** `subtitle` สร้าง SRT ด้วยขอบเขตช่วงเวลาโดยประมาณ; `none` ปิดเวลา
- **ไฟล์ยาว:** รองรับไฟล์เสียงและวิดีโอความยาวมาก
- **รองรับ Google Drive:** อัปโหลดโดยตรงหรืออ่านจาก Google Drive และสามารถบันทึก ZIP ลง Drive ได้
- **ผลลัพธ์หลายรูปแบบ:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest และ ZIP

## วิธีใช้งาน

1. เลือก `INPUT_MODE` ใน **1. Settings** และปรับตั้งค่าอื่นๆ ตามต้องการ
2. เลือก **Runtime → Run all**
3. เมื่อใช้ `INPUT_MODE = "upload"` ให้เลือกไฟล์ใน **2. File selection / Google Drive mount**
4. ไฟล์ ZIP ผลลัพธ์จะดาวน์โหลดอัตโนมัติเมื่อเสร็จสิ้น

## รูปแบบผลลัพธ์ โหมดโฟกัส และคำศัพท์กำหนดเอง

- `OUTPUT_STYLE`: `intended` (ค่าเริ่มต้น) ให้ข้อความสะอาดอ่านง่าย; `verbatim` ถอดเสียงตามคำพูดทุกคำ
- `USE_FAST_ENGINE`: เปิดใช้ `haas_asr.fast.accelerate(model)` เมื่อเป็น `True` (`False` ค่าเริ่มต้น)
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: เว้นว่างไว้เพื่ออัปโหลดคลิป 0.5–60 วินาทีในส่วนที่ 2 หรือระบุพาธใน MyDrive (หรือพาธแบบเต็ม)
- `CUSTOM_VOCABULARY`: ป้อน `Term=reading1,reading2; Term2=reading` (คำอ่านมักเป็นคานะ; `=reading` เป็นตัวเลือกเสริม)

## โหมดการประทับเวลา

- `none`: ไม่มีข้อมูลเวลา
- `subtitle`: SRT พร้อมเวลาเริ่มต้น/สิ้นสุดโดยประมาณของช่วงเสียง (ไม่ใช่ระดับคำ)

## ตัวถอดรหัส (Decoder)

Haas-ja-v1.5 ใช้เฉพาะ TDT; ไม่มี CTC

## ไฟล์ยาว

`CHUNK_SECONDS` ควบคุมความยาวของช่วงเสียงภายในสำหรับไฟล์ยาว แนะนำให้ใช้ค่าเริ่มต้นในกรณีส่วนใหญ่

## UI หลายภาษา

ตัวโมเดล ASR รองรับ **เฉพาะภาษาญี่ปุ่นเท่านั้น** การแปล README และ Colab UI ครอบคลุม **183 ภาษาที่ใช้งานอยู่ของ ISO 639 Set 1** (ไม่รวม `sh` ที่ยกเลิกแล้ว)

ภาษาอังกฤษ (`en`) เป็นต้นฉบับหลัก ภาษาญี่ปุ่น (`ja`) เป็นฉบับแปลที่ผ่านการตรวจสอบและคัดลอกเป็น `README.md` หลัก ส่วนอีก 181 ภาษาแปลจากภาษาอังกฤษ

## หมายเหตุ

- สมุดบันทึกจะหยุดหากไม่มี GPU
- การรันครั้งแรกจะดาวน์โหลด NeMo และโมเดล (~1.29 GB)
- เสียงยาวจะถูกประมวลผลเป็นช่วงย่อยภายใน ซึ่งอาจส่งผลต่อการรู้จำบริเวณรอยต่อ

## ต้นฉบับหลักและการสร้างไฟล์

Canonical sources ที่แปลได้:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` คือสำเนาต้นฉบับที่ซิงค์แล้ว ภาษาญี่ปุ่นดูแลรักษาใน `locales/ja.json`

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

การดูแลคำแปลแยกต่างหากจาก CI ปกติ

## สัญญาอนุญาต

คลังข้อมูลนี้อยู่ภายใต้สัญญาอนุญาต MIT โมเดลของ Third Intelligence ไม่ได้นำมาแจกจ่ายซ้ำที่นี่และอยู่ภายใต้ **Apache-2.0** ส่วนประกอบภายนอกอื่นๆ ยังคงอยู่ภายใต้สัญญาอนุญาตของตนเอง
