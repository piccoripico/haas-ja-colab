# Haas Japanese Colab

Cayé Google Colab po transcrire l' odio eyet l' videyo e djaponès avou **Haas-ja-v1.5** da Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_wa.ipynb)

## Fonccionålités

- **Po rén:** Rote so l' GPU po rén da Google Colab.
- **ASR djaponès:** Eploye [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parametes) avou ene meyeuse rezistance å brut eyet pontuwåcion.
- **Stîles di rexhowe:** Tchoezixhoz inte `intended` (prémetou) eyet `verbatim`.
- **Môde focus:** Metoz on boket d' referince (0.5–60 s) d' on cåzeu po n' transcrire ki lu cwand les vwès si maxhèt.
- **Motî da vosse:** Rinfoircixhoz les nos eyet les mots tecnikes avou des manires di lére.
- **Moteur rade (al tchuze):** `USE_FAST_ENGINE` est `False` di prémetou; clitchîz pol long ovraedje ou les lots (~2 munutes prumire compilåcion so Colab T4).
- **Mårkes di tins eyet dzo-tites:** `subtitle` fwait on SRT avou des limotes a pô près des bokets; `none` disclitche li tins.
- **Longs fitchîs:** Traite eto les longs fitchîs odio eyet videyo.
- **Sopoirt Google Drive:** Eberwetez direk ou léjhoz dispu Google Drive; li ZIP pout esse wårdé so Drive.
- **Sacwantès rexhowes:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest eyet ZIP.

## Eployaedje

1. Tchoezixhoz `INPUT_MODE` dins **1. Settings** eyet candjîz les ôtes parametes s' il el fåt.
2. Tchoezixhoz **Runtime → Run all**.
3. Avou `INPUT_MODE = "upload"`, tchoezixhoz les fitchîs dins **2. File selection / Google Drive mount**.
4. Li ZIP di rexhowe si aberwete tot seu cwand l' ovraedje est fwait.

## Stîle di rexhowe, môde focus eyet motî da vosse

- `OUTPUT_STYLE`: `intended` (prémetou) dene on prôpe tecse sins mots di rimplixhaedje; `verbatim` transcrit mot po mot.
- `USE_FAST_ENGINE`: clitche `haas_asr.fast.accelerate(model)` cwand `True` (`False` prémetou).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: leyîz vude po eberweter 0.5–60 s el seccion 2 ou metoz on tchmin dizo MyDrive (ou complet).
- `CUSTOM_VOCABULARY`: tapez `Term=reading1,reading2; Term2=reading` (manires di lére å pus sovint e kana; `=reading` est al tchuze).

## Môdes di mårke di tins

- `none`: nole informåcion di tins.
- `subtitle`: SRT avou des tins a pô près di cmince/fin des bokets (nén å livea do mot).

## Discôdeu

Haas-ja-v1.5 eploye fok TDT; CTC n' est nén disponibe.

## Longs fitchîs

`CHUNK_SECONDS` controle li durêye des bokets å dvins po les longs fitchîs. Li valixhance prémetowe est ricmandêye dins l' pupårt des cas.

## Eterface ratournêye

Li modele ASR lu-minme est **fok pol djaponès**. Li ratournaedje do README eyet di l' eterface Colab rascovere totes les **183 lingaedjes actifs d' ISO 639 Set 1** (`sh` foû).

L' inglès (`en`) est li sourdant canonike di ratournaedje. Li djaponès (`ja`) est on ratournaedje rivé eyet copyî come `README.md`. Les ôtes 181 lingaedjes sont ratournés a pårti di l' inglès.

## Rimåkes

- Li cayé s' arestêye s' i n' a pont di GPU.
- Li prumire execucion aberwete NeMo eyet l' modele (~1.29 GB).
- Li long odio est traitî pa bokets å dvins, çou ki pout toquer li ricnoxhance ås limotes.

## Sourdant canonike eyet djeneråcion

Sourdants canonikes k’ on pout ratourner:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` est li copeye canonike sincronijheye. Li djaponès est wårdé dins `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

L' etertén des ratournaedjes est separé del CI ordinaire.

## Licince

Ci depot cial est dizo licince MIT. Li modele da Third Intelligence n' est nén rdistribouwé cial eyet est dizo **Apache-2.0**. Les ôtes dispindances wårdèt leus prôpès licinces.
