# Haas Japanese Colab

Third Intelligence **Haas-ja-v1.5** apnaqasa japonés audio ukhamarak video qillqt'añataki Google Colab qillqañ panka.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_ay.ipynb)

## Kunjamasa

- **Inaki:** Google Colab inaki GPU runtime ukan irnaqi.
- **Japonés ASR:** [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) apnaqi, niya 0.63B parámetro ukjani modelo.
- **Mistuñ kasta:** `intended` (qallta) ukhamarak `verbatim` taypin mayjt'ayi.
- **Focus mode:** 0.5–60 s ist'añampi mä arsurin arupaki qillqt'i.
- **Sapa maynin aru pirwa:** Sutinakampi técnico arunakampi ch'amañchi.
- **Jank'a motor (munata):** `USE_FAST_ENGINE` qalltan `False`; Colab T4 ukan nayrïr compilación niya 2 minuto apasi.
- **Pacha chimpu ukhamarak subtítulo:** `subtitle` SRT luri; `none` pacha jark'i.
- **Jach'a archivonaka:** Jach'a audio ukhamarak video archivonaka irnaqi.
- **Google Drive yanapa:** Archivonak apkatam jan ukax Google Drive ukat ullart'am; ZIP Drive ukan imasispawa.
- **Walja mistuñanaka:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest, ZIP.

## Kunjams apnaqaña

1. **1. Settings** ukan `INPUT_MODE` chhijllam.
2. **Runtime → Run all** chhijllam.
3. `INPUT_MODE = "upload"` ukampix **2. File selection / Google Drive mount** ukan archivonak chhijllam.
4. Tukuyatat ZIP pachpaki apaqasi.

## Mistuñ kasta, focus mode, ukhamarak aru pirwa

- `OUTPUT_STYLE`: `intended` (qallta) qhana qillqa; `verbatim` arsutäkis ukhama.
- `USE_FAST_ENGINE`: `True` ukächi ukax `haas_asr.fast.accelerate(model)` qhantayi (`False` qalltan).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: sección 2 ukan 0.5–60 s apkatañataki ch'usa jaytam, jan ukax MyDrive thakhi ucham.
- `CUSTOM_VOCABULARY`: `Term=reading1,reading2; Term2=reading` ucham (`=reading` ajllita).

## Pacha chimpu kastanaka

- `none`: janiw pacha yatiyäwix utjkiti.
- `subtitle`: jisk'a t'aqa pachanakampi SRT.

## Decodificador

Haas-ja-v1.5 ukan TDT sapa mayaki apnaqasi; CTC janiw utjkiti.

## Jach'a archivonaka

`CHUNK_SECONDS` jach'a archivonakan t'aqa pachap apnaqi. Qallta jakhuw jilpachax aski.

## Walja arun UI

ASR modelox **japonés arupaki** irnaqi. README ukhamarak Colab UI **183 activo ISO 639 Set 1** arunakaru jaqukipatawa (`sh` janiw uñt'ayatäkiti).

Inglés (`en`) qallta jaqukipañ phujuwa. Japonés (`ja`) uñakipata jaqukipäwiwa, `README.md` ukjam uñstayi. Yaqha 181 arunakax inglés arut jaqukipatawa.

## Yatiyäwinaka

- GPU jan utjipanx pankax sayt'i.
- Nayrïr kutin NeMo ukhamarak niya 1.29 GB modelo apaqasi.
- Jach'a audiox t'aqanakaru jaljataw irnaqasi.

## Qallta phuju ukhamarak luraña

Canonical traducción lurkaña sources:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` qallta uñacht'äwiwa. `locales/ja.json` uñakipata japonés jaqukipäwiwa.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Jaqukipäwi askichañax CI ukat jaljatawa.

## Licencia

Aka repositorio ukax MIT licencia manqhanwa. Third Intelligence modelo ukax janiw akan mayamp lakiraskiti, **Apache-2.0** licencia manqhanwa. Yaqha yanapirinakax jupanakan licencianakapampiw qhiparapxi.
