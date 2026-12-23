# Haas Japanese Colab

Third Intelligence-ийн **Haas-ja-v1.5** загвараар япон аудио болон видеог текст болгох Google Colab дэвтэр.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_mn.ipynb)

## Боломжууд

- **Үнэгүй:** Google Colab-ийн үнэгүй GPU орчинд ажиллана.
- **Япон ASR:** Шуугианд тэсвэртэй байдал, цэг таслал сайжирсан [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B параметр) загварыг ашиглана.
- **Гаралтын хэв маяг:** `intended` (анхдагч) болон `verbatim` хооронд шилжинэ.
- **Фокус горим:** Дуу давхцсан үед нэг яригчид төвлөрөхийн тулд 0.5–60 сек жишээ клип өгч болно.
- **Тусгай үгийн сан:** Нэр болон мэргэжлийн нэр томьёоны танилтыг сайжруулна.
- **Сонголтоор ашиглах хурдан хөдөлгүүр:** `USE_FAST_ENGINE` анхдагчаар `False`; урт эсвэл олон файлд идэвхжүүлнэ (Colab T4 дээр эхний компиляци ~2 минут).
- **Цагийн тэмдэг ба хадмал:** `subtitle` хэсгийн ойролцоо хилээр SRT үүсгэнэ; `none` цагийг унтраана.
- **Урт файлууд:** Урт аудио болон видео файлыг дэмжинэ.
- **Google Drive дэмжлэг:** Шууд байршуулах эсвэл Google Drive-аас унших; гаралтын ZIP-ийг Drive-д хадгалж болно.
- **Олон гаралт:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest ба ZIP.

## Ашиглах заавар

1. **1. Settings** хэсэгт `INPUT_MODE`-оо сонгож шаардлагатай бол бусад тохиргоог тааруулна.
2. **Runtime → Run all** сонгоно.
3. `INPUT_MODE = "upload"` үед **2. File selection / Google Drive mount** хэсэгт файлаа сонгоно.
4. Боловсруулалт дууссаны дараа ZIP автоматаар татагдана.

## Гаралтын хэв маяг, фокус горим ба тусгай үгийн сан

- `OUTPUT_STYLE`: `intended` (анхдагч) нь цэвэр уншигдахуйц текст өгнө; `verbatim` нь үгчлэн буулгана.
- `USE_FAST_ENGINE`: `True` үед `haas_asr.fast.accelerate(model)` идэвхжинэ (`False` анхдагч).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: 2-р хэсэгт 0.5–60 сек клип байршуулах бол хоосон орхи эсвэл MyDrive зам (эсвэл бүрэн зам) заана.
- `CUSTOM_VOCABULARY`: `Term=reading1,reading2; Term2=reading` гэж оруулна (дуудлага ихэвчлэн кана; `=reading` заавал биш).

## Цагийн тэмдгийн горимууд

- `none`: цагийн мэдээлэлгүй.
- `subtitle`: аудио хэсгийн ойролцоо эхлэх/дуусах цагтай SRT (үгийн түвшнийх биш).

## Декодер

Haas-ja-v1.5 нь зөвхөн TDT ашиглана; CTC байхгүй.

## Урт файлууд

`CHUNK_SECONDS` нь урт файлын дотоод хэсгийн уртыг удирдана. Ихэнх тохиолдолд анхдагч утгыг зөвлөнө.

## Олон хэлний UI

ASR загвар өөрөө **зөвхөн япон хэлэнд зориулагдсан**. README болон Colab UI орчуулга нь **ISO 639 Set 1-ийн бүх 183 идэвхтэй хэлийг** (`sh`-ээс бусад) хамарна.

Англи хэл (`en`) нь үндсэн эх үүсвэр. Япон хэл (`ja`) нь хянагдсан орчуулга бөгөөд үндсэн `README.md` болгон хуулагдана. Бусад 181 хэлийг англи хэлнээс орчуулсан.

## Тэмдэглэл

- GPU байхгүй бол дэвтэр зогсоно.
- Анхны ажиллуулалтаар NeMo болон загвар (~1.29 GB) татагдана.
- Урт аудиог дотоод хэсгүүдээр боловсруулдаг тул хил дээр танилтад нөлөөлж болно.

## Үндсэн эх ба үүсгэлт

Орчуулах үндсэн эх сурвалжууд:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` нь синхрончлагдсан үндсэн хуулбар. Япон хэл `locales/ja.json`-д хадгалагдана.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Орчуулгын арчилгаа нь энгийн CI-аас тусдаа.

## Лиценз

Энэхүү сан нь MIT лицензтэй. Third Intelligence загварыг энд дахин түгээхгүй бөгөөд **Apache-2.0** лиценз үйлчилнэ. Гуравдагч талын сангууд өөрсдийн лицензийг хадгална.
