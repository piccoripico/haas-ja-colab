# Haas Japanese Colab

Google Colab allattaavik Japanimiutut nipit videollu allanngortinnissaannut Third Intelligence **Haas-ja-v1.5** atorlugu.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_kl.ipynb)

## Piginnaasat

- **Akeqanngitsoq:** Google Colab-ip GPU runtime-ani akeqanngitsumi ingerlasarpoq.
- **Japanimiutut ASR:** [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parameters) atorpaa.
- **Allannerup ilusii:** `intended` (nalinginnaasoq) aamma `verbatim` akornanni toqqaagit.
- **Focus mode:** Oqaluttup ataatsip nipaanik 0.5–60 s ilanngussigit nipit katikkaangata taanna kisimi allanneqaqqullugu.
- **Oqaatsit immikkut ittut:** Aqqi aamma teknikkikkut oqaatsit nukittorsakkit.
- **Motori sukkasooq (toqqagassaq):** `USE_FAST_ENGINE` nalinginnaasumik `False`-uuvoq; Colab T4-mi siullermeerluni compilation ~2 minutsit.
- **Piffissap nalunaaqqutai aamma allagartalersuineq:** `subtitle`-ip SRT sanasarpaa; `none`-ip piffissaq qamittarpaa.
- **Fiilit takisuut:** Nipit videollu takisuut suliarisinnaavai.
- **Google Drive tapersersuineq:** Toqqaannartumik ikkugukkit imaluunniit Google Drive-mit atuaruk; ZIP Drive-mi toqqorneqarsinnaavoq.
- **Allatassat arlallit:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest aamma ZIP.

## Atornera

1. **1. Settings**-imi `INPUT_MODE` toqqaruk.
2. **Runtime → Run all** toqqaruk.
3. `INPUT_MODE = "upload"` atorlugu **2. File selection / Google Drive mount**-imi fiilit toqqakkit.
4. Suliarineq naammassippat ZIP nammineq aaneqassaaq.

## Allannerup ilusia, focus mode aamma oqaatsit immikkut ittut

- `OUTPUT_STYLE`: `intended` (nalinginnaasoq) allataq kusanartoq; `verbatim` oqaatigineqartutut.
- `USE_FAST_ENGINE`: `True`-ugaangat `haas_asr.fast.accelerate(model)` ikippaa (`False` nalinginnaasoq).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: imaqartinnagu qimuguk immikkoortoq 2-mi 0.5–60 s ikkussiniaruit, imaluunniit MyDrive-mi aqqut allaguk.
- `CUSTOM_VOCABULARY`: `Term=reading1,reading2; Term2=reading` allaguk (`=reading` nammineq).

## Piffissap nalunaaqqutaasa ilusii

- `none`: piffissaq pillugu paasissutissaqanngilaq.
- `subtitle`: SRT immikkoortut piffissaannik (oqaaseq ataasiakkaarlugu pinnagu).

## Dekoderi

Haas-ja-v1.5-ip TDT kisimi atorpaa; CTC atuutinngilaq.

## Fiilit takisuut

`CHUNK_SECONDS`-ip immikkoortut sivisussusaat aquppai. Nalinginnaasoq amerlanertigut innersuussutaavoq.

## Oqaatsit arlallit UI

ASR modeli nammineq **Japanimiutut kisimi** atuuppoq. README aamma Colab UI **ISO 639 Set 1 oqaatsit 183-it** tamaasa matussuserpai (`sh` pinnagu).

Tuluttut (`en`) nutserinermut aallaaviuvoq. Japanimiutut (`ja`) misissorneqarsimasoq nutserineruvoq `README.md`-mullu assilinneqarluni. Oqaatsit 181-it allat Tuluttumiit nutserneqarput.

## Maluginiagassat

- GPU peqanngippat allattaavik unissaaq.
- Siullermeerluni ingerlanermi NeMo aamma modeli (~1.29 GB) aaneqartarput.
- Nipit takisuut immikkoortukkaarlugit suliarineqartarput.

## Aallaavik aamma sanaartorneq

Nutserneqarsinnaasut aallaaviit pingaarnerit:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` aallaaviuvoq; `locales/ja.json` Japanimiutut nutserineruvoq misissorneqarsimasoq.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Nutserinerit aserfallatsaalineqarnerat CI-mit immikkoortitaavoq.

## Akuersissut

Toqqorsivik una MIT-imik akuersissuteqarpoq. Third Intelligence-ip modellia uani siammarterneqanngilaq **Apache-2.0**-llu ataaniilluni. Atortut allat namminneq akuersissuteqarput.
