# Haas Japanese Colab

Google Colab minnisbók til að umrita japanskt hljóð og myndband með **Haas-ja-v1.5** frá Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_is.ipynb)

## Eiginleikar

- **Ókeypis:** Keyrir á ókeypis GPU-keyrsluumhverfi Google Colab.
- **Japanskt ASR:** Notar [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B færibreytur) með bættu hávaðaþoli og greinarmerkjum.
- **Úttaksstílar:** Skiptu á milli `intended` (sjálfgefið) og `verbatim`.
- **Fókusstilling:** Gefðu upp 0.5–60 s viðmiðunarklippu af einum mælanda til að beina athyglinni að honum þegar raddir skarast.
- **Sérsniðinn orðaforði:** Styrktu nöfn og tækniorð með valfrjálsum lestri.
- **Valfrjáls hraðvirk vél:** `USE_FAST_ENGINE` er `False` sjálfgefið; virkjaðu fyrir langar keyrslur eða magnvinnslu (~2 mínútur fyrsta þýðing á Colab T4).
- **Tímastimplar og skjátextar:** `subtitle` býr til SRT með áætluðum hlutamörkum; `none` slekkur á tímastimplum.
- **Langar skrár:** Styður einnig langar hljóð- og myndskrár.
- **Google Drive stuðningur:** Hladdu upp beint eða lestu af Google Drive; úttaks-ZIP má vista á Drive.
- **Mörg úttök:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest og ZIP.

## Notkun

1. Veldu `INPUT_MODE` í **1. Settings** og stilltu aðrar stillingar eftir þörfum.
2. Veldu **Runtime → Run all**.
3. Með `INPUT_MODE = "upload"`, veldu skrár í **2. File selection / Google Drive mount**.
4. Úttaks-ZIP skráin hleðst niður sjálfkrafa að vinnslu lokinni.

## Úttaksstíll, fókusstilling og sérsniðinn orðaforði

- `OUTPUT_STYLE`: `intended` (sjálfgefið) skilar hreinum texta án hikorða; `verbatim` umritar orðrétt.
- `USE_FAST_ENGINE`: virkjar `haas_asr.fast.accelerate(model)` þegar `True` (`False` sjálfgefið).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: skildu eftir autt til að hlaða upp 0.5–60 s í kafla 2 eða tilgreindu slóð undir MyDrive (eða fulla slóð).
- `CUSTOM_VOCABULARY`: sláðu inn `Term=reading1,reading2; Term2=reading` (lestur venjulega í kana; `=reading` er valfrjálst).

## Tímastimplahamir

- `none`: engar tímaupplýsingar.
- `subtitle`: SRT með áætluðum upphafs-/lokatíma hljóðhluta (ekki jöfnun á orðastigi).

## Afkóðari

Haas-ja-v1.5 notar eingöngu TDT; CTC er ekki í boði.

## Langar skrár

`CHUNK_SECONDS` stýrir lengd innri hluta fyrir langar skrár. Sjálfgefið gildi er ráðlagt í flestum tilvikum.

## Staðfært notendaviðmót

ASR-líkanið sjálft er **eingöngu fyrir japönsku**. Staðfærsla á README og Colab-viðmóti nær yfir öll **183 virk tungumál ISO 639 Set 1** (án úrelts `sh`).

Enska (`en`) er aðalheimild þýðinga. Japanska (`ja`) er yfirfarin þýðing og er afrituð sem `README.md`. Hin 181 tungumálin eru þýdd úr ensku.

## Athugasemdir

- Minnisbókin stöðvast ef engin GPU er tiltæk.
- Fyrsta keyrsla sækir NeMo og líkanið (~1.29 GB).
- Langt hljóð er unnið í innri hlutum, sem getur haft áhrif á greiningu við mörkin.

## Aðalheimild og framleiðsla

Kanónískir þýðanlegir gjafar:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` er samstillta aðalafritið. Japönsku er viðhaldið í `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Viðhald þýðinga er aðskilið frá hefðbundnu CI.

## Leyfi

Þetta geymslusafn er undir MIT-leyfinu. Líkan Third Intelligence er ekki endurdreift hér og fellur undir **Apache-2.0**. Aðrar háðar einingar halda sínum eigin leyfum.
