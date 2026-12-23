# Haas Japanese Colab

Fletore Google Colab për transkriptimin e audios dhe videos japoneze me **Haas-ja-v1.5** nga Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_sq.ipynb)

## Veçoritë

- **Falas:** Funksionon në GPU falas të Google Colab.
- **ASR japonez:** Përdor [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parametra) me rezistencë të përmirësuar ndaj zhurmës dhe pikësim.
- **Stilet e daljes:** Zgjidhni midis `intended` (parazgjedhur) dhe `verbatim`.
- **Modaliteti i fokusit:** Jepni një klip referimi (0.5–60 s) të një folësi për t'u fokusuar tek ai kur zërat mbivendosen.
- **Fjalor i personalizuar:** Forconi emrat dhe termat teknikë me lexime opsionale.
- **Motor i shpejtë opsional:** `USE_FAST_ENGINE` është `False` si parazgjedhje; aktivizoni për punë të gjata ose në grup (~2 minuta kompilimi i parë në Colab T4).
- **Vulat kohore dhe titrat:** `subtitle` gjeneron SRT me kufij të përafërt segmentesh; `none` çaktivizon kohën.
- **Përpunimi i skedarëve të gjatë:** Mbështet gjithashtu skedarë të gjatë audio dhe video.
- **Mbështetje për Google Drive:** Ngarkoni drejtpërdrejt ose lexoni nga Google Drive; ZIP dalës mund të ruhet në Drive.
- **Dalje të shumta:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest dhe ZIP.

## Përdorimi

1. Zgjidhni `INPUT_MODE` te **1. Settings** dhe rregulloni cilësimet e tjera nëse nevojitet.
2. Zgjidhni **Runtime → Run all**.
3. Me `INPUT_MODE = "upload"`, zgjidhni skedarët te **2. File selection / Google Drive mount**.
4. ZIP dalës shkarkohet automatikisht pas përfundimit.

## Stili i daljes, modaliteti i fokusit dhe fjalori i personalizuar

- `OUTPUT_STYLE`: `intended` (parazgjedhur) jep tekst të pastër pa fjalë mbushëse; `verbatim` transkripton fjalë për fjalë.
- `USE_FAST_ENGINE`: aktivizon `haas_asr.fast.accelerate(model)` kur është `True` (`False` si parazgjedhje).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: lëreni bosh për të ngarkuar një klip 0.5–60 s në seksionin 2 ose jepni shtegun në MyDrive (ose absolut).
- `CUSTOM_VOCABULARY`: shkruani `Term=reading1,reading2; Term2=reading` (leximet zakonisht në kana; `=reading` është opsional).

## Modalitetet e vulave kohore

- `none`: pa informacione kohore.
- `subtitle`: SRT me kohë të përafërta fillimi/mbarimi të segmenteve (jo në nivel fjale).

## Dekoderi

Haas-ja-v1.5 përdor vetëm TDT; CTC nuk është i disponueshëm.

## Skedarë të gjatë

`CHUNK_SECONDS` kontrollon kohëzgjatjen e segmenteve të brendshme për skedarë të gjatë. Vlera e parazgjedhur rekomandohet në shumicën e rasteve.

## Ndërfaqja e lokalizuar

Vetë modeli ASR është **vetëm për gjuhën japoneze**. Lokalizimi i README dhe ndërfaqes Colab mbulon të gjitha **183 gjuhët aktive të ISO 639 Set 1** (përjashtuar `sh`).

Anglishtja (`en`) është burimi kanonik i përkthimit. Japonishtja (`ja`) është përkthim i rishikuar dhe kopjohet si `README.md`. 181 gjuhët e tjera janë përkthyer nga anglishtja.

## Shënime

- Fletorja ndalon nëse nuk ka GPU të disponueshme.
- Ekzekutimi i parë shkarkon NeMo dhe modelin (~1.29 GB).
- Audioja e gjatë përpunohet në segmente të brendshme, çka mund të ndikojë në njohjen në kufij.

## Burimi kanonik dhe gjenerimi

Burimet kanonike të përkthyeshme:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` është kopja kanonike e sinkronizuar. Japonishtja mirëmbahet në `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Mirëmbajtja e përkthimeve është e ndarë nga CI e zakonshme.

## Licenca

Ky depo është i licencuar nën Licencën MIT. Modeli i Third Intelligence nuk rishpërndahet këtu dhe rregullohet nga **Apache-2.0**. Varësitë e palëve të treta ruajnë licencat e tyre.
