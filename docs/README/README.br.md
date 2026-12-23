# Haas Japanese Colab

Karned Google Colab evit treuzskrivañ aodio ha video e japaneg gant Third Intelligence **Haas-ja-v1.5**.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_br.ipynb)

## Perzhioù

- **Digoust:** Mont a ra en-dro war endro GPU digoust Google Colab.
- **ASR japaneg:** Implijout a ra [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B a arventennoù) gant ur stourm gwellaet ouzh an trouz hag ar poentadur.
- **Stiloù ec'hankañ:** Cheñch etre `intended` (dre ziouer) ha `verbatim`.
- **Mod fokusiñ:** Kinnigit ur skouerenn 0.5–60 s eus ur c'homzer evit fokusiñ warnañ pa vez meur a vouezh.
- **Geriaoueg personelaet:** Kreñvaat an anvioù hag ar gerioù teknikel gant lennadurioù diret.
- **Keflusker buan diret:** `USE_FAST_ENGINE` a zo `False` dre ziouer; gweredekait evit labourioù hir pe meur a restr (~2 vunutenn evit ar c'hempunadur kentañ war Colab T4).
- **Merkoù-amzer hag istitloù:** `subtitle` a grou SRT gant amzerioù a-vras ar bloc'hoù; `none` a ziwereka an amzer.
- **Restroù hir:** Gallout a ra tretiñ restroù aodio ha video hir.
- **Skor Google Drive:** Pellgasit war-eeun pe lennit eus Google Drive; gallout a ra ar ZIP bezañ enrollet e Drive.
- **Meur a ec'hankadur:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest ha ZIP.

## Implij

1. Dibabit `INPUT_MODE` e **1. Settings** ha kemmit arventennoù all mar bez ezhomm.
2. Dibabit **Runtime → Run all**.
3. Gant `INPUT_MODE = "upload"`, dibabit ar restroù e **2. File selection / Google Drive mount**.
4. Pellgarget e vez ar ZIP ent emgefre goude an tretiñ.

## Stil ec'hankañ, mod fokusiñ ha geriaoueg personelaet

- `OUTPUT_STYLE`: `intended` (dre ziouer) a ro un destenn naet hep gerioù-kargañ; `verbatim` a dreuzskriv pep tra evel m'eo bet lavaret.
- `USE_FAST_ENGINE`: a weredeka `haas_asr.fast.accelerate(model)` pa vez `True` (`False` dre ziouer).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: lezit goullo evit pellgas ur skouerenn 0.5–60 s er rann 2, pe roit un hent e MyDrive (pe un hent klok).
- `CUSTOM_VOCABULARY`: skrivit `Term=reading1,reading2; Term2=reading` (`=reading` diret).

## Modoù merkoù-amzer

- `none`: titour amzer ebet.
- `subtitle`: SRT gant amzerioù deroù/dibenn a-vras ar bloc'hoù aodio.

## Dienkoder

Haas-ja-v1.5 a implij TDT hepken; n'eo ket hegerz CTC.

## Restroù hir

`CHUNK_SECONDS` a reol pad ar bloc'hoù diabarzh evit ar restroù hir. An talvoud dre ziouer a zo aliet peurliesañ.

## Etrefas troidigezhioù

Ar patrom ASR e-unan a zo **evit ar japaneg hepken**. Troidigezh ar README hag etrefas Colab a c'holo an **183 yezh oberiant eus ISO 639 Set 1** (hep `sh`).

Ar saozneg (`en`) eo ar mammenn ganonikel. Ar japaneg (`ja`) a zo un droidigezh adlennet hag eilet e `README.md`. An 181 yezh all a zo troet diwar ar saozneg.

## Notennoù

- Ar c'harned a baouez ma n'eus GPU ebet.
- Ar wech kentañ e vez pellgarget NeMo hag ar patrom (~1.29 GB).
- Troc'het e vez an aodio hir e bloc'hoù diabarzh.

## Mammenn ganonikel ha krouidigezh

Mammennoù kanonek a c’haller treiñ:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` eo ar skouerenn ganonikel. Ar japaneg a vez dalc'het e `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Distaget eo kempenn an troidigezhioù diouzh ar CI boas.

## Aotre-implijout

Ar c'havlec'h-mañ zo dindan an aotre-implijout MIT. Ne vez ket dasparzhet patrom Third Intelligence amañ ha renet eo gant **Apache-2.0**. An dalc'hoù all a vir o aotre-implijout dezho o-unan.
