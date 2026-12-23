# Haas Japanese Colab

Buka ea Google Colab ea ho ngola molumo le video ea Sejapane ka **Haas-ja-v1.5** ea Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_st.ipynb)

## Likarolo

- **Mahala:** E sebetsa tikolohong ea GPU ea mahala ea Google Colab.
- **ASR ea Sejapane:** E sebelisa [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters) e nang le bokhoni bo ntlafalitsoeng ba ho mamella lerata le matšoao a puo.
- **Mekhoa ea sephetho:** Khetha pakeng tsa `intended` (ea kamehla) le `verbatim`.
- **Mokhoa oa ho tsepamisa maikutlo:** Fana ka molumo oa mohlala (0.5–60 s) oa sebui se le seng ho tsepama ho sona ha mantsoe a kopana.
- **Mantsoe a ikhethileng:** Matlafatsa mabitso le mantsoe a theknoloji ka mekhoa ea ho bala.
- **Enjene e potlakileng ea boikhethelo:** `USE_FAST_ENGINE` ke `False` ka kamehla; e bule bakeng sa lifaele tse telele kapa tse ngata (~metsotso e 2 compilation ea pele ho Colab T4).
- **Matšoao a nako le li-subtitle:** `subtitle` e etsa SRT ka meeli e hakanyetsoang; `none` e tima nako.
- **Lifaele tse telele:** E tšehetsa le lifaele tse telele tsa molumo le video.
- **Tšehetso ea Google Drive:** Kenya ka kotloloho kapa u bale ho Google Drive; ZIP e ka bolokoa ho Drive.
- **Liphetho tse ngata:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest le ZIP.

## Mokhoa oa ho e sebelisa

1. Khetha `INPUT_MODE` ho **1. Settings** 'me u fetole litlhophiso tse ling ha ho hlokahala.
2. Khetha **Runtime → Run all**.
3. Ka `INPUT_MODE = "upload"`, khetha lifaele ho **2. File selection / Google Drive mount**.
4. ZIP e tla khoasolloa ka bo eona ha mosebetsi o fela.

## Mokhoa oa sephetho, focus mode le mantsoe a ikhethileng

- `OUTPUT_STYLE`: `intended` (ea kamehla) mongolo o hloekileng; `verbatim` lentsoe ka lentsoe.
- `USE_FAST_ENGINE`: ha e le `True`, e bula `haas_asr.fast.accelerate(model)` (`False` ka kamehla).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: tlohela ho se na letho ho kenya 0.5–60 s karolong ea 2 kapa u fane ka tsela ho MyDrive (kapa tsela e felletseng).
- `CUSTOM_VOCABULARY`: kenya `Term=reading1,reading2; Term2=reading` (ho bala hangata ke ka kana; `=reading` ke boikhethelo).

## Mekhoa ea matšoao a nako

- `none`: ha ho tlhahisoleseling ea nako.
- `subtitle`: SRT e nang le nako e hakanyetsoang ea ho qala/ho fela ea likarolo (eseng lentsoe ka lentsoe).

## Decoder

Haas-ja-v1.5 e sebelisa TDT feela; CTC ha e fumanehe.

## Lifaele tse telele

`CHUNK_SECONDS` e laola bolelele ba likarolo tsa kahare bakeng sa lifaele tse telele. Boleng ba kamehla bo khothalletsoa maemong a mangata.

## UI ea lipuo tse ngata

Mohlala oa ASR ka booona ke oa **Sejapane feela**. Phetolelo ea README le Colab UI e akaretsa **lipuo tsohle tse 183 tse sebetsang tsa ISO 639 Set 1** (ntle le `sh`).

Senyesemane (`en`) ke mohloli oa mantlha oa phetolelo. Sejapane (`ja`) ke phetolelo e hlahlobiloeng 'me e kopitsoa e le `README.md`. Lipuo tse ling tse 181 li fetoletsoe ho tsoa Senyesemaneng.

## Lintlha

- Buka e tla ema haeba ho se na GPU.
- Ts'ebetso ea pele e khoasolla NeMo le mohlala (~1.29 GB).
- Molumo o molelele o sebetsoa ka likarolo kahare.

## Mohloli oa mantlha le ho hlahisa

Mehloli ya motheo e ka fetolelwang:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` ke kopi ea mantlha. Sejapane se bolokoa ho `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Tlhokomelo ea liphetolelo e arohane le CI e tloaelehileng.

## Laesense

Polokelo ena e tlas'a Laesense ea MIT. Mohlala oa Third Intelligence ha o abeloe hape mona 'me o tlas'a **Apache-2.0**. Lisebelisoa tse ling li boloka lilaesense tsa tsona.
