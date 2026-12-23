# Haas Japanese Colab

Akwụkwọ ndetu Google Colab maka idegharị ọdịyo na vidiyo Japan na **Haas-ja-v1.5** nke Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_ig.ipynb)

## Njirimara

- **N'efu:** Ọ na-arụ ọrụ na GPU runtime efu nke Google Colab.
- **ASR Japan:** Na-eji [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters) nwere ikike iguzogide mkpọtụ na akara edemede ka mma.
- **Ụdị mmepụta:** Gbanwee n'etiti `intended` (ndabara) na `verbatim`.
- **Ọnọdụ ilekwasị anya:** Nye obere ọdịyo ntụaka (0.5–60 s) nke otu onye iji lekwasị anya n'okwu ya mgbe olu jikọtara.
- **Okwu omenala:** Mee ka nchọpụta aha na okwu nka sikwuo ike.
- **Igwe ngwa ngwa nhọrọ:** `USE_FAST_ENGINE` bụ `False` na ndabara; gbanye maka ọrụ ogologo ma ọ bụ ọtụtụ faịlụ (~nkeji 2 maka nchịkọta mbụ na Colab T4).
- **Akara oge na ndepụta okwu:** `subtitle` na-emepụta SRT nwere ókè oge nke akụkụ; `none` na-agbanyụ oge.
- **Nhazi faịlụ ogologo:** Na-akwado faịlụ ọdịyo na vidiyo ogologo.
- **Nkwado Google Drive:** Bulite ozugbo ma ọ bụ gụọ site na Google Drive; enwere ike ịchekwa ZIP na Drive.
- **Mmepụta dị iche iche:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest na ZIP.

## Otu esi eji ya

1. Họrọ `INPUT_MODE` na **1. Settings** ma hazie ntọala ndị ọzọ ma ọ dị mkpa.
2. Họrọ **Runtime → Run all**.
3. Na `INPUT_MODE = "upload"`, họrọ faịlụ na **2. File selection / Google Drive mount**.
4. A na-ebudata ZIP na akpaghị aka mgbe nhazi gwụchara.

## Ụdị mmepụta, ọnọdụ ilekwasị anya na okwu omenala

- `OUTPUT_STYLE`: `intended` (ndabara) na-ewepụta ederede dị ọcha; `verbatim` na-ede ihe niile dịka e si kwuo.
- `USE_FAST_ENGINE`: na-agbanye `haas_asr.fast.accelerate(model)` mgbe ọ bụ `True` (`False` na ndabara).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: hapụ ka ọ tọgbọ chakoo iji bulite 0.5–60 s na ngalaba 2, ma ọ bụ nye ụzọ n'okpuru MyDrive (ma ọ bụ ụzọ zuru ezu).
- `CUSTOM_VOCABULARY`: tinye `Term=reading1,reading2; Term2=reading` (ọgụgụ na-abụkarị na kana; `=reading` bụ nhọrọ).

## Ụdị akara oge

- `none`: enweghị ozi oge.
- `subtitle`: SRT nwere oge mmalite/ọgwụgwụ akụkụ (ọ bụghị nke okwu n'otu n'otu).

## Decoder

Haas-ja-v1.5 na-eji TDT naanị; CTC adịghị.

## Faịlụ ogologo

`CHUNK_SECONDS` na-achịkwa ogologo akụkụ n'ime maka faịlụ ogologo. A na-akwado ọnụọgụ ndabara n'ọtụtụ oge.

## UI asụsụ dị iche iche

Ụdị ASR n'onwe ya bụ **maka asụsụ Japan naanị**. Ntụgharị asụsụ README na Colab UI kpuchiri **asụsụ 183 na-arụ ọrụ nke ISO 639 Set 1** (`sh` ewepụrụ).

Bekee (`en`) bụ isi mmalite ntụgharị asụsụ. Japan (`ja`) bụ ntụgharị enyochara ma detuo ya dịka `README.md`. Asụsụ 181 ndị ọzọ ka atụgharịrị site na Bekee.

## Ndetu

- Akwụkwọ ndetu na-akwụsị ma ọ bụrụ na enweghị GPU.
- Ọsọ mbụ na-ebudata NeMo na ụdị ahụ (~1.29 GB).
- A na-ahazi ọdịyo ogologo n'akụkụ n'ime, nke nwere ike imetụta nchọpụta na ókè.

## Isi mmalite na mmepụta

Canonical sources enwere ike ịtụgharị:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` bụ nnomi isi mmalite. A na-echekwa Japan na `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Nlekọta ntụgharị asụsụ dị iche na CI nkịtị.

## Ikikere

Ebe nchekwa a dị n'okpuru ikike MIT. A naghị ekesaghachi model Third Intelligence ebe a ma ọ dị n'okpuru **Apache-2.0**. Ngwa ndị ọzọ na-ejide ikike nke ha.
