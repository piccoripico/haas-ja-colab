# Haas Japanese Colab

Google Colab-Notizbuch fir d'Transkriptioun vu japaneschem Audio a Video mat **Haas-ja-v1.5** vun Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_lb.ipynb)

## Fonctiounen

- **Gratis:** Leeft op der gratis GPU-Laufzäit vu Google Colab.
- **Japanesch ASR:** Benotzt [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B Parameteren) mat verbesserter Geräischresistenz a Punktatioun.
- **Ausgabestiler:** Wiesselt tëscht `intended` (Standard) a `verbatim`.
- **Fokusmodus:** Gitt e Referenzclip (0.5–60 s) vun engem Spriecher un, fir bei iwwerlappende Stëmmen op hien ze fokusséieren.
- **Benotzerdefinéierte Vocabulaire:** Verstäerkt Nimm a Fachbegrëffer mat optionale Liesweisen.
- **Optional séier Engine:** `USE_FAST_ENGINE` ass standardméisseg `False`; aktivéiert se fir laang oder Batch-Leef (~2 Minutten éischt Kompiléierung op Colab T4).
- **Zäitstempelen an Ënnertitelen:** `subtitle` generéiert SRT mat ongeféiere Segmentgrenzen; `none` deaktivéiert d'Zäit.
- **Laang Dateien:** Verschafft och laang Audio- a Videodateien.
- **Google Drive-Ënnerstëtzung:** Direkt eroplueden oder aus Google Drive liesen; d'Ausgabe-ZIP kann op Drive gespäichert ginn.
- **Méi Ausgaben:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest an ZIP.

## Benotzung

1. Wielt `INPUT_MODE` an **1. Settings** a passt aner Astellungen un, wann néideg.
2. Wielt **Runtime → Run all**.
3. Mat `INPUT_MODE = "upload"`, wielt d'Dateien an **2. File selection / Google Drive mount**.
4. D'Ausgabe-ZIP gëtt automatesch no der Verschaffung erofgelueden.

## Ausgabestil, Fokusmodus a benotzerdefinéierte Vocabulaire

- `OUTPUT_STYLE`: `intended` (Standard) liwwert propperen Text ouni Fëllwierder; `verbatim` transkribéiert wuertwiertlech.
- `USE_FAST_ENGINE`: aktivéiert `haas_asr.fast.accelerate(model)` bei `True` (Standard `False`).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: eidel loossen fir am Abschnitt 2 e Clip (0.5–60 s) eropzelueden, oder e Wee ënner MyDrive (oder absolut) uginn.
- `CUSTOM_VOCABULARY`: gitt `Term=reading1,reading2; Term2=reading` an (Liesweise meeschtens a Kana; `=reading` ass optional).

## Zäitstempelmodi

- `none`: keng Zäitinformatioun.
- `subtitle`: SRT mat ongeféieren Ufanks-/Ennzäite vu Segmenter (keng Wuert-Ausriichtung).

## Dekoder

Haas-ja-v1.5 benotzt nëmmen TDT; CTC ass net verfügbar.

## Laang Dateien

`CHUNK_SECONDS` steiert d'Dauer vun den interne Stécker fir laang Dateien. De Standardwäert gëtt an de meeschte Fäll recommandéiert.

## Lokaliséiert Benotzeruewerfläch

De Modell ASR selwer ass **nëmme fir Japanesch**. D'Lokaliséierung vu README a Colab-UI deckt all **183 aktiv Sprooche vun ISO 639 Set 1** of (ouni dat veralteten `sh`).

Englesch (`en`) ass déi kanonesch Iwwersetzungsquell. Japanesch (`ja`) ass eng iwwerpréift Iwwersetzung a gëtt als `README.md` kopéiert. Déi aner 181 Sprooche sinn aus dem Engleschen iwwersat.

## Hiwäiser

- D'Notizbuch stoppt, wann keng GPU verfügbar ass.
- Den éischte Laf luet NeMo an de Modell (~1.29 GB) erof.
- Laangen Audio gëtt an interne Stécker verschafft, wat d'Erkennung un de Grenze beaflosse kann.

## Kanonesch Quell a Generéierung

Kanonesch iwwersetzbar Quellen:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` ass de synchroniséierte kanonesche Snapshot. Japanesch gëtt a `locales/ja.json` gefleegt.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

D'Fleeg vun den Iwwersetzungen ass getrennt vun der regulärer CI.

## Lizenz

Dëse Repository steet ënner der MIT-Lizenz. De Third Intelligence-Modell gëtt hei net weiderverdeelt an ënnerläit **Apache-2.0**. Ofhängegkeete vun Drëttubidder behalen hir eege Lizenzen.
