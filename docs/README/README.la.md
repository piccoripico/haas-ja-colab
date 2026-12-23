# Haas Japanese Colab

Libellus Google Colab ad sonum et imaginem Iaponicam transcribendam cum **Haas-ja-v1.5** societatis Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_la.ipynb)

## Proprietates

- **Gratuitus:** In ambiente GPU gratuito Google Colab currit.
- **ASR Iaponica:** Utitur [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parametris) cum meliore tolerantia strepitus et interpunctione.
- **Styli exitus:** Muta inter `intended` (praedefinitum) et `verbatim`.
- **Modus intentionis:** Praebe fragmentum referentiae 0.5–60 s unius oratoris ut in eum intendatur cum voces miscentur.
- **Vocabularium proprium:** Confirma nomina et terminos technicos cum lectionibus optionalibus.
- **Machina celerrima optionalis:** `USE_FAST_ENGINE` praedefinito `False` est; aperi pro operibus longis vel multis (~2 minutae primae compilationi in Colab T4).
- **Notae temporis et subtituli:** `subtitle` SRT cum finibus approximatis segmentorum generat; `none` tempus removet.
- **Fasciculi longi:** Etiam fasciculos longos soni et imaginis tractat.
- **Auxilium Google Drive:** Directe impone vel ex Google Drive lege; ZIP exitus in Drive servari potest.
- **Plures exitus:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest et ZIP.

## Usus

1. Elige `INPUT_MODE` in **1. Settings** et alias optiones accommoda si opus est.
2. Elige **Runtime → Run all**.
3. Cum `INPUT_MODE = "upload"`, elige fasciculos in **2. File selection / Google Drive mount**.
4. Archivum ZIP exitus automatice post finem deponitur.

## Stylus exitus, modus intentionis et vocabularium proprium

- `OUTPUT_STYLE`: `intended` (praedefinitum) textum purum sine verbis supervacaneis reddit; `verbatim` ad litteram transcribit.
- `USE_FAST_ENGINE`: aperit `haas_asr.fast.accelerate(model)` cum `True` est (`False` praedefinito).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: vacuum relinque ad imponendum 0.5–60 s in sectione 2 vel viam sub MyDrive (aut absolutam) indica.
- `CUSTOM_VOCABULARY`: inscribe `Term=reading1,reading2; Term2=reading` (lectiones plerumque in kana; `=reading` omitti potest).

## Modi notarum temporis

- `none`: nulla informatio temporis.
- `subtitle`: SRT cum temporibus approximatis initii/finis segmentorum (non per verbum).

## Decodificator

Haas-ja-v1.5 solo TDT utitur; CTC non adest.

## Fasciculi longi

`CHUNK_SECONDS` durationem segmentorum internorum pro fasciculis longis regit. Valor praedefinitus plerumque commendatur.

## Interfacies localisata

Exemplar ASR ipsum **soli linguae Iaponicae** destinatum est. Localisatio README et interfaciei Colab omnes **183 linguas activas ISO 639 Set 1** (`sh` exclusa) complectitur.

Anglica (`en`) fons canonicus translationis est. Iaponica (`ja`) translatio recognita est et ut `README.md` principalis exscribitur. Ceterae 181 linguae ex Anglica translatae sunt.

## Notae

- Libellus sistit si GPU non adest.
- Primus cursus NeMo et exemplar (~1.29 GB) deponit.
- Sonus longus in segmentis internis tractatur, quod agnitionem ad fines afficere potest.

## Fons canonicus et generatio

Fontes canonici transferibiles:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` exemplar canonicum synchronizatum est. Iaponica in `locales/ja.json` servatur.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Cura translationum a CI ordinario separata est.

## Licentia

Hoc repositorium sub licentia MIT est. Exemplar Third Intelligence hic non redistribuitur et sub **Apache-2.0** regitur. Aliae dependentiae suas licentias retinent.
