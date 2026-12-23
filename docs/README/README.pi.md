# Haas Japanese Colab

Google Colab potthakaṃ Japānabhāsāya sadda-rūpa-likhanāya Third Intelligence-ssa **Haas-ja-v1.5** model-ena.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_pi.ipynb)

## Lakkhaṇāni

- **Nimmūlaṃ:** Google Colab-assa nimmūla-GPU runtime-amhi pavattati.
- **Japāna ASR:** [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters) upayuñjati.
- **Niggamana-vidhiyo:** `intended` (paṭhamaniyataṃ) tathā `verbatim` antare parivattetha.
- **Ekaggatā-vidhi:** Ekassa vattuno 0.5–60 s nidassana-saddaṃ detha.
- **Visesa-padakośa:** Nāmāni ca sippa-padāni ca balavantaṃ karotha.
- **Sīgha-yanta (icchānurūpaṃ):** `USE_FAST_ENGINE` paṭhamaṃ `False`; Colab T4-amhi paṭhama-saṅgahaṇaṃ ~2 minitāni.
- **Kāla-saññā ca upasīsāni ca:** `subtitle` SRT karoti; `none` kālaṃ pidahati.
- **Dīgha-sañcayā:** Dīghā sadda-rūpa-sañcayā pi payojiyanti.
- **Google Drive upatthambha:** Ujuṃ āropetha vā Google Drive-to paṭhatha vā; ZIP Drive-amhi ṭhapetuṃ sakkā.
- **Bahu-niggamanāni:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest ca ZIP.

## Upayogavidhi

1. **1. Settings**-amhi `INPUT_MODE` uccinatha.
2. **Runtime → Run all** uccinatha.
3. `INPUT_MODE = "upload"` saddhiṃ **2. File selection / Google Drive mount**-amhi sañcaye uccinatha.
4. Kamme niṭṭhite ZIP sayameva orohissati.

## Niggamana-vidhi, ekaggatā-vidhi ca visesa-padakośa ca

- `OUTPUT_STYLE`: `intended` (paṭhamaniyataṃ) suddha-ganthaṃ; `verbatim` yathābhāsitaṃ.
- `USE_FAST_ENGINE`: `True` sante `haas_asr.fast.accelerate(model)` vivarati (`False` paṭhamaṃ).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: koṭṭhāsa 2-amhi 0.5–60 s āropetuṃ suññaṃ ṭhapetha vā MyDrive maggaṃ dassetha.
- `CUSTOM_VOCABULARY`: `Term=reading1,reading2; Term2=reading` likhatha (`=reading` icchāya).

## Kāla-saññā-vidhiyo

- `none`: kāla-sūcanā natthi.
- `subtitle`: koṭṭhāsa-kāla-sīmāhi SRT (na pada-vasena).

## Decoder

Haas-ja-v1.5 kevalaṃ TDT upayuñjati; CTC natthi.

## Dīgha-sañcayā

`CHUNK_SECONDS` anto-koṭṭhāsānaṃ āyāmaṃ niyameti. Paṭhamaniyataṃ pamāṇaṃ bahulaṃ pasatthaṃ.

## Bahubhāsā UI

ASR model sayaṃ **Japānabhāsāya yeva**. README ca Colab UI ca **ISO 639 Set 1-assa sabbā 183 pavattamānā bhāsāyo** (`sh` vajjetvā) byāpeti.

Iṅgalīsa (`en`) mūla-parivattana-yoni. Japāna (`ja`) parīkkhita-parivattanaṃ hoti `README.md` rūpena. Aññā 181 bhāsāyo Iṅgalīsato parivattitā.

## Sūcanāni

- Yadi GPU natthi potthakaṃ tiṭṭhati.
- Paṭhamapavattane NeMo ca ~1.29 GB model ca orohanti.
- Dīgho saddo anto-koṭṭhāsesu payojiyati.

## Mūla-yoni ca nibbattanaṃ ca

Anuvādetabbā canonical sources:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` mūla-paṭirūpaṃ; `locales/ja.json` parīkkhita-Japāna-parivattanaṃ.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Parivattana-rakkhā sādhāraṇa-CI-to visuṃ hoti.

## Anujñā

Idaṃ sañcaya-ṭhānaṃ MIT anujñāya heṭṭhā hoti. Third Intelligence model idha na punavitarīyati, **Apache-2.0** anujñāya heṭṭhā hoti. Aññe upanissayā saka-anujñāyo rakkhanti.
