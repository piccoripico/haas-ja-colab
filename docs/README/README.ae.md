# Haas Japanese Colab

Google Colab notebook Third Intelligence **Haas-ja-v1.5** vācō nipponica audio ca video nipišta-āi.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_ae.ipynb)

## Višēša

- **Free:** Google Colab free GPU runtime-aēšva karōiti.
- **Nipponica ASR:** [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5), 0.63B parameter model.
- **Output styles:** `intended` (paoirya) ca `verbatim` antarə vīcinaōiti.
- **Focus mode:** 0.5–60 s reference audio aēva mraōtar-āi.
- **Custom vocabulary:** Nāman ca technical terms readings-ca.
- **Optional fast inference engine:** `USE_FAST_ENGINE` paoirya `False`; Colab T4 paoirya compilation ~2 min.
- **Timestamps ca subtitles:** `subtitle` chunk SRT; `none` zrūna-anā.
- **Darəγa files:** Darəγa audio ca video files karōiti.
- **Google Drive:** Direct upload vā Google Drive; ZIP Drive-aēšva dāta.
- **Outputs:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest, ZIP.

## Upayoga

1. **1. Settings** antarə `INPUT_MODE` vīcinaōiti.
2. **Runtime → Run all** vīcinaōiti.
3. `INPUT_MODE = "upload"` haca **2. File selection / Google Drive mount** files vīcinaōiti.
4. Pasca kārya, ZIP download bavaiti.

## Output style, focus mode, ca custom vocabulary

- `OUTPUT_STYLE`: `intended` (paoirya) vā `verbatim`.
- `USE_FAST_ENGINE`: `True` haca `haas_asr.fast.accelerate(model)` (`False` paoirya).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: Section 2 upload (0.5–60 s) vā MyDrive path.
- `CUSTOM_VOCABULARY`: `Term=reading1,reading2; Term2=reading` (`=reading` icchāya).

## Timestamp modes

- `none`: zrūna nōit asti.
- `subtitle`: chunk SRT.

## Decoder

Haas-ja-v1.5 TDT aēva; CTC nōit asti.

## Darəγa files

`CHUNK_SECONDS` chunk zrūna karōiti. Paoirya value vohū asti.

## Vīspā-hizva UI

ASR model **Nipponica aēva** asti. README ca Colab UI **183 active ISO 639 Set 1** hizvā (`sh` apabarata).

English (`en`) canonical source asti. Japanese (`ja`) reviewed translation `README.md`-aēšva asti. Anya 181 locales English-haca translated.

## Sūcanā

- GPU nōit asti, notebook stāiti.
- Paoirya run NeMo ca 1.29 GB model download karōiti.
- Darəγa audio chunk-bāga karōiti.

## Canonical source ca generation

Mūla-parivartana-srotāṃsi:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` canonical snapshot; `locales/ja.json` reviewed Japanese translation.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Translation maintenance CI-haca vīcina.

## License

Imat repository MIT License adha asti. Third Intelligence model idha na-parā-dāta, **Apache-2.0** adha asti. Anya-dependencia svayam license dārayanti.
