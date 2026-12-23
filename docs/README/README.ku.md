# Haas Japanese Colab

Deftera Google Colab ji bo veguherandina deng û vîdyoya Japonî bo nivîsê bi **Haas-ja-v1.5** ya Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_ku.ipynb)

## Taybetmendî

- **Belaş:** Li ser GPU ya belaş a Google Colab dixebite.
- **ASR ya Japonî:** [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B parametre) bi berxwedana baştir a li dijî dengê derve û xalbendiya pêşketî bi kar tîne.
- **Şêwazên derketinê:** Di navbera `intended` (berdest) û `verbatim` de biguherîne.
- **Moda balkişandinê:** Klîpeke referansê (0.5–60 s) ya axêverekî bide da ku dema deng li ser hev dikevin li ser wî bisekine.
- **Ferhenga taybet:** Navan û têgehên teknîkî bi xwendinên vebijarkî bihêz bike.
- **Motora bilez a vebijarkî:** `USE_FAST_ENGINE` bi awayekî berdest `False` e; ji bo karên dirêj an komî çalak bike (~2 deqe berhevkirina yekem li ser Colab T4).
- **Nîşanên demê û jêrnivîs:** `subtitle` bi sînorên texmînî yên beşan SRT çêdike; `none` demê digire.
- **Pelên dirêj:** Pelên dirêj ên deng û vîdyoyê jî dixebitîne.
- **Piştgiriya Google Drive:** Rasterast bar bike an ji Google Drive bixwîne; ZIP dikare li Drive bê tomarkirin.
- **Gelek derketin:** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest û ZIP.

## Bikaranîn

1. Di **1. Settings** de `INPUT_MODE` hilbijêre û mîhengên din biguherîne heke pêwîst be.
2. **Runtime → Run all** hilbijêre.
3. Bi `INPUT_MODE = "upload"`, pelan di **2. File selection / Google Drive mount** de hilbijêre.
4. Piştî qedandinê ZIP bixweber tê daxistin.

## Şêwaza derketinê, moda balkişandinê û ferhenga taybet

- `OUTPUT_STYLE`: `intended` (berdest) nivîseke paqij bê peyvên vala dide; `verbatim` peyv bi peyv dinivîse.
- `USE_FAST_ENGINE`: dema `True` be `haas_asr.fast.accelerate(model)` çalak dike (berdest `False`).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH`: ji bo barkirina 0.5–60 s di beşa 2 de vala bihêle, an rêyekê di MyDrive de (an rêya tevahî) bide.
- `CUSTOM_VOCABULARY`: `Term=reading1,reading2; Term2=reading` binivîse (xwendin bi gelemperî bi kana; `=reading` vebijarkî ye).

## Modên nîşanên demê

- `none`: bê agahiya demê.
- `subtitle`: SRT bi demên destpêk/dawî yên texmînî yên beşan (ne li asta peyvê).

## Dekoder

Haas-ja-v1.5 tenê TDT bi kar tîne; CTC ne berdest e.

## Pelên dirêj

`CHUNK_SECONDS` dirêjahiya beşên hundirîn ji bo pelên dirêj kontrol dike. Di piraniya rewşan de nirxa berdest tê pêşniyar kirin.

## Navrûya wergerandî

Modela ASR bi xwe **tenê ji bo Japonî ye**. Wergerandina README û navrûya Colab hemî **183 zimanên çalak ên ISO 639 Set 1** (`sh` ne tê de) vedigire.

Îngilîzî (`en`) çavkaniya bingehîn a wergerê ye. Japonî (`ja`) wergereke kontrolkirî ye û wekî `README.md` tê kopîkirin. 181 zimanên din ji Îngilîzî hatine wergerandin.

## Nîşe

- Heke GPU peyda nebe defter disekine.
- Xebitandina yekem NeMo û modelê (~1.29 GB) dadixe.
- Dengê dirêj bi beşên hundirîn tê xebitandin.

## Çavkaniya bingehîn û afirandin

Çavkaniyên canonical ên wergerbar:

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` kopiya bingehîn e. Japonî di `locales/ja.json` de tê parastin.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

Parastina wergeran ji CI ya asayî cuda ye.

## Lîsans

Ev depo di bin lîsansa MIT de ye. Modela Third Intelligence li vir nayê belavkirin û di bin **Apache-2.0** de ye. Girêdayînên aliyên sêyemîn lîsansên xwe diparêzin.
