# Haas Japanese Colab

iVola Google Colab me volai kina na rorogo kei na vidio vaka-Japani ena Third Intelligence **Haas-ja-v1.5**.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_fj.ipynb)

## Veika e rawa ni cakava

- **Sega ni saumi:** E cakacaka ena GPU runtime sega ni saumi ni Google Colab.
- **ASR vaka-Japani:** E vakayagataka na [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters).
- **Ivakarau ni volavola:** Veisautaka ena maliwa ni `intended` (taumada) kei na `verbatim`.
- **Focus mode:** Vakauta e dua na rorogo lekaleka (0.5–60 s) ni dua na dauvosa me vakanamata ga vua.
- **iVolavosa digitaki:** Vakaukauwataka na yaca kei na vosa vakacakacaka.
- **Misini totolo (digitaki):** `USE_FAST_ENGINE` e `False` taumada; ena Colab T4 na imatai ni compilation e ~2 na miniti.
- **Gauna kei na subtitle:** `subtitle` e bulia na SRT; `none` e bokoca na gauna.
- **Faile balavu:** E rawa ni cakacakataka na faile rorogo kei na vidio balavu.
- **Veitokoni ni Google Drive:** Vakauta vakadodonu se wilika mai Google Drive; na ZIP e rawa ni maroroi ena Drive.
- **Vuqa na faile:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest, kei na ZIP.

## Kena vakayagataki

1. Digitaka na `INPUT_MODE` ena **1. Settings**.
2. Digitaka na **Runtime → Run all**.
3. Ena `INPUT_MODE = "upload"`, digitaka na faile ena **2. File selection / Google Drive mount**.
4. Ena vakavodoki mai vakai koya na ZIP ni oti.

## Ivakarau ni volavola, focus mode kei na ivolavosa digitaki

- `OUTPUT_STYLE`: `intended` (taumada) e savasava na volavola; `verbatim` me vaka ga e cavuti.
- `USE_FAST_ENGINE`: ni `True` e waqaca na `haas_asr.fast.accelerate(model)` (`False` taumada).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: biuta me lala me vakauti 0.5–60 s ena wase 2, se vola na sala ena MyDrive.
- `CUSTOM_VOCABULARY`: vola `Term=reading1,reading2; Term2=reading` (`=reading` digidigi).

## Ivakarau ni gauna

- `none`: sega na itukutuku ni gauna.
- `subtitle`: SRT ena gauna vakatautauvata ni veitikina.

## Decoder

Haas-ja-v1.5 e vakayagataka ga na TDT; e sega ni tiko na CTC.

## Faile balavu

`CHUNK_SECONDS` e lewa na balavu ni tikina e loma. Na ivakarau taumada e vakaturi ena levu na gauna.

## UI ena veivosa

Na model ASR e baleta ga na **vosa vaka-Japani**. Na vakadewa ni README kei na Colab UI e okata kece na **183 na vosa bulabula ni ISO 639 Set 1** (biuta tani na `sh`).

Vosa vaka-Valagi (`en`) na ivurevure taumada ni vakadewa. Vosa vaka-Japani (`ja`) e vakadewa sa dikevi ka biu me `README.md`. Na 181 tale na vosa era vakadewataki mai na vosa vaka-Valagi.

## iVakasala

- Ena cegu na ivola ke sega na GPU.
- Na imatai ni gauna e vakavodoka na NeMo kei na model (~1.29 GB).
- Na rorogo balavu e wasei e loma.

## iVurevure taumada kei na buli

iVurevure canonical e rawa ni vakadewataki:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` na ivurevure taumada; `locales/ja.json` na vakadewa vaka-Japani sa dikevi.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Na qaravi ni vakadewa e tawasei mai na CI.

## Laiseni

Na valenivola oqo e vakarorogo ki na laiseni MIT. Na ivakaraitaki ni Third Intelligence e sega ni wasei tale eke ka vakarorogo ki na **Apache-2.0**. Era maroroya na nodra dui laiseni na veika tale eso.
